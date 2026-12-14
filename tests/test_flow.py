import sys, csv, json, zipfile
from pathlib import Path
import pytest
from openpyxl import load_workbook

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "skills/test-case-workflow/scripts"))
import test_case_workflow as flow


def test_roundtrip(tmp_path):
    assert flow.run("all", root / "examples/library.md", tmp_path)
    rows = flow.read_cases(tmp_path / "cases.json")
    assert len(rows) == 3 and rows[-1].module == "归还"
    assert load_workbook(tmp_path / "cases.xlsx").active.max_row == 4
    assert (
        len(list(csv.reader((tmp_path / "cases.csv").open(encoding="utf-8-sig")))) == 4
    )
    with zipfile.ZipFile(tmp_path / "cases.xmind") as z:
        assert "归还" in z.read("content.json").decode()
    assert flow.run("review", tmp_path / "cases.json", tmp_path)


def test_incomplete(tmp_path):
    p = tmp_path / "draft.txt"
    p.write_text("待确认", encoding="utf-8")
    assert not flow.run("all", p, tmp_path)
    assert not (tmp_path / "cases.xlsx").exists()
    assert "FAIL" in (tmp_path / "review.md").read_text(encoding="utf-8")


def test_doc(tmp_path):
    from docx import Document

    doc = Document()
    doc.add_heading("模块", level=1)
    doc.add_paragraph("=1+1 => 显示数字")
    p = tmp_path / "doc.docx"
    doc.save(p)
    assert flow.run("all", p, tmp_path)
    assert "'=1+1" in (tmp_path / "cases.csv").read_text(encoding="utf-8-sig")
    assert all(
        c.data_type != "f" for c in load_workbook(tmp_path / "cases.xlsx").active[2]
    )


def test_reject_duplicates(tmp_path):
    p = tmp_path / "bad.json"
    p.write_text(json.dumps([{"id": "x", "name": "y"}] * 2))
    with pytest.raises(ValueError):
        flow.read_cases(p)
