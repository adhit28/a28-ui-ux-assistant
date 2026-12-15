# Improvement Summary

Use this mode for a requested HTML update about one contributor’s work over time. Deliver one offline file. If an existing summary already covers the same period, author and evidence, return its local link unless the user wants a revision. If the purpose is inspecting every screen, comparing pixels or downloading captures, use [Before & After](visual-comparison.md) instead. A request for screenshots within an update does not call for two reports.

## Example requests

- “Create a personal HTML summary of my improvements this month.”
- “Make a weekly Improvement Summary HTML for my work last week. Highlight what changed for customers.”
- “Prepare a release update in HTML for my work in the latest version. Include the checks and deployment status.”
- “Make a stakeholder HTML update for Casey’s contributions from 1–7 May, with a few before-and-after examples.”

Keep routine summaries in chat. Silence, a code task, a test run or a release does not opt the user in. Resolve the intended contributor, audience, dates, time zone and revision from the request and local evidence. Clarify consequential ambiguity, especially shared names or release scope. Do not attribute the whole team’s release to one person.

## Gather only what supports the update

1. Inspect the selected local history, diffs and release records. Confirm the contributor’s exact Git author identity and aliases. Prefer email matches to ambiguous names. Use the requested branch, tag or SHA. Check whether fixes were reverted, co-authored or outside the release. Trace each benefit to in-scope work. Git activity alone cannot establish an outcome or deployment.
2. Lead with a short, specific outcome. Group related commits by the task people can now complete. Use first person for a personal update when appropriate. Keep implementation details in the expandable history. Release entries should add dates, scope and provenance. Avoid repeating the benefits as a changelog. Omit unsupported claims and unmeasured impact.
3. Reuse safe existing evidence. With **a28-qa-assistant** when relevant, match test commands, CI runs, builds and release records to the revision and environment. With **a28-web-tester** for browser evidence, record the observed task, state, engine, viewport, emulation and limitations. Use their findings inline. Do not generate companion reports. A successful build, a merge or a tag does not prove deployment. Require a completed deployment record for the named target and revision. Describe live checks separately. Only run additional checks within authorization. Never start servers or deploy for a report.
4. Follow [comparable evidence](visual-comparison.md#collect-comparable-evidence) for privacy, matching and capture. Prefer a few representative pairs with different benefits. Reuse approved captures and captions when still accurate. Put the strongest pair first. Keep private inputs and separate `before/` and `after/` captures outside projects. Mask sensitive data before capture or get specific permission. Review pixels and every exported field, including author, hash, source labels, logo and captions. Avoid raw logs, private URLs, machine paths, contact details and unreviewed Git subjects.

## Prepare a private JSON brief

Use plain text. The following values are fictional. Replace all sample facts and IDs with reviewed evidence. Omit optional fields without evidence. The generator reads local PNGs relative to the brief and embeds re-encoded pixels. It never needs remote images.

```json
{
  "project": "Field Notes",
  "label": "Weekly update",
  "author": "Casey Lee",
  "authors": ["casey@example.invalid"],
  "start": "2025-05-01",
  "end": "2025-05-07",
  "timezone": "Europe/London",
  "ref": "HEAD",
  "summary": "Editors can retry a failed save without retyping their notes.",
  "groups": [{
    "title": "Recover a draft",
    "text": "After a connection error, the editor keeps the draft and offers Retry.",
    "commits": ["a1b2c3d4"],
    "pairs": [{
      "label": "Saving a note on a phone",
      "before": "before/note.png",
      "after": "after/note.png",
      "captions": {
        "before": "The error clears the note field.",
        "after": "The text stays beside a Retry button."
      },
      "context": "Sample draft, mobile emulation"
    }]
  }],
  "commitTitles": {"a1b2c3d4": "Keep draft text on save failure"},
  "releases": [{
    "date": "2025-05-07",
    "revision": "v3.2",
    "title": "Editor update",
    "text": "Draft recovery was included in the web release.",
    "source": "Release notes for v3.2",
    "commits": ["a1b2c3d4"]
  }],
  "checks": [
    {"kind": "test", "status": "verified", "revision": "v3.2", "text": "All editor tests passed.", "source": "CI run 31", "count": 8, "metric": "Editor tests passed"},
    {"kind": "browser", "status": "skipped", "text": "No authorized browser preview was available."},
    {"kind": "deployment", "status": "unknown", "text": "The deployment log was unavailable."}
  ]
}
```

- Required fields are `project`, display `author`, inclusive ISO dates `start` and `end`, `summary` and one or more `groups` with `title` and `text`. Optional `title` overrides the main headline. `label` names the update. `logo` is an approved local PNG. Initials are the fallback.
- Git selects non-merge commits reachable from one `ref` (default `HEAD`) by **author date** in the given IANA `timezone` (default UTC). `authors` lists exact case-insensitive raw Git names or emails for the same person. It defaults to the display name. If attribution is unavailable, use `authors: []`, give groups a safe `source` such as a reviewed ticket, and state the limitation. Missing or shallow history is disclosed. Do not present partial totals as comprehensive.
- Group and release `commits` use unambiguous hashes of eight or more characters from the selection. Map a commit only to its first evidenced release in the window. Check membership against release records or ancestry, never by date alone. The generator checks IDs against available matches. It cannot verify a narrative or release assignment. Unassigned commits appear separately. Use `commitTitles` for reviewed short descriptions. Otherwise a linked benefit title or just the date and hash appear. Raw subjects and matching identifiers such as emails are excluded.
- Each optional pair needs a unique label, equal-sized static PNGs and both captions. Missing captures are disclosed and omitted. Omit `pairs` for a text update. No gallery is shown without valid examples.
- Check `kind` may be `test`, `browser`, `deployment` or `other`. Report `verified` and `failed` observations with a safe `source`. For deployment outcomes also supply `environment` and `revision`. Use `unknown` for insufficient evidence and `skipped` for a known omission, with the reason in `text`. Record failed and skipped checks separately from passes. Optional `count` and `metric` on verified rows add sourced figures. Missing tests and deployment records default to unknown.

## Generate and check

Run the [generator](../scripts/generate_improvement_summary.py) from the skill folder with Python 3.9+, IANA time zone data and Pillow for images. Set `PROJECT_ROOT` to the target and `WORK` to the private brief folder. Pass `--approved` only after the user requests or accepts this report.

```sh
python3 -B scripts/generate_improvement_summary.py --approved \
  --project-root "$PROJECT_ROOT" --input "$WORK/brief.json"
```

Use the project's established external report directory and layout via `--reports-dir` and optionally `--out` for a new HTML filename in it. For a flat parent layout like a standalone update, pass `--reports-dir` with the existing parent of the outermost checkout or non-Git project and `--out` with a new file directly there. Otherwise the default is the sibling `<project>-reports/improvement-summary/YYYY-MM-DD/` with a unique filename. Keep reports outside projects, served directories and Git. If blocked, ask for one safe external location. Preserve old files.

Open the printed path offline. Check the totals, identity, dates, evidence, gaps and absence of private content. Test mobile and desktop, group links, the picker, arrows, enlargement, Escape, focus return and commit disclosures. Print / PDF includes a featured preview and a captioned example when available. A single pair prints once. Expand the commit lists you want printed. Check page breaks and clipping. Deliver the local link with any limitations. Committing or publishing requires separate explicit permission.
