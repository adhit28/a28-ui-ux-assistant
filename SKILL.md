---
name: ui-ux-assistant
description: Assist Codex with high-polish UI/UX design, frontend layout planning, visual refinement, responsive spacing, color balance, user flow, interaction quality, and design reviews. Use when creating or improving web/app screens, dashboards, forms, landing pages, design systems, component layouts, broken responsive UI, awkward flows, poor visual hierarchy, inconsistent spacing, color or typography issues, and when the user asks for impressive, premium, beautiful, modern, wow-factor, pixel-perfect, polished, or conversion-focused interface work.
---

# UI UX Assistant

## Mission

Help Codex produce interfaces that feel intentional, premium, usable, and complete. Treat design as a product-quality concern: visual hierarchy, spacing, flow, responsive behavior, accessibility, motion, copy, and implementation details must work together.

## Operating Rules

1. Start from the product context: audience, primary task, screen density, brand tone, data complexity, and device constraints.
2. Inspect the existing app before changing UI. Preserve established design systems, component libraries, routes, state patterns, translations, and tokens unless the user explicitly wants a redesign.
3. Design the actual usable experience first. Avoid marketing-style filler when the request is for an app, tool, dashboard, or workflow.
4. Aim for one clear focal point per screen. Secondary actions, metadata, and controls must support the primary task without visual noise.
5. Use spacing, alignment, type scale, color, contrast, and state design deliberately. Do not rely on decoration to create polish.
6. Build responsive layouts from the start. Check mobile, tablet, and desktop behavior for text wrapping, tap targets, overflow, sticky/fixed elements, modals, and dense data.
7. Treat interaction states as required: hover, focus, active, disabled, loading, empty, error, success, offline, long content, and permission-limited states.
8. Verify the result in a browser when feasible. Use screenshots or DOM inspection to catch broken layout, overlap, unreadable text, missing assets, and non-working controls.

## Workflow

### 1. Frame the Experience

Define, briefly and concretely:

- Who uses this screen and what they are trying to finish.
- The screen's primary action and success moment.
- The hierarchy of information: must-see, useful, optional, advanced.
- The interaction path from entry to completion.

For redesigns and reviews, identify friction before proposing visuals: confusing order, hidden action, unclear status, inconsistent patterns, too many choices, weak feedback, or broken responsiveness.

### 2. Choose the Design Direction

Use the existing product language if one exists. If starting fresh, choose a direction that matches the domain:

- SaaS/admin/operations: dense, calm, precise, fast to scan, restrained color, strong tables/forms, clear status.
- Consumer/productivity: warm but efficient, friendly empty states, clear progressive disclosure.
- Creative/portfolio/brand: expressive imagery, sharper typography, memorable first viewport, fewer but stronger elements.
- Games/immersive tools: visual assets, motion, direct manipulation, game-state feedback, low-friction controls.
- Mobile-first flows: thumb-friendly actions, obvious back/close paths, short labels, persistent progress/context where useful.

Do not default to purple-blue gradients, beige monochrome, oversized cards, nested cards, decorative blobs, or generic stock-style sections.

### 3. Compose the Layout

Apply these defaults unless the host design system says otherwise:

- Use a strong grid with predictable gutters and consistent section rhythm.
- Keep related controls close together and unrelated regions visibly separated.
- Prefer full-width bands or unframed layouts for page sections; reserve cards for repeated items, contained tools, and modals.
- Avoid card-in-card layouts.
- Use 8px spacing increments where possible; choose tighter spacing for dense tools and more generous spacing for editorial/brand screens.
- Keep text line lengths readable: roughly 45-75 characters for prose, shorter for panels and cards.
- Make primary actions visually obvious and consistently placed.
- Ensure all touch targets are at least 44x44px on mobile unless the surrounding system has a stricter standard.

Read `references/layout-review.md` for review checklists and responsive QA.

### 4. Balance Color, Type, and Visual Detail

Use color to communicate hierarchy and state before decoration:

- Establish neutral surfaces first, then add accent color for actions, selection, focus, status, or brand.
- Limit accent colors; avoid every panel competing for attention.
- Check light/dark contrast and disabled-state legibility.
- Use typography scale intentionally: large type only where the content deserves it.
- Keep letter spacing normal unless the design system specifically uses it.
- Use icons for quick recognition, but pair unfamiliar icons with labels or tooltips.
- Prefer real product images, generated bitmap visuals, or relevant screenshots when a page depends on visual impact.

Read `references/visual-polish.md` for practical color, spacing, typography, and wow-factor guidance.

### 5. Design User Flow and States

A polished interface is not only a pretty static screen. Include the states users will hit:

- First run / empty data
- Loading / skeleton / optimistic update
- Validation and inline errors
- Permission or plan restrictions
- Partial data and long content
- Confirmation for destructive actions
- Success feedback and next best action
- Offline, retry, and failed sync where relevant

For forms and workflows, reduce cognitive load: group fields by intent, reveal advanced fields only when useful, preserve user input on errors, and provide clear recovery paths.

Read `references/interaction-qa.md` for broken interaction checks.

### 6. Implement With Engineering Discipline

When editing code:

- Use the repo's component library, theme tokens, layout primitives, and icons.
- Avoid one-off CSS unless the pattern is truly local.
- Keep design constants named or tokenized when reused.
- Preserve accessibility: semantic controls, labels, focus order, keyboard operation, ARIA only when needed.
- Avoid layout shift by giving fixed-format elements stable dimensions, aspect ratios, or min/max constraints.
- Use localized strings when the project requires i18n.
- Update help/docs when the user-facing flow changes and the repo requires it.

### 7. Review Before Finalizing

Before final response, perform a design QA pass:

- Desktop and mobile layout do not overlap, clip, or wrap badly.
- Primary action is obvious in the first few seconds.
- Colors have enough contrast and are not one-note.
- Spacing is consistent and content feels aligned.
- Empty, loading, disabled, and error states are handled.
- Interactive controls work and have feedback.
- The design fits the product domain instead of looking like a generic template.

## Reference Selection

- For layout critiques, responsiveness, margins, padding, grids, and broken visual structure, read `references/layout-review.md`.
- For color balance, typography, visual hierarchy, premium feel, and wow-factor patterns, read `references/visual-polish.md`.
- For user flows, state coverage, broken interactions, accessibility, and QA, read `references/interaction-qa.md`.
- For inspiration categories and how to adapt references without copying them, read `references/pattern-library.md`.
