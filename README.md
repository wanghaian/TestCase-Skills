# TestCase Skills · 测试用例工具集

[English](README.en.md) · [MIT](LICENSE)

Convert structured requirements into reviewable JSON cases and export them to Excel, XMind and CSV.

用一行写清一次操作和预期结果，将同一份需求转成可复核的用例草稿、评审记录和三种交付格式。七个命令既可以单独执行，也可以接入支持技能的客户端。全程不需要模型或在线账号。

![图书借阅示例生成的 3 条用例，选取 Excel 导出结果中的 5 列排版展示。](docs/preview.png)

_图书借阅示例生成的 3 条用例，选取 Excel 导出结果中的 5 列排版展示。_

## 安装与示例

建议 Python 3.12。在项目目录运行以下命令。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
casekit all examples/library.md --out output
python -m pip install pytest
python -m pytest -q
```

用作智能体技能时，将 skills 下所需的子目录放入客户端支持的技能目录，并保证客户端能从 PATH 调用已安装的 casekit。也可独立使用命令行。

打开 `output/review.md` 查看检查结果，核对 `output/cases.json`，再按需使用同目录的 `cases.xlsx`、`cases.xmind` 或 `cases.csv`。

## 输入约定

[图书馆示例](examples/library.md) 中的前两条需求会归入同一个模块。

```md
# 借阅
- 选择可借图书并确认借阅 => 借阅记录中新添一本图书
- 再次尝试借阅已借出的图书 => 显示当前不可借
```

Markdown 标题代表模块，每个非空正文行生成一个草稿。按“操作 => 预期结果”编写，一行一条。TXT 采用同样约定，CSV 建议提供无表头的动作、预期两列。DOCX 抽取段落和表格，不做图片识别。普通长篇文档要先提炼成可验收的条目，程序不会推断缺失的业务规则。

```sh
casekit convert examples/library.md --out output
casekit draft examples/library.md --out output
casekit review output/cases.json --out reviewed
casekit excel output/cases.json --out reviewed
casekit xmind output/cases.json --out reviewed
casekit csv output/cases.json --out reviewed
```

用例 JSON 为对象数组，各项使用 id、name、module、preconditions、steps、expected_result、priority、test_type。复核 review.md，并手动调整优先级及业务预期。缺少步骤或预期时停止导出。使用新目录可避免覆盖上次输出。CSV 使用 UTF-8 BOM，需要根据目标工具模板调整列名和枚举。

## 许可

本项目采用 [MIT 许可证](LICENSE)。分发时请保留版权和许可声明。
