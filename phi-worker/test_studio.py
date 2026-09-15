import csv
import json
import time
import zipfile
from pathlib import Path

import pytest
from openpyxl import Workbook

import studio_core
from studio_core import CleaningOptions, InputError, Studio, read_draft, read_table


def csv_source(tmp_path, text="id,value\n001, alpha \n001,alpha\n,\n002,\n"):
    path = tmp_path / "synthetic.csv"
    path.write_text(text, encoding="utf-8-sig")
    return path


def test_pipeline_counts_original_preservation_and_delivery_boundary(tmp_path):
    source = csv_source(tmp_path)
    before = source.read_bytes()
    studio = Studio(tmp_path / "state")
    result = studio.run_data(source, CleaningOptions(deduplicate=True, required=("value",)), pipeline=True)
    report = result["report"]
    assert source.read_bytes() == before
    assert report["before"]["rows"] == 4
    assert report["after"]["rows"] == 2
    assert report["trimmed_cells"] == report["removed_blank_rows"] == report["removed_duplicate_rows"] == 1
    assert report["required_missing_rows"] == 1
    assert result["status"] == "REVIEW"
    output = Path(result["output"])
    with (output / "cleaned.csv").open(encoding="utf-8-sig", newline="") as handle:
        assert list(csv.reader(handle)) == [["id", "value"], ["001", "alpha"], ["002", ""]]
    with zipfile.ZipFile(output / "delivery.zip") as archive:
        assert set(archive.namelist()) == {"cleaned.csv", "report.json", "report.md", "README.txt"}
    draft = (output / "draft.md").read_text(encoding="utf-8")
    assert "alpha" not in draft and "001" not in draft and source.name not in draft
    assert json.loads((output / "draft_validation.json").read_text(encoding="utf-8"))["verdict"] == "BLOCK"
    reopened = Studio(studio.root)
    assert reopened.history()[0]["status"] == "REVIEW"
    assert "alpha" not in json.dumps(reopened.history())
    assert source.name not in json.dumps(reopened.history())


def test_no_rules_does_not_silently_delete_or_parse_values(tmp_path):
    source = csv_source(tmp_path, "id,date,amount\n001,01/02/03,1.200\n001,01/02/03,1.200\n,,\n")
    result = Studio(tmp_path / "state").run_data(source, CleaningOptions(trim=False, drop_blank=False))
    assert result["report"]["after"]["rows"] == 3
    assert result["report"]["after"]["duplicate_rows"] == 1
    assert "001,01/02/03,1.200" in (Path(result["output"]) / "cleaned.csv").read_text(encoding="utf-8-sig")


@pytest.mark.parametrize("text", ["", "a,a\n1,2\n", "a, \n1,2\n", "a,b\n1\n", "a,b\n1,2,3\n", 'a,b\n"unclosed,2'])
def test_bad_csv_is_rejected_and_failure_persisted(tmp_path, text):
    source = csv_source(tmp_path, text)
    studio = Studio(tmp_path / "state")
    with pytest.raises(InputError):
        studio.run_data(source, CleaningOptions())
    assert studio.history()[0]["status"] == "FAILED"
    assert not (Path(studio.history()[0]["output"]) / "manifest.json").exists()


def test_required_column_typo_is_rejected(tmp_path):
    with pytest.raises(InputError, match="필수 열"):
        Studio(tmp_path / "state").run_data(csv_source(tmp_path), CleaningOptions(required=("absent",)))


