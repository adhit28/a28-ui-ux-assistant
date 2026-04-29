#!/usr/bin/env python3
"""Capture quick UI audit evidence with Playwright when available.

Outputs screenshots plus a JSON report containing console errors, horizontal
overflow, and small tap target findings across common viewports.
"""

import argparse
import asyncio
import json
import sys
from datetime import datetime
from pathlib import Path


DEFAULT_VIEWPORTS = {
    "mobile-360": (360, 740),
    "phone-390": (390, 844),
    "tablet-768": (768, 1024),
    "desktop-1280": (1280, 800),
    "desktop-1440": (1440, 900),
}


def parse_viewport(value):
    if "=" not in value or "x" not in value:
        raise argparse.ArgumentTypeError("Use label=WIDTHxHEIGHT, e.g. mobile=390x844")
    label, size = value.split("=", 1)
    width, height = size.lower().split("x", 1)
    try:
        return label, (int(width), int(height))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Viewport dimensions must be integers") from exc


def build_parser():
    parser = argparse.ArgumentParser(
        description="Audit a rendered web UI with Playwright screenshots and basic layout checks."
    )
    parser.add_argument("url", help="URL to audit, e.g. http://localhost:5173/dashboard")
    parser.add_argument(
        "--out",
        default=None,
        help="Output directory. Defaults to ./ui-audit-YYYYmmdd-HHMMSS",
    )
    parser.add_argument(
        "--viewport",
        action="append",
        type=parse_viewport,
        help="Custom viewport label=WIDTHxHEIGHT. Can be passed multiple times.",
    )
    parser.add_argument(
        "--wait",
        type=int,
        default=1500,
        help="Milliseconds to wait after page load before checks.",
    )
    parser.add_argument(
        "--full-page",
        action="store_true",
        help="Capture full-page screenshots instead of viewport screenshots.",
    )
    parser.add_argument(
        "--tap-target",
        type=int,
        default=44,
        help="Minimum interactive target size in CSS pixels.",
    )
    return parser


async def audit(args):
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        print(
            "Playwright is not installed for this Python. Install it or use available MCP/browser tools.",
            file=sys.stderr,
        )
        return 2

    out_dir = Path(args.out or f"ui-audit-{datetime.now().strftime('%Y%m%d-%H%M%S')}")
    out_dir.mkdir(parents=True, exist_ok=True)
    viewports = dict(args.viewport or DEFAULT_VIEWPORTS.items())
    report = {
        "url": args.url,
        "outDir": str(out_dir),
        "viewports": {},
    }

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        try:
            for label, (width, height) in viewports.items():
                page = await browser.new_page(viewport={"width": width, "height": height})
                console_messages = []
                page.on(
                    "console",
                    lambda msg: console_messages.append(
                        {"type": msg.type, "text": msg.text[:500]}
                    ),
                )
                response = await page.goto(args.url, wait_until="networkidle")
                await page.wait_for_timeout(args.wait)
                screenshot_path = out_dir / f"{label}.png"
                await page.screenshot(path=str(screenshot_path), full_page=args.full_page)

                checks = await page.evaluate(
                    """(minTarget) => {
                        const doc = document.documentElement;
                        const body = document.body;
                        const overflow = Math.max(doc.scrollWidth, body ? body.scrollWidth : 0) - doc.clientWidth;
                        const selectors = 'button,a,input,select,textarea,[role="button"],[tabindex]:not([tabindex="-1"])';
                        const smallTargets = [...document.querySelectorAll(selectors)]
                          .map((el) => {
                            const rect = el.getBoundingClientRect();
                            const style = window.getComputedStyle(el);
                            const label = (el.innerText || el.getAttribute('aria-label') || el.getAttribute('title') || el.id || el.name || el.tagName).trim();
                            return {
                              label: label.slice(0, 80),
                              tag: el.tagName.toLowerCase(),
                              width: Math.round(rect.width),
                              height: Math.round(rect.height),
                              visible: rect.width > 0 && rect.height > 0 && style.visibility !== 'hidden' && style.display !== 'none'
                            };
                          })
                          .filter((item) => item.visible && (item.width < minTarget || item.height < minTarget))
                          .slice(0, 50);
                        return {
                          title: document.title,
                          viewport: { width: doc.clientWidth, height: window.innerHeight },
                          scrollWidth: Math.max(doc.scrollWidth, body ? body.scrollWidth : 0),
                          horizontalOverflow: Math.max(0, Math.round(overflow)),
                          smallTargets
                        };
                    }""",
                    args.tap_target,
                )

                report["viewports"][label] = {
                    "size": {"width": width, "height": height},
                    "status": response.status if response else None,
                    "screenshot": str(screenshot_path),
                    "consoleErrors": [
                        item for item in console_messages if item["type"] in {"error", "warning"}
                    ][:50],
                    "checks": checks,
                }
                await page.close()
        finally:
            await browser.close()

    report_path = out_dir / "report.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(str(report_path))
    return 0


def main():
    parser = build_parser()
    args = parser.parse_args()
    raise SystemExit(asyncio.run(audit(args)))


if __name__ == "__main__":
    main()
