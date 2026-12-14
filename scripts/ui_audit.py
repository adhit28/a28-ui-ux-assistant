#!/usr/bin/env python3
"""Capture quick UI audit evidence with Playwright when available.

Outputs screenshots and a JSON report with console and page errors, horizontal
overflow, and small tap target observations across common viewports.
"""

import argparse
import asyncio
import json
import re
import sys
import tempfile
from pathlib import Path


DEFAULT_VIEWPORTS = {
    "mobile-360": (360, 740),
    "phone-390": (390, 844),
    "tablet-768": (768, 1024),
    "desktop-1280": (1280, 800),
    "desktop-1440": (1440, 900),
}


CHECKS_SCRIPT = """(minTarget) => {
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
}"""


def parse_viewport(value):
    match = re.fullmatch(r"([a-zA-Z0-9][a-zA-Z0-9._-]*)=([0-9]+)[xX]([0-9]+)", value)
    if not match:
        raise argparse.ArgumentTypeError("Use label=WIDTHxHEIGHT, e.g. mobile=390x844")
    label, width, height = match.groups()
    dimensions = (int(width), int(height))
    if min(dimensions) < 1:
        raise argparse.ArgumentTypeError("Viewport dimensions must be positive")
    return label, dimensions


def build_parser():
    parser = argparse.ArgumentParser(
        description="Audit a rendered web UI with Playwright screenshots and basic layout checks."
    )
    parser.add_argument("url", help="URL to audit, e.g. http://localhost:5173/dashboard")
    parser.add_argument(
        "--out",
        default=None,
        help="Fresh evidence directory. Defaults to a private system temporary directory.",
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
        help="Optional settling time in milliseconds after navigation and readiness checks.",
    )
    parser.add_argument(
        "--ready-selector",
        help="Playwright selector for a visible element that signals the intended view is ready.",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=30000,
        help="Maximum wait for individual navigation, readiness, and screenshot operations in milliseconds.",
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


def evidence_directory(output, labels):
    if output:
        folder = Path(output).expanduser()
        folder.mkdir(mode=0o700, parents=True, exist_ok=True)
        for name in ["report.json", *(f"{label}.png" for label in labels)]:
            target = folder / name
            if target.exists() or target.is_symlink():
                raise FileExistsError(f"Choose a fresh --out directory. Found {target}")
        return folder

    temp = Path(tempfile.gettempdir()).resolve()
    if Path.cwd() in (temp, *temp.parents) or any((p / ".git").exists() for p in (temp, *temp.parents)):
        raise ValueError("Choose a fresh --out directory outside the project.")
    return Path(tempfile.mkdtemp(prefix="ui-audit-", dir=temp))


async def audit(args):
    try:
        from playwright.async_api import Error, async_playwright
    except ImportError:
        print(
            "Playwright is not installed for this Python. Install it or use available MCP/browser tools.",
            file=sys.stderr,
        )
        return 2

    viewports = dict(args.viewport or DEFAULT_VIEWPORTS.items())
    out_dir = evidence_directory(args.out, viewports)
    report = {
        "url": args.url,
        "outDir": str(out_dir),
        "viewports": {},
    }

    async with async_playwright() as p:
        try:
            browser = await p.chromium.launch(chromium_sandbox=True)
        except Error as exc:
            print(f"Could not start Playwright Chromium: {exc}", file=sys.stderr)
            return 2

        try:
            for label, (width, height) in viewports.items():
                page = None
                console_messages = []
                page_errors = []
                result = {
                    "size": {"width": width, "height": height},
                    "status": None,
                    "screenshot": None,
                    "checks": None,
                }
                report["viewports"][label] = result

                try:
                    page = await browser.new_page(viewport=result["size"])
                    page.set_default_timeout(args.timeout)
                    page.on(
                        "console",
                        lambda msg, messages=console_messages: messages.append(
                            {"type": msg.type, "text": msg.text[:500]}
                        ),
                    )
                    page.on(
                        "pageerror", lambda error, errors=page_errors: errors.append(str(error)[:500])
                    )
                    response = await page.goto(args.url, wait_until="domcontentloaded")
                    result["status"] = response.status if response else None
                    if args.ready_selector:
                        await page.locator(args.ready_selector).first.wait_for(state="visible")
                    if args.wait:
                        await page.wait_for_timeout(args.wait)
                    screenshot_path = out_dir / f"{label}.png"
                    pixels = await page.screenshot(full_page=args.full_page)
                    with screenshot_path.open("xb") as capture:
                        capture.write(pixels)
                    result["screenshot"] = str(screenshot_path)
                    result["checks"] = await page.evaluate(CHECKS_SCRIPT, args.tap_target)
                except Error as exc:
                    result["error"] = str(exc)
                finally:
                    if page is not None:
                        try:
                            await page.close()
                        except Error as exc:
                            result.setdefault("error", str(exc))
                    result["consoleErrors"] = [
                        item for item in console_messages if item["type"] in {"error", "warning"}
                    ][:50]
                    result["pageErrors"] = page_errors[:50]
        finally:
            try:
                await browser.close()
            except Error as exc:
                report["error"] = f"Could not close Chromium: {exc}"

    report_path = out_dir / "report.json"
    with report_path.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2)
    print(str(report_path))
    has_errors = "error" in report or any("error" in result for result in report["viewports"].values())
    return 1 if has_errors else 0


def main():
    parser = build_parser()
    args = parser.parse_args()
    labels = [label.casefold() for label, _ in args.viewport or []]
    if len(labels) != len(set(labels)):
        parser.error("--viewport labels must be unique, ignoring case")
    if args.wait < 0 or args.timeout < 1 or args.tap_target < 1:
        parser.error("--wait must be non-negative; --timeout and --tap-target must be positive")
    try:
        raise SystemExit(asyncio.run(audit(args)))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
