"""Local data operations and durable, metadata-only job tracking."""
from __future__ import annotations

import csv
import json
import sqlite3
import uuid
import zipfile
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path

from blog_generator_app.platform_validators.runner import SUPPORTED_PLATFORMS, validate_platform

MAX_ROWS = 50_000
MAX_COLUMNS = 200
MAX_BYTES = 25 * 1024 * 1024


class InputError(ValueError):
    """User-facing errors must never interpolate source cell content."""


@dataclass(frozen=True)
class CleaningOptions:
    trim: bool = True
    drop_blank: bool = True
    deduplicate: bool = False
    required: tuple[str, ...] = ()
    encoding: str = "utf-8-sig"
    delimiter: str = ","
    sheet: str = ""


def read_table(source: Path, options: CleaningOptions) -> tuple[list[str], list[list[str]]]:
    if not source.is_file() or source.stat().st_size > MAX_BYTES:
        raise InputError("입력 파일을 확인하세요. 최대 크기는 25 MB입니다.")
    if options.encoding not in ("utf-8-sig", "cp949") or options.delimiter not in (",", "\t", ";"):
        raise InputError("지원하지 않는 인코딩 또는 구분자입니다.")
    suffix = source.suffix.lower()
    workbook = None
    stream = None
    try:
        if suffix in (".csv", ".tsv"):
            stream = source.open(encoding=options.encoding, newline="")
            iterator = csv.reader(stream, delimiter=options.delimiter, strict=True)
        elif suffix == ".xlsx":
            from openpyxl import load_workbook
            with zipfile.ZipFile(source) as archive:
                if sum(item.file_size for item in archive.infolist()) > 100 * 1024 * 1024:
                    raise InputError("압축 해제 후 100 MB를 넘는 Excel 파일은 지원하지 않습니다.")
            workbook = load_workbook(source, read_only=True, data_only=False, keep_links=False)
            if options.sheet:
                if options.sheet not in workbook.sheetnames:
                    raise InputError("입력한 Excel 시트가 없습니다.")
                sheet = workbook[options.sheet]
            elif len(workbook.sheetnames) == 1:
                sheet = workbook.active
            else:
                raise InputError("여러 시트가 있습니다. 처리할 시트 이름을 지정하세요.")
            if sheet.max_column and sheet.max_column > MAX_COLUMNS:
                raise InputError("최대 200개 열까지 지원합니다.")

            def excel_rows():
                for row in sheet.iter_rows():
                    values = []
                    for cell in row:
                        if cell.data_type in ("f", "e"):
                            raise InputError("수식 또는 오류 셀이 있습니다. 값으로 저장한 사본을 사용하세요.")
                        value = cell.value
                        if isinstance(value, (datetime, date)):
                            value = value.isoformat()
                        values.append("" if value is None else str(value))
                    yield values
            iterator = excel_rows()
        else:
            raise InputError("CSV, TSV, XLSX 파일만 지원합니다.")
        header = next(iterator, None)
        if not header or len(header) > MAX_COLUMNS:
            raise InputError("첫 행에 1~200개의 열 이름이 필요합니다.")
        header = [value.strip() for value in header]
        if any(not value for value in header) or len(set(header)) != len(header):
            raise InputError("열 이름은 비어 있거나 중복될 수 없습니다.")
        rows = []
        for row in iterator:
            if len(rows) >= MAX_ROWS:
                raise InputError("최대 50,000개 데이터 행까지 지원합니다.")
            if not row:
                row = [""] * len(header)
            if len(row) != len(header):
                raise InputError("열 개수가 맞지 않는 행이 있습니다. 원본 구분자와 행 구조를 확인하세요.")
            rows.append(row)
        return header, rows
    except (UnicodeError, csv.Error, zipfile.BadZipFile) as exc:
        raise InputError("파일을 읽을 수 없습니다. 인코딩, 구분자 또는 파일 형식을 확인하세요.") from exc
    finally:
        if stream:
            stream.close()
        if workbook:
            workbook.close()


def profile(header: list[str], rows: list[list[str]]) -> dict:
    return {
        "rows": len(rows), "columns": len(header),
        "blank_rows": sum(all(not value.strip() for value in row) for row in rows),
        "duplicate_rows": len(rows) - len({tuple(row) for row in rows}),
        "missing_by_column": [sum(not row[i].strip() for row in rows) for i in range(len(header))],
    }


