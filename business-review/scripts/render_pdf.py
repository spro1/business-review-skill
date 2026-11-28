#!/usr/bin/env python3
"""Convert an HTML report to an A4 PDF.

Usage: python render_pdf.py report.html [report.pdf]

Tries Playwright (Chromium), then an installed Chrome/Chromium, then WeasyPrint.
On a machine without CJK fonts, Korean text renders as empty boxes, so open the
first page after converting and check it. (Linux: install fonts-noto-cjk.)
"""
import shutil
import subprocess
import sys
from pathlib import Path


def via_playwright(src: Path, dst: Path) -> bool:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return False
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(src.resolve().as_uri(), wait_until="load")
            page.pdf(path=str(dst), format="A4", print_background=True, prefer_css_page_size=True)
            browser.close()
        return True
    except Exception as e:  # e.g. browser binary not installed
        print(f"[playwright] failed: {e}", file=sys.stderr)
        return False


def via_chrome(src: Path, dst: Path) -> bool:
    for name in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "chrome", "msedge"):
        exe = shutil.which(name)
        if not exe:
            continue
        cmd = [exe, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
               f"--print-to-pdf={dst}", src.resolve().as_uri()]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0 and dst.exists():
            return True
        print(f"[{name}] failed: {r.stderr.strip()[:300]}", file=sys.stderr)
    return False


def via_weasyprint(src: Path, dst: Path) -> bool:
    try:
        from weasyprint import HTML
    except ImportError:
        return False
    try:
        HTML(filename=str(src)).write_pdf(str(dst))
        return True
    except Exception as e:
        print(f"[weasyprint] failed: {e}", file=sys.stderr)
        return False


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_suffix(".pdf")
    if not src.is_file():
        print(f"File not found: {src}", file=sys.stderr)
        return 1
    for fn in (via_playwright, via_chrome, via_weasyprint):
        if fn(src, dst):
            print(f"{dst} ({fn.__name__})")
            return 0
    print("No PDF converter found. Install one of:\n"
          "  pip install playwright && playwright install chromium\n"
          "  pip install weasyprint", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
