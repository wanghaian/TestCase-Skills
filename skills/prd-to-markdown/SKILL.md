---
name: prd-to-markdown
description: 将本地 DOCX、TXT、CSV 或 Markdown 需求整理为 Markdown。
---

# 将本地 DOCX、TXT、CSV 或 Markdown 需求整理为 Markdown。

只使用用户指定的本地输入。确认 casekit 命令可用，首次使用时在 TestCase-Skills 根目录运行 `python -m pip install .`。在新的输出目录执行以下命令，将路径替换成实际路径。

```sh
casekit convert "需求.md" --out "draft-output"
```

检查 requirements.md 中的标题、正文和表格。图片需单独核实。 若输入有歧义，保留待确认项。输出中区分程序检查和人工核对，报告实际生成的文件路径。
