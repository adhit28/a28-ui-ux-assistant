# A28 UI UX Assistant

A portable AI-agent skill for premium UI/UX design assistance, layout critique, visual polish, responsive design, interaction QA, and product-quality frontend reviews, with Codex/OpenAI metadata included. Maintained by adhit28.

## What It Helps With

- Designing polished web and app interfaces
- Reviewing broken or awkward layouts
- Improving spacing, hierarchy, color balance, typography, and flow
- Auditing responsive behavior across mobile and desktop
- Reviewing screenshots with concrete design feedback
- Guiding React, MUI, Tailwind, shadcn/ui, and plain HTML/CSS implementation
- Using Playwright, screenshots, DOM inspection, console logs, or MCP browser tools when available

## Usage

Invoke the skill from Codex:

```text
$a28-ui-ux-assistant review this dashboard and make it feel premium
```

For other LLM runtimes, use the same core `SKILL.md` workflow and check `adapters/` for runtime-specific notes.

Example requests:

```text
$a28-ui-ux-assistant audit this layout for broken spacing and mobile issues
$a28-ui-ux-assistant redesign this form flow so it feels polished and easier to complete
$a28-ui-ux-assistant use screenshots or Playwright if available and review the UI strictly
```

## Optional UI Audit Script

The skill includes a Playwright-based helper for rendered UI checks:

```bash
python3 scripts/ui_audit.py http://localhost:5173/dashboard
```

It can capture viewport screenshots and report console errors, horizontal overflow, and small tap targets. Playwright must be installed in the active Python environment.

Typical setup:

```bash
pip install playwright
python -m playwright install chromium
```

## Repository Topics

Suggested GitHub topics:

```text
ai-skill codex-skill claude-skill ui-ux frontend design-review playwright screenshots accessibility
```
