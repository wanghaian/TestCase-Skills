---
name: test-case-reviewer
description: 检查测试用例 JSON 的步骤、预期、重复标题和优先级。
---

# 检查测试用例 JSON 的步骤、预期、重复标题和优先级。

只使用用户指定的本地输入。确认 casekit 命令可用，首次使用时在 TestCase-Skills 根目录运行 `python -m pip install .`。在新的输出目录执行以下命令，将路径替换成实际路径。

```sh
casekit review "cases.json" --out "draft-output"
```

读取 review.md 并按实际需求复核。优先列出缺少预期或步骤的条目。 若输入有歧义，保留待确认项。输出中区分程序检查和人工核对，报告实际生成的文件路径。
