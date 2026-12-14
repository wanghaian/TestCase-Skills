# TestCase-Skills

[简体中文](README.md) · [MIT](LICENSE)

Convert structured requirements into reviewable JSON cases and export them to Excel, XMind and CSV.

![TestCase-Skills example](docs/preview.png)

## Make three cases

Use Python 3.12. Run the following commands from the repository root.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
casekit all examples/library.md --out output
python -m pip install pytest
python -m pytest -q
```

Inspect `output/cases.json` and `output/review.md`, then open `cases.xlsx`, `cases.xmind` or `cases.csv` in the same directory. The [sample](examples/library.md) contains two modules and three cases.

## Input contract

```md
# Returns
- Return a borrowed book => The loan is marked returned
```

A heading sets the module. Each nonempty body line becomes one draft. The tool also accepts TXT, two-column headerless CSV and DOCX paragraphs and tables. It does not infer missing requirements or perform OCR. Review priorities and expected results before import. Missing steps or expectations block export.

Use `casekit --help` for individual stages. To use the skills, install selected subdirectories of [skills](skills) in your client and ensure `casekit` is available on its PATH.

## License

[MIT](LICENSE). Keep the copyright and license notices when redistributing the software.
