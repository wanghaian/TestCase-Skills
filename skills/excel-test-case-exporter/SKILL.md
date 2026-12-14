---
name: excel-test-case-exporter
description: 把经过评审的测试用例 JSON 导出到 Excel。
---

# 把经过评审的测试用例 JSON 导出到 Excel。

只使用用户指定的本地输入。确认 casekit 命令可用，首次使用时在 TestCase-Skills 根目录运行 `python -m pip install .`。在新的输出目录执行以下命令，将路径替换成实际路径。

```sh
casekit excel "cases.json" --out "draft-output"
```

核对 cases.xlsx 中的行数、模块、编号和步骤。 若输入有歧义，保留待确认项。输出中区分程序检查和人工核对，报告实际生成的文件路径。
