---
name: zentao-csv-test-case-exporter
description: 导出测试用例通用中文 CSV，用于手动映射导入。
---

# 导出测试用例通用中文 CSV，用于手动映射导入。

只使用用户指定的本地输入。确认 casekit 命令可用，首次使用时在 TestCase-Skills 根目录运行 `python -m pip install .`。在新的输出目录执行以下命令，将路径替换成实际路径。

```sh
casekit csv "cases.json" --out "draft-output"
```

核对 cases.csv 的列名、编码与目标模板，按需要映射优先级和模块。不要自动上传。 若输入有歧义，保留待确认项。输出中区分程序检查和人工核对，报告实际生成的文件路径。
