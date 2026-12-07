# page-snapshot-tool

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

A small CLI that saves a **full-page screenshot** and a **clean text
snapshot** of a web page, side by side, with timestamped file names.
Handy for archiving pages, debugging scrapers, or feeding page text to an LLM.

## Install

```bash
git clone https://github.com/elenamarsh-dev/page-snapshot-tool.git
cd page-snapshot-tool
pip install -r requirements.txt
playwright install chromium
```

## Usage

```bash
python -m page_snapshot https://example.com
python -m page_snapshot https://news.ycombinator.com --output out --width 1024 --wait-ms 2000
```

Output:

```text
screenshot: snapshots/example.com_20260101-120000.png
text:       snapshots/example.com_20260101-120000.txt
```

Options:

| Flag | Default | Meaning |
| --- | --- | --- |
| `--output` | `snapshots` | output folder |
| `--width` | `1280` | viewport width in px |
| `--wait-ms` | `1000` | extra wait after page load (for slow JS) |

Errors (bad URL, unreachable host, timeout) print one clear message to
stderr and exit non-zero — no tracebacks in normal use.

## Tests

The text-cleaning helper is unit-tested without a browser:

```bash
pip install pytest
pytest
```

## License

MIT — see [LICENSE](LICENSE).
