---
name: json-test-case-generator
description: 根据结构化验收条目生成 JSON 测试用例草稿。
---

# 根据结构化验收条目生成 JSON 测试用例草稿。

只使用用户指定的本地输入。确认 casekit 命令可用，首次使用时在 TestCase-Skills 根目录运行 `python -m pip install .`。在新的输出目录执行以下命令，将路径替换成实际路径。

```sh
casekit draft "需求.md" --out "draft-output"
```

每行使用 动作 => 预期，标题作为模块。列出没有明确预期的条目，不猜测规则。 若输入有歧义，保留待确认项。输出中区分程序检查和人工核对，报告实际生成的文件路径。
