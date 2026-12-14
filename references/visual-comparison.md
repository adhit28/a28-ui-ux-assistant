# Visual comparison

## Decide before editing

Keep normal visual and interaction checks automatic within the user's permissions. A separate HTML report is opt-in.

- For meaningful visual changes with a useful baseline, offer once per task, across all skills and pages. Skip prompts for trivial edits, nonvisual work, routine audits and tasks without a credible comparison. Follow an explicit report request even for a small edit.
- Honor the latest choice. An explicit request for an interactive or HTML comparison already authorizes that report. A general request to improve, test or compare a UI does not authorize an HTML file.
- Ask early using an asynchronous question when available. “Would you like an interactive before-and-after HTML report?” Offer “No, just verify”, “Desktop and mobile” and “Desktop only”. Default to verification only. Adapt the options to the task. Include tablet or other views when requested or within the agreed scope.
- Continue independent work while waiting. A decline, silence or an unsubmitted default means skip the report. Do not ask again or delay delivery. Respect a later explicit change of choice.

## Collect comparable evidence

1. Use an authorized preview or local file. Start a server only on explicit request. Before edits, capture the actual current UI, including existing local work. Preserve user edits. Use a separate temporary location for each phase so the second capture cannot overwrite the first.
2. Use safe test data. Mask private information before capturing or obtain specific permission first. Avoid capturing credentials, secrets, private tabs or unrelated content. Review both images and notes before inclusion. Approval to capture sensitive material and approval to include it in a report are separate.
3. Match browser, viewport, pixel ratio, route, content, state, scroll position and crop. Wait for the same readiness condition. Use [browser review guidance](tool-assisted-review.md) or the existing [audit helper](../scripts/ui_audit.py) as appropriate. Keep temporary evidence outside the repository.
4. Use only genuine matched pairs within the approved scope. For design fidelity, identify a supplied design as the reference in the view label and summary. Disclose missing views or unmatched states. If no valid pair exists, report the limitation and finish with the available verification. Never invent a baseline.

## Generate after opt-in

The [generator](../scripts/generate_comparison.py) needs Python 3 and Pillow. Run it from the skill folder with a new output filename outside the repository. Use the task’s approved output location. Replace these illustrative values with observed evidence.

```sh
python3 scripts/generate_comparison.py --approved \
  --title "Order filters" \
  --pair "Desktop · 1280 × 800" /tmp/before/desktop.png /tmp/after/desktop.png \
  --pair "Phone · 390 × 844" /tmp/before/phone.png /tmp/after/phone.png \
  --change "Moved status below search on phones to keep Reset visible." \
  --check "Search, reset and keyboard navigation passed at both widths." \
  --limit "Tablet layout was outside the requested scope." \
  --out /tmp/order-filters.html
```

Pass `--approved` only after the user opts in. It records the caller’s confirmation. Include just the requested pairs. Each label must be unique and both PNGs in a pair must have equal pixel dimensions. Repeat `--change`, `--check` or `--limit` for additional observations. The generator embeds image pixels and supplied text, so exclude sensitive details and raw logs. It cannot detect sensitive pixels or confirm consent itself.

Open the report offline, check the approved views and controls, and deliver the local file link. If generation is unavailable, describe the gap and give the verification results. Get separate explicit permission before committing, uploading, publishing or sharing the report externally. General code commit or deployment instructions do not include comparison reports.
