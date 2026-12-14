"""Local requirements conversion, case drafting, review and export."""

import argparse, csv, json, re
from pathlib import Path
from casekit.exporters.test_case_designer import TestCase
from casekit.exporters.excel_exporter import ExcelExporter
from casekit.exporters.xmind_exporter import XMindExporter
from casekit.exporters.review_reporter import ReviewReporter


def convert(path):
    if path.suffix.lower() == ".docx":
        from docx import Document

        doc = Document(path)
        lines = [
            ("# " if p.style.name.startswith("Heading") else "") + p.text
            for p in doc.paragraphs
        ]
        lines.extend(
            " | ".join(cell.text for cell in row.cells)
            for table in doc.tables
            for row in table.rows
        )
        return "\n".join(lines)
    if path.suffix.lower() not in (".md", ".txt", ".csv"):
        raise ValueError("Supported formats: Markdown, TXT, CSV, DOCX")
    text = path.read_text(encoding="utf-8-sig")
    if path.suffix.lower() == ".csv":
        return "\n".join(
            " => ".join(row) for row in csv.reader(text.splitlines()) if row
        )
    return text


def draft(text):
    module = "通用"
    cases = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            module = line.lstrip("# ").strip() or "通用"
            continue
        action, _, expected = re.sub(r"^([-*+] |\d+[.)、]\s*)", "", line).partition(
            "=>"
        )
        if not action.strip():
            raise ValueError("步骤不能为空")
        cases.append(
            TestCase(
                id=f"TC{len(cases) + 1:04}",
                module=module,
                name=action.strip()[:100],
                steps=action.strip(),
                expected_result=expected.strip(),
            )
        )
    if not cases:
        raise ValueError("没有可转换的需求条目")
    return cases


def read_cases(path):
    rows = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(rows, list):
        raise ValueError("用例需要是 JSON 数组")
    cases = [TestCase.model_validate(row) for row in rows]
    if len(set(c.id for c in cases)) != len(cases) or any(
        not c.id.strip() or not c.name.strip() for c in cases
    ):
        raise ValueError("编号和名称必填，编号不能重复")
    return cases


def csv_export(cases, path):
    def safe(s):
        return "'" + s if s.lstrip().startswith(("=", "+", "-", "@")) else s

    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(
            ["所属模块", "用例标题", "前置条件", "步骤", "预期", "优先级", "用例类型"]
        )
        for c in cases:
            writer.writerow(
                list(
                    map(
                        safe,
                        [
                            c.module,
                            c.name,
                            c.preconditions,
                            c.steps,
                            c.expected_result,
                            c.priority,
                            c.test_type,
                        ],
                    )
                )
            )


def run(mode, path, out):
    out.mkdir(parents=True, exist_ok=True)
    if mode in ("convert", "draft", "all") and path.suffix.lower() != ".json":
        text = convert(path)
        (out / "requirements.md").write_text(text, encoding="utf-8")
        if mode == "convert":
            return True
        cases = draft(text)
        (out / "cases.json").write_text(
            json.dumps([c.model_dump() for c in cases], ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        if mode == "draft":
            return True
    else:
        cases = read_cases(path)
    review = ReviewReporter.review(cases)
    (out / "review.md").write_text(ReviewReporter.to_markdown(review), encoding="utf-8")
    if not review.passed:
        return False
    if mode in ("all", "excel"):
        ExcelExporter.export(cases, out / "cases.xlsx")
    if mode in ("all", "xmind"):
        XMindExporter.export(cases, out / "cases.xmind")
    if mode in ("all", "csv"):
        csv_export(cases, out / "cases.csv")
    return True


def main():
    p = argparse.ArgumentParser()
    p.add_argument(
        "mode", choices=["convert", "draft", "review", "excel", "xmind", "csv", "all"]
    )
    p.add_argument("input", type=Path)
    p.add_argument("--out", type=Path, default=Path("output"))
    args = p.parse_args()
    try:
        if not run(args.mode, args.input, args.out):
            p.error("请先处理 review.md 中的缺失项")
    except (OSError, ValueError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
