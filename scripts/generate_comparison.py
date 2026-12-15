#!/usr/bin/env python3
"""Build a single offline HTML comparison from approved pairs of PNG captures."""

import argparse
import base64
import io
import json
import os
import secrets
import tempfile
from datetime import datetime
from pathlib import Path


TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "comparison-template.html"


def nonempty(value):
    value = value.strip()
    if not value:
        raise argparse.ArgumentTypeError("Provide nonempty text.")
    return value


def report_parser(description):
    parser = argparse.ArgumentParser(description=description, allow_abbrev=False)
    parser.add_argument(
        "--approved",
        action="store_true",
        required=True,
        help="Confirm the user explicitly requested or accepted this report.",
    )
    parser.add_argument("--project-root", type=Path, default=Path.cwd(),
                        help="Target project (default: current directory)")
    parser.add_argument("--reports-dir", type=Path,
                        help="Reuse an established external report directory and layout")
    parser.add_argument("--out", type=Path, help="New .html file within the report directory")
    return parser


def parse_args():
    parser = report_parser(__doc__)
    parser.add_argument("--title", required=True, type=nonempty)
    parser.add_argument(
        "--pair", action="append", required=True, nargs=3, type=nonempty,
        metavar=("LABEL", "BEFORE.png", "AFTER.png"),
    )
    parser.add_argument("--view", action="append", nargs=3, type=nonempty, default=[],
                        metavar=("LABEL", "PAGE", "DEVICE"),
                        help="Group a pair by page and device (Mobile, Tablet or Desktop)")
    parser.add_argument("--captions", action="append", nargs=3, type=nonempty, default=[],
                        metavar=("LABEL", "BEFORE_TEXT", "AFTER_TEXT"),
                        help="Explain the observed problem and result for a matching --pair label")
    for kind in ("change", "check"):
        parser.add_argument("--view-" + kind, action="append", nargs=2, type=nonempty,
                            default=[], metavar=("LABEL", "TEXT"))
    parser.add_argument("--change", required=True, action="append", type=nonempty)
    parser.add_argument("--check", required=True, action="append", type=nonempty)
    parser.add_argument("--limit", action="append", type=nonempty, default=[])
    args = parser.parse_args()
    labels = [label.casefold() for label, _, _ in args.pair]
    if len(set(labels)) != len(labels):
        parser.error("Each view needs a unique label.")

    args.details = {key: {} for key in labels}
    for label, page, device in args.view:
        details = args.details.get(label.casefold())
        if details is None or details:
            parser.error("Each --view must name an existing pair exactly once.")
        if device.lower() not in ("mobile", "tablet", "desktop"):
            parser.error("Use Mobile, Tablet or Desktop for the device.")
        details.update(page=page, device=device.capitalize())
    for label, before, after in args.captions:
        details = args.details.get(label.casefold())
        if details is None:
            parser.error("--captions needs the same label as a --pair.")
        if "captions" in details:
            parser.error("Use --captions only once per pair.")
        details["captions"] = {"before": before, "after": after}
    for kind in ("change", "check"):
        for label, note in getattr(args, "view_" + kind):
            if label.casefold() not in args.details:
                parser.error(f"Unknown pair for --view-{kind}.")
            args.details[label.casefold()].setdefault(kind + "s", []).append(note)
    return args


def read_capture(path):
    from PIL import Image

    # Re-encode only the pixels. Never copy PNG text, camera or location metadata.
    try:
        capture = Image.open(path, formats=["PNG"])
    except Image.DecompressionBombError as error:
        raise ValueError("PNG exceeds the safe pixel limit.") from error
    with capture as image:
        if getattr(image, "is_animated", False):
            raise ValueError("Use a single static PNG per capture.")
        mode = "RGBA" if "A" in image.getbands() or "transparency" in image.info else "RGB"
        pixels = image.convert(mode)
        pixels.info.clear()
        buffer = io.BytesIO()
        pixels.save(buffer, format="PNG")
        return pixels.size, "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def read_pair(label, before, after):
    size, left = read_capture(before)
    other_size, right = read_capture(after)
    if size != other_size:
        raise ValueError(f"Capture dimensions differ for {label}. Use the same viewport and crop.")
    return {"label": label, "width": size[0], "height": size[1], "before": left, "after": right}


def render_template(template, data):
    # Keep user text inside the inert JSON block, including literal closing tags.
    serialized = json.dumps(data, separators=(",", ":")).replace("<", r"\u003c")
    return template.read_text(encoding="utf-8").replace("{{COMPARISON_DATA}}", serialized)


def make_report(args):
    views = [{**read_pair(label, before, after), **args.details[label.casefold()]}
             for label, before, after in args.pair]

    data = {
        "title": args.title,
        "date": datetime.now().date().isoformat(),
        "views": views,
        "changes": args.change,
        "checks": args.check,
        "limits": args.limit,
    }
    return render_template(TEMPLATE, data)


def git_roots(path):
    # A linked worktree has a .git file. Include enclosing checkouts as well.
    return [p for p in (path, *path.parents) if (p / ".git").exists()]


def report_path(args, report_type="ui-comparison", *, allow_parent=False):
    project = args.project_root.expanduser().resolve(strict=True)
    if not project.is_dir():
        raise ValueError("Expected a project directory.")
    roots = git_roots(project)
    if roots:
        project = roots[-1]
    if args.reports_dir:
        root = args.reports_dir.expanduser().resolve(strict=True)
        if not root.is_dir():
            raise ValueError("Expected an existing external report directory.")
    else:
        root = project.with_name(project.name + "-reports")
        if root.is_symlink():
            raise ValueError("Specify the real external report directory with --reports-dir.")

    now = datetime.now()
    dated = root / report_type / now.date().isoformat()
    if args.out:
        if args.out.suffix.lower() != ".html":
            raise ValueError("Use an .html output filename.")
        requested = args.out.expanduser()
        parent = requested.parent.resolve()
        if not args.reports_dir and parent != dated:
            raise ValueError(f"Use {dated} or specify an existing external --reports-dir.")
        path = parent / requested.name
    else:
        folder = root if args.reports_dir else dated
        path = folder / f"{now:%H%M%S}-{secrets.token_hex(4)}.html"

    parent = path.parent.resolve()
    # A flat layout explicitly selected beside the checkout cannot target a subfolder.
    flat = allow_parent and root == parent == project.parent
    # Check directory identity too, including case aliases on macOS.
    if (any(p.exists() and p.samefile(project) for p in (root, *root.parents))
            or (not flat and root.exists() and any(p.samefile(root) for p in project.parents))
            or root not in (parent, *parent.parents) or parent != path.parent or git_roots(parent)):
        raise ValueError("Keep reports in one external folder outside the project and Git.")
    return path


def save_new(path, document):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    # Expose only a complete file, without replacing another run's output.
    with tempfile.TemporaryDirectory(dir=path.parent) as scratch:
        staged = Path(scratch) / "report.html"
        staged.write_text(document, encoding="utf-8")
        staged.chmod(0o600)
        os.link(staged, path)


def main():
    args = parse_args()
    try:
        from PIL import Image

        path = report_path(args)
        save_new(path, make_report(args))
    except ImportError:
        raise SystemExit("Pillow is required to process screenshot pixels.")
    except FileExistsError:
        raise SystemExit("Output already exists. Choose a new report filename.")
    except (OSError, RuntimeError, ValueError, SyntaxError, Image.DecompressionBombError) as error:
        raise SystemExit(f"Cannot generate comparison: {error}")
    print(path)


if __name__ == "__main__":
    main()
