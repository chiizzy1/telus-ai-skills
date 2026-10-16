#!/usr/bin/env python3
"""
Screenshot the Primary Evidence page for upload (§3.4.1).

    python3 telus-ai-skills/poi-closures-evaluator/scripts/evidence_shot.py <url> [--find "4506 Lorain"] [--full]

§3.4.1 asks for "the parts of the webpage that is most relevant". With --find, the
page scrolls to the first match of that text and outlines it, so the address on a
Wayback capture or the date on a post is in frame. A Wayback page keeps its
toolbar, which shows the capture date the evidence depends on.

Street Imagery as primary evidence needs no screenshot. Every other type does,
Wayback Machine included since the June 2026 update.

The upload box takes 2 MB at most. A PNG over the limit is retaken as JPEG at
falling quality until it fits.
"""

from __future__ import annotations

import argparse
import re
import sys
import time
from datetime import datetime
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parent.parent.parent.parent
OUT_DIR = WORKSPACE / "TELUS-TASKS" / "url_content" / "evidence"

MAX_BYTES = 1_900_000  # the upload box says 2 MB; keep a margin
JPEG_QUALITY = (85, 70, 55, 40)

CONSENT = ("Reject all", "Accept all", "Accept", "I agree", "Agree", "Got it", "OK",
           "Allow all", "Only allow essential cookies", "Decline optional cookies")


def slug(url: str) -> str:
    s = re.sub(r"^https?://(www\.)?", "", url)
    s = re.sub(r"^web\.archive\.org/web/(\d{8})\d*/(https?://)?(www\.)?", r"wayback-\1-", s)
    return re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-")[:70]


def shoot(url: str, out: Path, find: str | None, full: bool) -> tuple[Path, str]:
    from playwright.sync_api import sync_playwright

    note = ""
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1366, "height": 900},
                                locale="en-US")
        try:
            from playwright_stealth import stealth_sync  # type: ignore
            stealth_sync(page)
        except Exception:
            pass
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        time.sleep(4)
        for label in CONSENT:
            try:
                page.get_by_role("button", name=label, exact=True).first.click(timeout=800)
                time.sleep(1)
                break
            except Exception:
                continue
        if find:
            try:
                target = page.get_by_text(find, exact=False).first
                target.scroll_into_view_if_needed(timeout=5000)
                target.evaluate("el => { el.style.outline = '3px solid #e11d48';"
                                " el.style.outlineOffset = '2px'; }")
                page.evaluate("window.scrollBy(0, -200)")
                time.sleep(1)
                note = f"scrolled to and outlined “{find}”"
            except Exception:
                note = (f"“{find}” not found on the rendered page — the screenshot shows "
                        "the top of the page. Check the page actually carries it.")
        page.screenshot(path=str(out), full_page=full)
        if out.stat().st_size > MAX_BYTES:
            png = out
            for q in JPEG_QUALITY:
                out = png.with_suffix(".jpg")
                page.screenshot(path=str(out), full_page=full, type="jpeg", quality=q)
                if out.stat().st_size <= MAX_BYTES:
                    break
            png.unlink(missing_ok=True)
            if out.stat().st_size > MAX_BYTES:
                note += (" Still over 2 MB at the lowest quality. Drop --full, or "
                         "crop the image before uploading.")
        browser.close()
    return out, note.strip()


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Screenshot the primary evidence page.")
    ap.add_argument("url")
    ap.add_argument("--find", default=None,
                    help="Text to scroll to and outline, e.g. the street number and name.")
    ap.add_argument("--full", action="store_true", help="Capture the whole page.")
    ap.add_argument("--out", default=None, help="Output PNG path.")
    args = ap.parse_args(argv)

    try:
        import playwright  # noqa: F401
    except ImportError:
        print("Playwright is not installed. Install it with:\n"
              "  python3 -m pip install --user playwright && "
              "python3 -m playwright install chromium", file=sys.stderr)
        return 2

    if args.out:
        out = Path(args.out)
    else:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        out = OUT_DIR / f"{slug(args.url)}-{datetime.now():%Y%m%d-%H%M%S}.png"
    try:
        path, note = shoot(args.url, out, args.find, args.full)
    except Exception as exc:  # network, timeout, browser crash
        print(f"Screenshot failed: {exc}", file=sys.stderr)
        return 1
    print(f"SCREENSHOT: {path} ({path.stat().st_size / 1_000_000:.2f} MB)")
    if note:
        print(note)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
