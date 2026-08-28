"""Compare actual workbook QA formulas with the shipped Apps Script parser."""
from __future__ import annotations

import json
from pathlib import Path
import re
import shutil
import subprocess

import formulas
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

from qa_date_formula import ROLES


ROOT = Path(__file__).parent
WORKBOOK = ROOT / "data_cleaning_toolkit.xlsx"
SCRIPT_RUNNER = ROOT / "date_parity_runner.mjs"
TEST_ROW = 1001
HELPER_START_COLUMN = 12


def _scalar(value):
    while hasattr(value, "tolist"):
        value = value.tolist()
    while isinstance(value, (list, tuple)) and len(value) == 1:
        value = value[0]
    return value


def _compile_actual_formulas():
    workbook = load_workbook(WORKBOOK, data_only=False, read_only=True)
    sheet = workbook["Input"]
    compiled = []
    for offset, role in enumerate(ROLES):
        column = get_column_letter(HELPER_START_COLUMN + offset)
        formula = sheet[f"{column}{TEST_ROW}"].value
        if not isinstance(formula, str) or not formula.startswith("="):
            raise AssertionError(f"missing workbook formula for {role} at {column}{TEST_ROW}")
        function = formulas.Parser().ast(formula)[1].compile()
        compiled.append((role, f"{column}{TEST_ROW}", function))
    return compiled


COMPILED_FORMULAS = _compile_actual_formulas()


def workbook_date_flags(raw: str, convention: str) -> tuple[bool, bool, bool]:
    values = {f"B{TEST_ROW}": raw}
    for role, address, function in COMPILED_FORMULAS:
        arguments = []
        for input_name in function.inputs:
            normalized = input_name.upper().replace("$", "")
            if "SETTINGS" in normalized and normalized.endswith("!B3"):
                arguments.append(convention)
                continue
            local_match = re.search(r"([A-Z]+\d+)$", normalized)
            if not local_match or local_match.group(1) not in values:
                raise AssertionError(f"unresolved formula input {input_name} for {role}")
            arguments.append(values[local_match.group(1)])
        values[address] = _scalar(function(*arguments))
    return bool(values[f"AC{TEST_ROW}"]), bool(values[f"AJ{TEST_ROW}"]), bool(values[f"AK{TEST_ROW}"])


def apps_script_results(cases: list[dict[str, str]]) -> list[dict[str, object]]:
    node = shutil.which("node")
    if not node:
        raise AssertionError("Node.js is required for Apps Script parity verification")
    completed = subprocess.run(
        [node, str(SCRIPT_RUNNER)],
        input=json.dumps(cases),
        text=True,
        capture_output=True,
        check=True,
    )
    return json.loads(completed.stdout)


def main() -> None:
    workbook = load_workbook(WORKBOOK, data_only=False, read_only=True)
    sample_dates = [workbook["Input"][f"B{row}"].value for row in range(2, 35)]
    edge_dates = [
        "09/01/2026", "13/01/2026", "01/13/2026", "05/05/2026",
        "13.01.2026", "01.13.2026", "31.02.2026", "02/29/2026",
        "02/29/2024", "2026-13-01", "not a date",
    ]
    cases = [
        {"raw": str(raw), "convention": convention}
        for convention in ("REVIEW", "MM/DD", "DD/MM")
        for raw in sample_dates + edge_dates
    ]
    script_results = apps_script_results(cases)
    mismatches = []
    for case, script_result in zip(cases, script_results, strict=True):
        formula_ambiguous, formula_date_ok, formula_review = workbook_date_flags(
            case["raw"], case["convention"]
        )
        script_ambiguous = bool(script_result["ambiguous"])
        script_date_ok = script_result["value"] is not None or script_ambiguous
        script_review = script_result["value"] is None
        if (formula_ambiguous, formula_date_ok, formula_review) != (
            script_ambiguous, script_date_ok, script_review
        ):
            mismatches.append(
                (case, (formula_ambiguous, formula_date_ok, formula_review), script_result)
            )
    if mismatches:
        raise AssertionError(f"workbook/App Script date parity failed: {mismatches[:5]}")
    print(f"Formula parity passed: {len(cases)} workbook/App Script cases.")


if __name__ == "__main__":
    main()
