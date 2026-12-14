# Tool-Assisted Review

Use this reference when Playwright, browser automation, screenshots, MCP tools, OS screen capture, DOM inspection, or console access is available or explicitly requested.

## Tool Selection

Choose the least invasive tool that can prove the UI works:

- **Playwright/browser automation:** use for navigation, responsive viewport checks, clicking flows, forms, modals, menus, hover/focus behavior, screenshots, console errors, and DOM assertions.
- **Screenshot tools:** use for visual layout review, broken spacing, overlap, clipping, color balance, and before/after comparison.
- **DOM inspection:** use for structure, accessible names, focusability, dimensions, overflow, and state classes.
- **Console/network inspection:** use for runtime errors, missing assets, failed API calls, hydration issues, and blocked interactions.
- **Accessibility snapshots or audits:** use for labels, roles, keyboard flow, contrast clues, and dialog semantics.
- **MCP-provided app/browser tools:** use when the environment exposes them; follow the same review sequence and report what was verified.

If a tool is unavailable, state the limitation and fall back to code inspection plus targeted reasoning.

## Browser Review Sequence

For existing UI, prefer screenshot-first review before giving final design judgment when browser or screenshot tools are available. A rendered screenshot catches spacing, hierarchy, overflow, color, and real content issues that code inspection often misses.

1. Open the relevant route or local file.
2. Wait for real app readiness, not just initial navigation.
3. Capture or inspect desktop first to understand the intended layout.
4. Check at least one mobile viewport and one desktop viewport.
5. Exercise the primary user flow: open menus, fill forms, submit/cancel, change tabs, trigger dialogs, and test key buttons.
6. Check console errors and failed network requests when the tool supports it.
7. Capture screenshots when visual quality or broken layout is the question.
8. Summarize exact viewports, flows, and states tested.

Use the [UI audit helper](../scripts/ui_audit.py) against an available URL when its Python Playwright package and Chromium headless shell are already installed. For client-rendered pages use `--ready-selector` with an element that becomes visible after the intended view is ready. `--timeout` bounds navigation, readiness, and screenshot waits. The report separates console warnings/errors, uncaught page errors, and incomplete viewport checks. Exit status 1 indicates an incomplete viewport or a browser cleanup error. The report retains completed captures. Review screenshots and reported observations before assigning severity. [Playwright navigation API](https://playwright.dev/python/docs/api/class-page#page-goto)

Recommended viewport set:

- 360x740 mobile
- 390x844 modern phone
- 768x1024 tablet
- 1280x800 laptop
- 1440x900 desktop

Use fewer viewports for small changes, but always include at least one narrow and one wide viewport for visible layout work.

## Screenshot Review Checklist

Inspect screenshots for:

- Text overlap, clipping, or unreadable wrapping
- Buttons/chips with cramped or overflowing labels
- Excess whitespace caused by weak layout grouping
- Unaligned edges across headers, content, and actions
- Modals, menus, and popovers that exceed the viewport
- Hidden primary actions on mobile
- Low contrast text, icons, dividers, and disabled states
- Content covered by sticky headers, bottom bars, or cookie banners
- Images cropped in a way that hides the subject
- One-note color palette or accidental visual heaviness

When comparing before/after, look for measurable improvement in hierarchy, spacing, and task clarity rather than only surface decoration.

## Playwright Checks

When writing or running Playwright-style checks, prefer assertions that prove user-facing quality:

- Page has no severe console errors after load.
- Primary call-to-action is visible and enabled.
- Modal opens, traps focus where appropriate, and closes predictably.
- Menus stay inside the viewport.
- Forms preserve values after validation errors.
- Loading states disappear and content becomes usable.
- No unintended horizontal scroll at common mobile widths.
- Important text is visible without overlap or clipping.

Avoid brittle screenshot-only testing unless the task is explicitly visual regression. For design QA, screenshots are evidence; interaction checks prove the flow.

## MCP Usage Guidance

When an MCP exposes browser, screenshot, or design-inspection capabilities:

- Prefer the MCP over ad hoc scripts when it gives direct browser state, screenshots, accessibility tree, or console logs.
- Keep actions task-focused: navigate, capture, inspect, interact, compare.
- Do not assume an MCP can modify files unless its tool contract says so.
- Record the concrete evidence gathered: viewport, page URL/path, interaction, screenshot name/path if available, and observed issue.
- If MCP results conflict with code inspection, trust the live rendered result and investigate why.

By default the audit helper prints the path to `report.json` in a new private temporary directory alongside the screenshots. For matched captures pass separate fresh `--out` directories such as `"$WORK/before"` and `"$WORK/after"` outside the project. Existing output files are protected. Treat URLs, logs and local paths in the JSON as private. This evidence does not generate an HTML report.

## Reporting Format

For tool-assisted reviews, include:

- **Checked:** routes/pages, viewports, tools used.
- **Findings:** issue, impact, fix.
- **Evidence:** screenshot reference, console message summary, DOM observation, or interaction result.
- **Limits:** anything not tested because auth, data, server, or tool access was unavailable.

Keep the final answer concise, but do not hide verification gaps.
