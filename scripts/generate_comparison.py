#!/usr/bin/env python3
"""Build a single offline HTML comparison from approved pairs of PNG captures."""

import argparse
import base64
import io
import json
import os
import tempfile
from pathlib import Path


TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "comparison-template.html"


def nonempty(value):
    value = value.strip()
    if not value:
        raise argparse.ArgumentTypeError("Provide nonempty text.")
    return value


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument(
        "--approved",
        action="store_true",
        required=True,
        help="Confirm the user explicitly requested or accepted this report.",
    )
    parser.add_argument("--title", required=True, type=nonempty)
    parser.add_argument(
        "--pair", action="append", required=True, nargs=3, type=nonempty,
        metavar=("LABEL", "BEFORE.png", "AFTER.png"),
    )
    parser.add_argument("--change", required=True, action="append", type=nonempty)
    parser.add_argument("--check", required=True, action="append", type=nonempty)
    parser.add_argument("--limit", action="append", type=nonempty, default=[])
    parser.add_argument("--out", required=True, type=Path, help="New .html file")
    args = parser.parse_args()
    if args.out.suffix.lower() != ".html":
        parser.error("Use an .html output filename.")
    labels = [label.casefold() for label, _, _ in args.pair]
    if len(set(labels)) != len(labels):
        parser.error("Each view needs a unique label.")
    return args


def read_capture(path):
    from PIL import Image

    # Re-encode only the pixels. Never copy PNG text, camera or location metadata.
    with Image.open(path, formats=["PNG"]) as image:
        if getattr(image, "is_animated", False):
            raise ValueError("Use a single static PNG per capture.")
        mode = "RGBA" if "A" in image.getbands() or "transparency" in image.info else "RGB"
        pixels = image.convert(mode)
        pixels.info.clear()
        buffer = io.BytesIO()
        pixels.save(buffer, format="PNG")
        return pixels.size, "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def make_report(args):
    views = []
    for label, before, after in args.pair:
        size, left = read_capture(before)
        other_size, right = read_capture(after)
        if size != other_size:
            raise ValueError(f"Capture dimensions differ for {label}. Use the same viewport and crop.")
        views.append({"label": label, "width": size[0], "before": left, "after": right})

    data = {
        "title": args.title,
        "views": views,
        "changes": args.change,
        "checks": args.check,
        "limits": args.limit,
    }
    # Keep user text inside the inert JSON block, including literal closing tags.
    serialized = json.dumps(data, separators=(",", ":")).replace("<", r"\u003c")
    return TEMPLATE.read_text(encoding="utf-8").replace("{{COMPARISON_DATA}}", serialized)


def save_new(path, document):
    # Expose only a complete file, without replacing another run's output.
    with tempfile.TemporaryDirectory(dir=path.parent) as scratch:
        staged = Path(scratch) / "report.html"
        staged.write_text(document, encoding="utf-8")
        os.link(staged, path)


def main():
    args = parse_args()
    try:
        from PIL import Image

        save_new(args.out, make_report(args))
    except ImportError:
        raise SystemExit("Pillow is required to process screenshot pixels.")
    except FileExistsError:
        raise SystemExit("Output already exists. Choose a new report filename.")
    except (OSError, ValueError, SyntaxError, Image.DecompressionBombError) as error:
        raise SystemExit(f"Cannot generate comparison: {error}")
    print(args.out)


if __name__ == "__main__":
    main()