def clean_table(header: list[str], rows: list[list[str]], options: CleaningOptions) -> tuple[list[list[str]], dict]:
    if any(name not in header for name in options.required):
        raise InputError("필수 열 이름 중 원본에 없는 열이 있습니다.")
    before = profile(header, rows)
    result, seen = [], set()
    trimmed = blanks = duplicates = 0
    for original in rows:
        row = [value.strip() for value in original] if options.trim else list(original)
        trimmed += sum(left != right for left, right in zip(original, row))
        if options.drop_blank and all(not value.strip() for value in row):
            blanks += 1
            continue
        key = tuple(row)
        if options.deduplicate and key in seen:
            duplicates += 1
            continue
        seen.add(key)
        result.append(row)
    missing = sum(any(not row[header.index(name)].strip() for name in options.required) for row in result)
    report = {
        "before": before, "after": profile(header, result),
        "trimmed_cells": trimmed, "removed_blank_rows": blanks, "removed_duplicate_rows": duplicates,
        "required_missing_rows": missing, "verdict": "REVIEW" if missing else "PASS",
        "rules": {"trim": options.trim, "drop_blank": options.drop_blank, "deduplicate": options.deduplicate,
                  "required_column_positions": [header.index(name) + 1 for name in options.required]},
        "limitations": "No date, numeric, business-key or domain validation. Header whitespace trimmed; XLSX native dates exported as ISO; cell display formats are not preserved.",
    }
    return result, report


def safe_csv_cell(value: str) -> str:
    # Spreadsheet applications may execute a quoted CSV formula on opening.
    return "'" + value if value.lstrip().startswith(("=", "+", "-", "@")) or value.startswith(("\t", "\r", "\n")) else value


def export_csv(path: Path, header: list[str], rows: list[list[str]]) -> int:
    escaped = 0
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle)
        for row in [header, *rows]:
            safe = [safe_csv_cell(value) for value in row]
            escaped += sum(left != right for left, right in zip(row, safe))
            writer.writerow(safe)
    return escaped


def report_markdown(report: dict) -> str:
    before, after = report["before"], report["after"]
    return f"""# 데이터 처리 보고서

판정: {report['verdict']} (선택한 규칙에 대한 판정)

| 항목 | 입력 | 처리 후 |
| --- | ---: | ---: |
| 데이터 행 | {before['rows']} | {after['rows']} |
| 열 | {before['columns']} | {after['columns']} |
| 빈 행 | {before['blank_rows']} | {after['blank_rows']} |
| 완전히 같은 중복 행 | {before['duplicate_rows']} | {after['duplicate_rows']} |

- 공백을 정리한 셀: {report['trimmed_cells']}
- 제거한 빈 행: {report['removed_blank_rows']}
- 제거한 중복 행: {report['removed_duplicate_rows']}
- 필수 값이 없는 잔여 행: {report['required_missing_rows']}
- CSV 수식 실행 방지를 위해 작은따옴표를 붙인 셀(헤더 포함): {report['escaped_cells']}

열별 결측 수는 report.json의 열 위치 순서로 기록됩니다. 원본 데이터와 열 이름은 이 보고서에 복사하지 않습니다.
통계는 CSV 보호 문자를 붙이기 전의 논리 값 기준입니다. 음수 기호로 시작하는 값도 내보낼 때 텍스트로 보호됩니다.
날짜·금액 변환과 업무 규칙 검사는 수행하지 않습니다. XLSX 날짜형 값은 ISO 형식으로 저장되며 표시 서식은 유지되지 않습니다.
"""


def aggregate_draft(report: dict) -> str:
    return f"""# CSV·Excel 데이터를 정리하기 전에 확인할 항목

작성용 초안입니다. 실제 예시·설명·참고 링크를 보완하고 검토한 뒤 사용하세요.

## 이번 처리에서 확인한 내용

입력 {report['before']['rows']}행을 처리해 {report['after']['rows']}행을 남겼습니다.
빈 행 {report['removed_blank_rows']}개와 중복 행 {report['removed_duplicate_rows']}개를 제거했습니다.
필수 값이 없는 잔여 행은 {report['required_missing_rows']}개입니다.
이 수치는 선택한 정리 규칙의 실행 결과이며 전체 데이터의 정확성을 보장하지 않습니다.

## 재현 절차

원본 사본을 준비하고 열 이름과 인코딩을 확인합니다. 공백·빈 행·중복 처리 여부와 필수 열을 선택합니다.
처리 보고서를 확인한 뒤 결과 CSV와 원본을 비교합니다. 날짜·금액은 별도 규칙을 정해 검토합니다.

## Q&A

### Q1. 원본은 변경되나요?
원본 파일은 보존되고 별도 결과 폴더에 저장됩니다.

### Q2. 모든 중복을 지워도 되나요?
같은 거래가 여러 번 발생할 수 있으므로 업무 의미를 확인한 뒤 중복 제거를 선택하세요.

### Q3. 날짜도 자동 수정되나요?
모호한 날짜 문자열은 변환하지 않습니다.

## 다음 편

다음 글에서는 필수 열과 업무 규칙을 정하는 방법을 설명합니다. 구독 안내와 실제 참고 링크를 보완하세요.
"""


def write_json(path: Path, value: dict) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")


