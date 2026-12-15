# A28 UI/UX Assistant

## Overview

A reusable Codex skill for planning, implementing, and reviewing web and app interfaces. It gives an agent a structured UI/UX workflow that covers visual hierarchy, layout, responsive behavior, interaction states, accessibility basics, and design-system consistency. Maintained by adhit28.

## Why Use It

Use this skill when a UI needs more than a functional implementation. It helps turn an ambiguous request such as “make this feel more polished” into specific, testable design decisions: a layout archetype, hierarchy, token-based spacing and typography, responsive behavior, and complete component states. Its consistency gate is intended to catch common visual defects such as mismatched control heights, arbitrary spacing, alignment drift, clipping, and generic card-heavy layouts before delivery.

The skill does not provide a component library, visual assets, or automatic design approval. It works with the project’s existing tokens, components, tools, and constraints; visual verification depends on the available runtime and browser tooling.

## What It Helps With

- Designing or refining screens, dashboards, forms, landing pages, and design-system components
- Translating abstract direction into concrete UI decisions
- Reviewing layout, typography, color, spacing, hierarchy, and responsive behavior
- Checking interaction, empty, loading, error, disabled, and long-content states
- Producing evidence-based browser or screenshot reviews when those tools are available

## Use in Codex

```text
Use $a28-ui-ux-assistant to redesign this dashboard for faster daily triage.
Keep our existing component library, make the primary action obvious, and verify desktop and mobile layouts.
```

For a critique without code changes:

```text
Use $a28-ui-ux-assistant to audit this page for hierarchy, responsive-layout,
and interaction-state issues. Report evidence and recommended fixes only.
```

## Optional HTML reports

Choose a single format based on the question. Reuse existing reports or evidence where they already cover the request. Reports stay local unless separately authorized.

### Improvement Summary

For “What changed for users this week?”, the [summary guide](references/improvement-summary.md) covers author and date filtering, benefit groups, selected captioned screenshots, release history, checks and printing. It uses a private JSON brief with reviewed wording. A text-only summary works with Python 3.9+ and time zone data. Local Git supplies attribution when available. PNG images require Pillow.

```text
Use $a28-ui-ux-assistant to create a weekly Improvement Summary HTML for my work last week.
Include verified release and test results and a few examples for stakeholders.
```

### Before & After

For meaningful visual changes, you can request or accept one offline HTML report for all approved screens. **Overview** opens with a summary, section links, captioned screenshot pairs and verification notes. Narrow screens stack the images. **Compare** synchronizes the slider across matching pairs and keeps captions visible. Hover, focus or tap **Details** for the supporting evidence. **Focus** keeps the selected screen’s notes alongside zoom, synchronized scrolling, keyboard navigation and full-resolution PNG downloads.

Supply plain text with `--captions LABEL BEFORE_TEXT AFTER_TEXT`. The same captions follow the pair through all three modes. Existing commands can still use change and check notes alone.

The [comparison guide](references/visual-comparison.md) covers consent, evidence and the local Python generator. This generator requires Pillow. Run the generator from the target project or pass `--project-root`. It prints a unique path under the sibling `<project>-reports/ui-comparison/YYYY-MM-DD/`. Reuse an existing external report folder and naming scheme with `--reports-dir` and `--out`. Temporary audit captures default to private system storage. Committing or publishing a report requires separate permission.

Run `python3 -B -m unittest discover -s tests` from the skill directory with Pillow installed. The offline viewer tests also use Python Playwright and Chromium headless shell. They skip when Playwright is absent. The generated HTML needs only a modern browser.

## Token Usage

Using this skill can increase input-token usage when an agent loads its instructions or reads optional references. The amount depends on the task and what the agent reads. For focused tasks, the agent can limit reference reads to the relevant sections.

## Requirements and Scope

This is an instruction package for a coding agent, not a design tool, component library, or hosted service. It does not replace user research, brand strategy, accessibility conformance testing, or product decisions that require stakeholder input.

## AI Model Support

This package declares no model-specific requirement. In Codex, use the model configured for the session, provided it can load skills. Outside Codex, a coding agent may use the Markdown instructions when it can read `SKILL.md` and access the relevant project files and optional browser tools. Model quality and available tools affect the result; the skill does not add model capabilities, credentials, or integrations.
