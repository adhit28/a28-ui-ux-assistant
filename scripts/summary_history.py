"""Collect local Git author dates and hashes without exporting commit messages."""

import os
import subprocess
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def collect_history(project, authors, start, end, timezone, ref="HEAD"):
    """Return matching non-merge commits, oldest first, and a safe scope limitation."""
    if start > end:
        raise ValueError("The start date must be on or before the end date.")
    try:
        zone = ZoneInfo(timezone)
    except (ValueError, ZoneInfoNotFoundError, TypeError):
        raise ValueError("Use an available IANA time zone.") from None
    if not isinstance(ref, str) or not ref or ref.startswith("-") or "\0" in ref:
        raise ValueError("Use a single Git ref or commit hash.")
    if not isinstance(authors, list) or any(not isinstance(a, str) or not a.strip() for a in authors):
        raise ValueError("Use a list of exact Git author names or email addresses.")
    aliases = {a.strip().casefold() for a in authors}
    if not aliases:
        return [], "No Git author was selected."

    # Ignore inherited repository overrides and prevent lazy fetching in partial clones.
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="")

    def git(*args):
        return subprocess.check_output(
            ["git", "--no-pager", *args], cwd=project, env=env, stderr=subprocess.DEVNULL,
        ).decode("utf-8", errors="replace")

    try:
        try:
            git("check-ref-format", "--allow-onelevel", ref)
        except subprocess.CalledProcessError:
            raise ValueError("Use a single Git ref or commit hash.") from None
        shallow, tip = git("rev-parse", "--is-shallow-repository", "--verify",
                           "--end-of-options", ref + "^{commit}").splitlines()
        # Git's --since/--until filter committer dates and can omit authored work.
        raw = git("log", "--no-merges", "--no-patch", "--no-color", "--no-notes",
                  "--no-decorate", "--no-show-signature", "--format=%H%x00%at%x00%an%x00%ae",
                  tip, "--")
    except (OSError, subprocess.CalledProcessError):
        return [], "Local Git history is unavailable for the selected revision."

    matches = []
    unreadable = False
    for line in raw.split("\n"):
        if not line:
            continue
        try:
            sha, stamp, name, email = line.split("\0")
            if name.casefold() not in aliases and email.casefold() not in aliases:
                continue
            timestamp = int(stamp)
            day = datetime.fromtimestamp(timestamp, zone).date()
        except (ValueError, OSError, OverflowError):
            unreadable = True
            continue
        if start <= day <= end:
            matches.append((timestamp, {"hash": sha, "date": day.isoformat()}))

    limitations = []
    if unreadable:
        limitations.append("Some commits were omitted because their author metadata could not be read.")
    if not matches:
        limitations.append("No matching non-merge commits were found in the available history.")
    if shallow == "true":
        limitations.append("This checkout is shallow. Earlier commits may be missing.")
    return [item for _, item in sorted(matches, key=lambda pair: pair[0])], " ".join(limitations)
