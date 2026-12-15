#!/usr/bin/env python3
"""Build one offline Improvement Summary from a reviewed JSON brief and local Git history."""

import json
import sys
from datetime import date
from pathlib import Path

if __name__ == "__main__":
    sys.dont_write_bytecode = True

from generate_comparison import (
    read_capture, read_pair, render_template, report_parser, report_path, save_new,
)
from summary_history import collect_history


TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "improvement-summary-template.html"


def text(obj, key, default=None):
    if not isinstance(obj, dict):
        raise ValueError("Expected a JSON object.")
    if key not in obj and default is not None:
        return default
    value = obj.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Provide nonempty text for {key}.")
    return value.strip()


def items(obj, key):
    rows = obj.get(key, [])
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        raise ValueError(f"Provide a list of objects for {key}.")
    return rows


def checks(brief):
    results = []
    for row in items(brief, "checks"):
        kind, status = text(row, "kind"), text(row, "status")
        if kind not in ("test", "browser", "deployment", "other"):
            raise ValueError("Use test, browser, deployment or other for kind.")
        if status not in ("verified", "failed", "unknown", "skipped"):
            raise ValueError("Use verified, failed, unknown or skipped for status.")
        observed = status in ("verified", "failed")
        target = observed and kind == "deployment"
        result = dict(kind=kind, status=status, text=text(row, "text"),
                      source=text(row, "source", None if observed else ""),
                      environment=text(row, "environment", None if target else ""),
                      revision=text(row, "revision", None if target else ""))
        if "count" in row or "metric" in row:
            count = row.get("count")
            if status != "verified" or type(count) is not int or count < 0:
                raise ValueError("Use nonnegative integer counts only on verified checks.")
            result.update(count=count, metric=text(row, "metric"))
        results.append(result)
    for kind, message in (("test", "No test results supplied."),
                          ("deployment", "No deployment record supplied.")):
        if not any(row["kind"] == kind for row in results):
            results.append(dict(kind=kind, status="unknown", text=message))
    return results


def add_history(data, brief, project):
    start, end = date.fromisoformat(data["start"]), date.fromisoformat(data["end"])
    data["start"], data["end"] = start.isoformat(), end.isoformat()
    authors = brief.get("authors", [data["author"]])
    history, limitation = collect_history(project, authors, start, end, data["timezone"],
                                          text(brief, "ref", "HEAD"))
    data["historyNote"] = limitation

    # Never infer release membership from proximity in the calendar. Resolve
    # supplied IDs against the selected author's in-range commits only.
    def resolve(prefix):
        if not isinstance(prefix, str) or len(prefix) < 8:
            raise ValueError("Use at least eight characters per Git hash.")
        matches = [row for row in history if row["hash"].startswith(prefix.lower())]
        if len(matches) != 1:
            raise ValueError("A commit ID is ambiguous or outside the selected author, dates or ref.")
        return matches[0]

    titles = brief.get("commitTitles", {})
    if not isinstance(titles, dict):
        raise ValueError("Use a commitTitles object keyed by Git hash.")
    if history:
        for prefix in titles:
            row = resolve(prefix)
            if "title" in row:
                raise ValueError("Supply only one title per commit.")
            row["title"] = text(titles, prefix)

    def selected(record):
        ids = record.get("commits", [])
        if not isinstance(ids, list):
            raise ValueError("Use a list of Git hashes for commits.")
        return [resolve(key) for key in ids] if history else []

    for group, record in zip(data["groups"], brief["groups"]):
        linked = selected(record)
        for commit in linked:
            commit.setdefault("title", group["title"])
        if not linked and not group["source"]:
            group["source"] = "Contribution evidence unavailable."

    releases, assigned = [], set()
    for row in items(brief, "releases"):
        release = {key: text(row, key) for key in ("date", "title", "text", "source")}
        released = date.fromisoformat(release["date"])
        if not start <= released <= end:
            raise ValueError("Release date is outside the report period.")
        commits = selected(row)
        for commit in commits:
            if commit["hash"] in assigned:
                raise ValueError("Assign each commit to its first confirmed release only.")
            assigned.add(commit["hash"])
        release.update(date=released.isoformat(), revision=text(row, "revision", ""), commits=commits)
        releases.append(release)
    data["releases"] = sorted(releases, key=lambda row: row["date"])
    data["remaining"] = [row for row in history if row["hash"] not in assigned]
    data["commitCount"] = len(history)


def add_visuals(data, brief, folder):
    data["views"] = []
    data["notes"] = []
    labels = set()
    if "logo" in brief:
        try:
            _, data["logo"] = read_capture(folder / text(brief, "logo"))
        except FileNotFoundError:
            print("Logo missing. Using the project initials.", file=sys.stderr)
    for group, row in enumerate(items(brief, "groups")):
        for pair in items(row, "pairs"):
            label = text(pair, "label")
            if label.casefold() in labels:
                raise ValueError("Each comparison needs a unique label.")
            labels.add(label.casefold())
            before, after = (text(pair, key, "") for key in ("before", "after"))
            if not all(path and (folder / path).is_file() for path in (before, after)):
                data["notes"].append(f"{label} omitted because a capture was missing.")
                continue
            view = read_pair(label, folder / before, folder / after)
            captions = {key: text(pair.get("captions"), key) for key in ("before", "after")}
            view.update(group=group, captions=captions, context=text(pair, "context", ""))
            data["views"].append(view)
    if not labels:
        data["notes"].append("No matched screenshots supplied.")


def make_report(args):
    brief = json.loads(args.input.read_text(encoding="utf-8"))
    data = {key: text(brief, key) for key in ("project", "author", "start", "end", "summary")}
    data.update(title=text(brief, "title", data["project"] + " improvements"),
                label=text(brief, "label", "Improvement summary"),
                timezone=text(brief, "timezone", "UTC"), checks=checks(brief))
    data["groups"] = [dict(title=text(row, "title"), text=text(row, "text"),
                           source=text(row, "source", "")) for row in items(brief, "groups")]
    if not data["groups"]:
        raise ValueError("Supply at least one benefit group.")
    add_history(data, brief, args.project_root.expanduser().resolve())
    if data["historyNote"]:
        print(data["historyNote"], file=sys.stderr)
    add_visuals(data, brief, args.input.parent)
    for note in data["notes"]:
        print(note, file=sys.stderr)
    return render_template(TEMPLATE, data)


def main():
    parser = report_parser(__doc__)
    parser.add_argument("--input", type=Path, required=True, help="Private JSON brief")
    args = parser.parse_args()
    try:
        path = report_path(args, "improvement-summary", allow_parent=True)
        save_new(path, make_report(args))
    except ImportError:
        raise SystemExit("Pillow is required to process PNGs. Omit images for a text-only report.")
    except FileExistsError:
        raise SystemExit("Output already exists. Choose a new report filename.")
    except (OSError, RuntimeError, ValueError, SyntaxError) as error:
        raise SystemExit(f"Cannot generate summary: {error}")
    print(path)


if __name__ == "__main__":
    main()
