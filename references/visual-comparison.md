# Visual comparison

For a benefit-led update over a date range, use [Improvement Summary](improvement-summary.md). Its selected screenshots use the evidence rules below. Do not generate a second viewer unless requested.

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

Run the [generator](../scripts/generate_comparison.py) from this skill’s folder with Python 3 and Pillow. Set `PROJECT_ROOT` to the target project and `WORK` to the private capture folder. The generator supplies the complete viewer. Provide PNGs and plain text only.

1. After approval, copy the example. Replace every sample value with observed evidence. The first `--change` is the report summary. Use `--check` for the overall result and `--limit` for gaps.
2. Repeat the block starting with `--pair` for each approved screen. Use one unique label per pair. Repeat that label exactly on its other lines.
3. Write one short sentence per caption. Before describes the visible problem. After describes the visible result. Use `--view-check` for what you tried and what happened, including failures. Omit unsupported claims. Never infer a successful check from an image.

```sh
python3 scripts/generate_comparison.py --approved --project-root "$PROJECT_ROOT" \
  --title "Order filters" \
  --change "Order filters now fit on small screens." \
  --check "Tested search and reset in the local preview." \
  --limit "Tablet layout was outside the requested scope." \
  --pair "Order search" "$WORK/before/phone.png" "$WORK/after/phone.png" \
  --view "Order search" "Orders" Mobile \
  --captions "Order search" "Reset extended past the right edge." "Reset now fits beside Status." \
  --view-change "Order search" "Search has its own row on phones." \
  --view-check "Order search" "At 390 px, Reset cleared both filters without horizontal scrolling."
```

Keep all approved screens in one report. Use `--view LABEL PAGE DEVICE` for each known page and device, especially for high-resolution or cropped captures. Match labels to `--pair` and choose Mobile, Tablet or Desktop. Without this option pairs appear under Screens, with device inferred from PNG width (below 600 px, 600–1023 px or 1024 px and up). This estimate can differ from the actual viewport.

Use `--captions LABEL BEFORE_TEXT AFTER_TEXT` once per pair when both observations are available. Without captions the viewer keeps the supplied change and check text. Use repeatable `--view-change LABEL TEXT` and `--view-check LABEL TEXT` for screen-specific evidence. Keep report-wide changes, verification and limitations in `--change`, `--check` and `--limit`. Include only observed results. Existing commands work without the new options.

Check project instructions and established destinations first. Reuse one existing external report folder and its layout across tasks and skills. Pass `--reports-dir` with that existing folder and `--out` with a new HTML path inside it to follow custom conventions. With only `--reports-dir`, the generator puts one uniquely named file directly in the chosen folder. Leave historical files in place. If several locations are plausible, confirm the intended one before writing.

The generator prints the new path. By default it shares one sibling `<project>-reports/` across skills and runs, beside the outermost Git checkout or non-Git project. Comparisons go in `ui-comparison/YYYY-MM-DD/` with a time and unique suffix. Omit `--out` for automatic placement. To keep a custom filename, pass a new `.html` path in that dated layout. Use the default for projects whose previous reports were inside the checkout. If the sibling is unavailable, report the constraint and agree on one external location before proceeding. Never put reports in Git or a served project directory.

Pass `--approved` only after the user opts in. It records the caller’s confirmation. Include just the requested pairs. Each label must be unique and both PNGs in a pair must have equal pixel dimensions. Repeat `--change`, `--check` or `--limit` for additional observations. The generator embeds image pixels and supplied text, so exclude sensitive details and raw logs. It cannot detect sensitive pixels or confirm consent itself.

## Verify the offline viewer

Hover over the mode icons or focus them with the keyboard for descriptions. On phones open the left mode menu. On narrower screens the right filter button reveals search, device and density controls. Escape closes the active menu or tooltip.

- **Overview** opens with all pairs visible in collapsible page groups. Check section links, captions, verification blocks, Before/Both/After switches, compact grid, search, device filter and report notes.
- **Compare** uses one slider for every matching pair. Drag a preview handle or use the shared slider. Verify the same percentage across portrait and landscape captures, including the endpoints. Both captions stay visible. Hover, focus or tap the information icon beside the title to inspect the explanation and verification. Escape closes the popover.
- **Focus** opens a full-window viewer from a screen or the toolbar. Confirm captions and checks follow the selected screen. Use the Slider, Side by side and Fit width icons. Hover or focus them for labels. Check the independent slider, synchronized scrolling, zoom, pan and original-size PNG downloads on desktop and mobile. Use the picker or previous and next buttons. Left and right arrows navigate when outside a picker, slider or scrollable pane. Escape returns to the gallery.

Open the file offline, verify the approved views and controls, and deliver the local file link. If generation is unavailable, describe the gap and give the verification results. Get separate explicit permission before committing, uploading, publishing or sharing the report externally. General code commit or deployment instructions do not include comparison reports.
