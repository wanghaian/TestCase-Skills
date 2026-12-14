---
name: test-case-workflow
description: 将需求转换成用例草稿，评审后导出 Excel、XMind 和 CSV。
---

# 将需求转换成用例草稿，评审后导出 Excel、XMind 和 CSV。

只使用用户指定的本地输入。确认 casekit 命令可用，首次使用时在 TestCase-Skills 根目录运行 `python -m pip install .`。在新的输出目录执行以下命令，将路径替换成实际路径。

```sh
casekit all "需求.md" --out "draft-output"
```

读取标题和验收条件。使用明确的动作和可观察结果，复核草稿后再导出。 若输入有歧义，保留待确认项。输出中区分程序检查和人工核对，报告实际生成的文件路径。
