"""CLI: save a full-page screenshot and a text snapshot of a web page.

Usage:
    python -m page_snapshot https://example.com [--output snapshots]
                            [--width 1280] [--wait-ms 1000]

Files are written with timestamped names, e.g.
    snapshots/example.com_20260101-120000.png
    snapshots/example.com_20260101-120000.txt
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

from .clean import clean_text


def _slug(url: str) -> str:
    host = urlparse(url).hostname or "page"
    return host.replace(":", "_")


def take_snapshot(url: str, output_dir: Path, width: int = 1280, wait_ms: int = 1000) -> tuple:
    """Take the snapshot and return (png_path, txt_path). Raises on failure."""
    from playwright.sync_api import sync_playwright  # imported lazily for tests

    output_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    base = output_dir / f"{_slug(url)}_{stamp}"
    png_path = base.with_suffix(".png")
    txt_path = base.with_suffix(".txt")

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        try:
            page = browser.new_page(viewport={"width": width, "height": 900})
            page.goto(url, wait_until="load", timeout=30_000)
            if wait_ms:
                page.wait_for_timeout(wait_ms)
            page.screenshot(path=str(png_path), full_page=True)
            text = page.evaluate("() => document.body ? document.body.innerText : ''")
        finally:
            browser.close()

    txt_path.write_text(clean_text(text or ""), encoding="utf-8")
    return png_path, txt_path


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="page_snapshot",
                                     description="Screenshot + text snapshot of a web page")
    parser.add_argument("url", help="page URL (https://...)")
    parser.add_argument("--output", default="snapshots", help="output folder (default: snapshots)")
    parser.add_argument("--width", type=int, default=1280, help="viewport width in px (default: 1280)")
    parser.add_argument("--wait-ms", type=int, default=1000,
                        help="extra wait after load, in ms (default: 1000)")
    args = parser.parse_args(argv)

    if not args.url.startswith(("http://", "https://")):
        print(f"error: URL must start with http:// or https://: {args.url}", file=sys.stderr)
        return 2
    try:
        png_path, txt_path = take_snapshot(args.url, Path(args.output), args.width, args.wait_ms)
    except Exception as exc:  # graceful: one clear line, non-zero exit
        print(f"error: snapshot failed for {args.url}: {exc}", file=sys.stderr)
        return 1
    print(f"screenshot: {png_path}")
    print(f"text:       {txt_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