def test_formula_prefixes_are_escaped_in_headers_and_cells(tmp_path):
    source = csv_source(tmp_path, '=header,b\n" =HYPERLINK(""https://example.test"")",-12\n@cmd,+3\n')
    result = Studio(tmp_path / "state").run_data(source, CleaningOptions())
    with (Path(result["output"]) / "cleaned.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.reader(handle))
    assert rows[0][0] == "'=header"
    assert all(value.startswith("'") for row in rows[1:] for value in row)
    assert result["report"]["escaped_cells"] == 5


@pytest.mark.parametrize("delimiter,suffix", [("\t", ".tsv"), (";", ".csv")])
def test_korean_legacy_encoding_and_delimiters(tmp_path, delimiter, suffix):
    source = tmp_path / ("synthetic" + suffix)
    source.write_bytes(f"열1{delimiter}열2\n001{delimiter}합성값\n".encode("cp949"))
    header, rows = read_table(source, CleaningOptions(encoding="cp949", delimiter=delimiter))
    assert header == ["열1", "열2"] and rows == [["001", "합성값"]]
    with pytest.raises(InputError):
        read_table(source, CleaningOptions(delimiter=delimiter))


def test_limits_and_header_only_table(tmp_path, monkeypatch):
    source = csv_source(tmp_path, "a\n")
    assert read_table(source, CleaningOptions()) == (["a"], [])
    monkeypatch.setattr(studio_core, "MAX_ROWS", 1)
    source.write_text("a\n1\n2\n", encoding="utf-8")
    with pytest.raises(InputError, match="행"):
        read_table(source, CleaningOptions())
    monkeypatch.setattr(studio_core, "MAX_BYTES", 1)
    with pytest.raises(InputError, match="크기"):
        read_table(source, CleaningOptions())


def test_xlsx_explicit_sheet_dates_and_formula_rejection(tmp_path):
    from datetime import date
    source = tmp_path / "synthetic.xlsx"
    book = Workbook()
    book.active.title = "orders"
    book.active.append(["id", "date"])
    book.active.append(["001", date(2026, 9, 7)])
    book.create_sheet("other")
    book.save(source)
    with pytest.raises(InputError, match="여러 시트"):
        read_table(source, CleaningOptions())
    header, rows = read_table(source, CleaningOptions(sheet="orders"))
    assert header == ["id", "date"] and rows == [["001", "2026-09-07T00:00:00"]]
    book.active["B2"] = "=1+1"
    book.save(source)
    with pytest.raises(InputError, match="수식"):
        read_table(source, CleaningOptions(sheet="orders"))


def test_new_output_setting_unique_jobs_and_failed_write(tmp_path, monkeypatch):
    studio = Studio(tmp_path / "state")
    output = tmp_path / "deliveries"
    studio.set_output_root(str(output))
    assert Studio(studio.root).output_root() == output
    source = csv_source(tmp_path)
    first = studio.run_data(source, CleaningOptions())
    second = studio.run_data(source, CleaningOptions())
    assert first["output"] != second["output"]
    assert Path(first["output"]).parent == output
    with pytest.raises(InputError):
        studio.set_output_root("relative-folder")

    def fail(*args):
        raise OSError("synthetic sensitive content not for logs")
    monkeypatch.setattr(studio_core, "export_csv", fail)
    with pytest.raises(InputError) as caught:
        studio.run_data(source, CleaningOptions())
    assert "sensitive" not in str(caught.value)
    assert "sensitive" not in json.dumps(studio.history())
    assert studio.history()[0]["status"] == "FAILED"


def test_blog_uses_existing_validator_and_roundtrips_metadata(tmp_path):
    from blog_generator_app.platform_validators.runner import validate_platform
    studio = Studio(tmp_path / "state")
    content = "# 합성 원고\n\n짧은 검토용 본문"
    result = studio.save_blog(content, "워드프레스", "검토용 설명", "#태그")
    assert result["validation"] == validate_platform("워드프레스", content, "검토용 설명", "#태그")
    assert result["validation"]["verdict"] == "BLOCK" and result["status"] == "REVIEW"
    restored, meta = read_draft(Path(result["output"]) / "draft.md")
    assert restored == content and meta["meta"] == "검토용 설명"
    assert "합성 원고" not in json.dumps(studio.history(), ensure_ascii=False)
    with pytest.raises(InputError):
        studio.save_blog("", "워드프레스")
    with pytest.raises(InputError):
        studio.save_blog(content, "unknown")


def test_repository_synthetic_sample_pipeline(tmp_path):
    source = Path(__file__).resolve().parent.parent / "products/01-data-cleaning-toolkit/synthetic_sample_orders.csv"
    result = Studio(tmp_path / "state").run_data(source, CleaningOptions(), pipeline=True)
    with source.open(encoding="utf-8-sig", newline="") as handle:
        count = len(list(csv.reader(handle))) - 1
    assert result["report"]["before"]["rows"] == count
    assert (Path(result["output"]) / "delivery.zip").is_file()


def test_gui_pipeline_history_resume_and_blog_save(tmp_path):
    import tkinter as tk
    from studio_app import StudioFrame
    root = tk.Tk()
    root.withdraw()
    try:
        app = StudioFrame(root, Studio(tmp_path / "state"))
        app.pack(fill="both", expand=True)
        assert len(app.tabs.tabs()) == 6
        app.source.set(str(csv_source(tmp_path)))
        app.run_data(pipeline=True)
        deadline = time.monotonic() + 12
        while app.busy and time.monotonic() < deadline:
            root.update()
            time.sleep(.02)
        assert not app.busy
        assert "CSV·Excel" in app.editor.get("1.0", "end")
        assert len(app.history_tree.get_children()) == 1
        assert app.latest_output.is_dir()
        app.save_blog()
        deadline = time.monotonic() + 12
        while app.busy and time.monotonic() < deadline:
            root.update()
            time.sleep(.02)
        assert not app.busy
        assert "BLOCK" in app.blog_result.get("1.0", "end")
        assert not app.editor.edit_modified()
        assert len(app.history_tree.get_children()) == 2
    finally:
        root.destroy()


def test_control_center_navigation_keeps_studio_editor(tmp_path, monkeypatch):
    import studio_app
    from control_center_core import ControlCenterRepository
    from control_center_gui import 관제실
    monkeypatch.setattr(studio_app, "WORKSPACE", tmp_path)
    monkeypatch.setattr(관제실, "_start_auto_sync", lambda self: None)
    monkeypatch.setattr(관제실, "_start_queue_watch", lambda self: None)
    app = 관제실(ControlCenterRepository(tmp_path / "control"))
    app.withdraw()
    try:
        app.show_page("통합 도구")
        original = app.studio
        original.editor.insert("1.0", "편집 보존 테스트")
        app.show_page("홈")
        app.show_page("통합 도구")
        assert app.studio is original
        assert app.studio.editor.get("1.0", "end").strip() == "편집 보존 테스트"
    finally:
        app.destroy()