class Studio:
    def __init__(self, root: Path):
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.database = self.root / "studio.sqlite3"
        with self.connect() as db:
            db.execute("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS jobs (id TEXT PRIMARY KEY, created TEXT, kind TEXT, status TEXT, output TEXT, summary TEXT)")

    def connect(self):
        return sqlite3.connect(self.database, timeout=15)

    def output_root(self) -> Path:
        with self.connect() as db:
            row = db.execute("SELECT value FROM settings WHERE key='output_root'").fetchone()
        return Path(row[0]) if row else self.root / "outputs"

    def set_output_root(self, path: str) -> None:
        if not path.strip() or not Path(path).is_absolute():
            raise InputError("결과 저장 폴더의 절대 경로를 지정하세요.")
        target = Path(path).resolve()
        target.mkdir(parents=True, exist_ok=True)
        with self.connect() as db:
            db.execute("INSERT OR REPLACE INTO settings VALUES ('output_root', ?)", (str(target),))

    def history(self) -> list[dict]:
        with self.connect() as db:
            db.row_factory = sqlite3.Row
            return [dict(row) for row in db.execute("SELECT * FROM jobs ORDER BY created DESC LIMIT 200")]

    def _run(self, kind, operation):
        job_id = uuid.uuid4().hex
        destination = self.output_root() / job_id
        with self.connect() as db:
            db.execute("INSERT INTO jobs VALUES (?, ?, ?, 'RUNNING', ?, '')",
                       (job_id, datetime.now(timezone.utc).isoformat(), kind, str(destination)))
        try:
            destination.mkdir(parents=True, exist_ok=False)
            result = operation(destination)
            status = result.pop("job_status", "COMPLETED")
            summary = result.pop("job_summary", "작업 결과를 저장했습니다.")
            result.update(id=job_id, output=str(destination), status=status)
            write_json(destination / "manifest.json", {"id": job_id, "kind": kind, "status": status})
        except Exception as exc:
            with self.connect() as db:
                db.execute("UPDATE jobs SET status='FAILED', summary=? WHERE id=?", ("처리에 실패했습니다. 입력과 저장 위치를 확인하세요.", job_id))
            if isinstance(exc, InputError):
                raise
            raise InputError("처리에 실패했습니다. 파일 형식, 접근 권한과 저장 공간을 확인하세요.") from exc
        with self.connect() as db:
            db.execute("UPDATE jobs SET status=?, summary=? WHERE id=?", (status, summary, job_id))
        return result

    def run_data(self, source: Path, options: CleaningOptions, *, pipeline=False) -> dict:
        def operation(destination):
            header, rows = read_table(Path(source), options)
            cleaned, report = clean_table(header, rows, options)
            report["escaped_cells"] = export_csv(destination / "cleaned.csv", header, cleaned)
            write_json(destination / "report.json", report)
            (destination / "report.md").write_text(report_markdown(report), encoding="utf-8")
            files = ["cleaned.csv", "report.json", "report.md"]
            if pipeline:
                draft = aggregate_draft(report)
                (destination / "draft.md").write_text(draft, encoding="utf-8")
                validation = validate_platform("워드프레스", draft)
                write_json(destination / "draft_validation.json", validation)
                (destination / "README.txt").write_text(
                    "Local data delivery candidate. Review before sharing.\n"
                    "cleaned.csv contains the selected input records after explicit cleaning.\n"
                    "report files contain aggregate checks only. No business/date validation.\n"
                    "Formula-like values are prefixed with an apostrophe for spreadsheet safety.\n",
                    encoding="utf-8")
                with zipfile.ZipFile(destination / "delivery.zip", "w", zipfile.ZIP_DEFLATED) as archive:
                    for name in [*files, "README.txt"]:
                        archive.write(destination / name, name)
            return {"report": report, "job_status": "REVIEW" if pipeline or report["verdict"] == "REVIEW" else "COMPLETED",
                    "job_summary": f"입력 {len(rows)}행 / 출력 {len(cleaned)}행"}
        return self._run("PIPELINE" if pipeline else "DATA", operation)

    def save_blog(self, content: str, platform: str, meta="", tags="") -> dict:
        def operation(destination):
            if not content.strip() or len(content.encode("utf-8")) > MAX_BYTES:
                raise InputError("빈 원고이거나 최대 크기 25 MB를 초과했습니다.")
            if platform not in SUPPORTED_PLATFORMS:
                raise InputError("지원하지 않는 블로그 플랫폼입니다.")
            validation = validate_platform(platform, content, meta, tags)
            (destination / "draft.md").write_text(content, encoding="utf-8")
            write_json(destination / "post.json", {"platform": platform, "meta": meta, "tags": tags})
            write_json(destination / "validation.json", validation)
            return {"validation": validation, "job_status": "REVIEW",
                    "job_summary": f"원고 검사 {validation['verdict']} / {validation['score']}점 · 발행 전 검토"}
        return self._run("BLOG", operation)


def read_draft(path: Path) -> tuple[str, dict]:
    if path.suffix.lower() not in (".md", ".txt") or path.stat().st_size > MAX_BYTES:
        raise InputError("25 MB 이하의 UTF-8 Markdown 또는 텍스트 원고를 선택하세요.")
    content = path.read_text(encoding="utf-8-sig")
    metadata = {}
    metadata_path = path.parent / "post.json"
    if metadata_path.is_file() and metadata_path.stat().st_size <= MAX_BYTES:
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        if not isinstance(metadata, dict):
            raise InputError("원고 메타데이터 형식이 올바르지 않습니다.")
    return content, metadata
