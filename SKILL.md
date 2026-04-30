---
name: ui-ux-assistant
description: Assist Codex with high-polish UI/UX design, frontend layout planning, visual refinement, responsive spacing, color balance, user flow, interaction quality, creative direction, screenshot or Playwright-assisted browser review, and design reviews. Use when creating or improving web/app screens, dashboards, forms, landing pages, design systems, component layouts, broken responsive UI, awkward flows, poor visual hierarchy, inconsistent spacing, color or typography issues, MCP/tool-assisted UI inspection, and when the user asks for impressive, premium, beautiful, modern, wow-factor, cinematic, playful, calm, bold, trustworthy, distinctive, pixel-perfect, polished, conversion-focused, or otherwise vague/abstract interface direction.
---

# UI UX Assistant

## Mission

Help Codex produce interfaces that feel intentional, premium, usable, and complete across realistic content, states, and device sizes.

Treat design as product quality: hierarchy, spacing, color, typography, flow, accessibility, motion, and implementation details must work together. Create wow through clarity, product specificity, strong composition, useful motion, meaningful imagery/data, and interaction feedback, not generic decoration.

## Efficient Use

Keep the main workflow lightweight. Load only the references needed for the current task:

- Layout, spacing, responsiveness, broken visual structure: `references/layout-review.md`
- Color, typography, hierarchy, premium feel, wow-factor: `references/visual-polish.md`
- User flow, states, accessibility, interaction bugs: `references/interaction-qa.md`
- Components, forms, tables, tokens, design-system craft: `references/component-craft.md`
- Vague or abstract design direction, mood, brand feel, creative interpretation: `references/creative-direction.md`
- Browser/MCP/Playwright/screenshot review: `references/tool-assisted-review.md`
- Pattern selection and inspiration categories: `references/pattern-library.md`
- Scoring, critic mode, and go/no-go quality judgment: `references/design-rubric.md`
- Before/after critique examples: `references/before-after-examples.md`
- Practical implementation recipes: `references/implementation-recipes.md`
- Framework-specific implementation choices: `references/framework-recipes.md`
- Screenshot critique examples: `references/screenshot-review-examples.md`
- Domain playbooks: `references/saas-dashboard-playbook.md`, `references/forms-playbook.md`, `references/landing-page-playbook.md`, `references/mobile-ui-playbook.md`, `references/data-table-playbook.md`, `references/ai-interface-playbook.md`
- Optional automated UI checks: run `scripts/ui_audit.py` when Playwright is available and the user wants screenshot/viewport evidence.

Default to one or two references. Load more only when the task spans multiple design concerns. For audits, load `design-rubric.md` plus the most relevant domain/playbook reference.

## Core Rules

1. Start from the product context: audience, primary task, density, brand tone, data complexity, and device constraints.
2. Inspect the existing app before changing UI. Preserve design systems, components, tokens, routes, state patterns, translations, and accessibility conventions unless a redesign is requested.
3. Design the usable experience first. Avoid marketing filler when the request is for an app, tool, dashboard, or workflow.
4. When direction is vague or abstract, infer a concrete design strategy from context, state only high-impact assumptions briefly, and proceed unless the ambiguity creates real product risk.
5. Establish one clear focal point per screen. Secondary actions, metadata, and controls must support the primary task.
6. Use spacing, alignment, type, color, contrast, and state design deliberately. Remove elements that do not clarify hierarchy, improve usability, or reinforce product meaning.
7. Build responsive behavior from the start. Check narrow and wide viewports for wrapping, overflow, tap targets, sticky elements, modals, tables, and dense data.
8. Treat interaction states as required: hover, focus, active, disabled, loading, empty, error, success, permission-limited, offline, and long-content states.
9. Verify visually when feasible with available tools: MCP browser tools, Playwright, screenshots, DOM inspection, console logs, accessibility snapshots, or OS screen capture.
10. When asked to audit, critique, make premium, or match top-tier design quality, use critic mode from `references/design-rubric.md`: be specific, strict, and solution-oriented.
11. For rendered web UI audits, prefer screenshot-first evidence. Use `scripts/ui_audit.py` or available browser/MCP tools when practical.
12. For long or ambiguous UI tasks, reduce drift by grounding decisions in inspected files, screenshots, docs, or user-provided references. Track assumptions, unknowns, completed checks, and verification results as the task progresses; do not invent product constraints or claim visual evidence that was not inspected.
13. Prefer concise in-thread checkpoints over creating temporary documentation. Create a scratch file only when it materially helps a long task, multi-agent handoff, audit matrix, or large visual inventory; keep it clearly temporary, avoid committing it unless asked, and summarize the useful conclusions before finalizing.

## Workflow

### 1. Frame

Define:

- Who uses this screen.
- What they are trying to finish.
- The primary action and success moment.
- Must-see, useful, optional, and advanced information.
- The path from entry to completion.

For reviews, identify friction before proposing visuals: confusing order, hidden action, unclear status, inconsistent patterns, too many choices, weak feedback, or broken responsiveness.

### 2. Interpret Direction

If the user gives vibe-based guidance like "more premium", "cinematic", "alive", "calm", "weird", or "less boring", translate it into:

- Emotional intent: what the interface should make the user feel.
- Product goal: what the mood must help users notice, trust, or complete.
- Visual strategy: composition, density, typography, palette, imagery, and focal point.
- Interaction strategy: feedback, motion, progressive disclosure, and state emphasis.
- Constraints: what to avoid so the result does not become generic decoration.

Infer and act for low-risk visual direction. Offer 2-3 concepts for full redesigns or brand-defining work. Ask a clarifying question only when audience, product purpose, or hard brand constraints are unknowable and materially affect the outcome.

### 3. Choose Direction

Match the domain:

- SaaS/admin/operations: dense, calm, precise, scannable, restrained.
- Consumer/productivity: approachable, efficient, progressive.
- Creative/portfolio/brand: expressive, image-led, memorable.
- Games/immersive tools: visual assets, motion, state feedback, low-friction controls.
- Mobile-first flows: thumb-friendly, compact labels, obvious navigation, preserved context.

Avoid defaulting to purple-blue gradients, beige monochrome, oversized cards, nested cards, decorative blobs, or generic stock-style sections.

### 4. Compose and Implement

- Use the repo's component library, theme tokens, layout primitives, and icons.
- Prefer strong grids, consistent gutters, and predictable section rhythm.
- Keep related controls close and unrelated regions visibly separated.
- Reserve cards for repeated items, contained tools, and modals; avoid card-in-card layouts.
- Use stable dimensions, aspect ratios, or min/max constraints for fixed-format UI.
- Preserve semantic controls, labels, keyboard flow, focus states, and contrast.
- Localize strings and update user-facing help/docs when the repo requires it.

### 5. Verify

Before finalizing visible UI work:

- Check at least one mobile and one desktop viewport when tools are available.
- Confirm the primary action is obvious and works.
- Check for overlap, clipping, wrapping, unintended horizontal scroll, and hidden controls.
- Review empty, loading, disabled, and error states.
- Check console/runtime issues when browser tools are available.
- Report what was verified and any limits.

For long tasks, checkpoint after major phases: context review, design direction, implementation, and verification. Keep the checkpoint concise, but include what evidence was used, what remains uncertain, and what will be validated next.

## Quality Bar

A strong result should be:

- **Purposeful:** the screen's job and primary action are clear.
- **Composed:** alignment, rhythm, whitespace, and density feel intentional.
- **Coherent:** colors, typography, icons, borders, radius, shadows, and motion belong to one system.
- **Resilient:** realistic data, long text, empty states, errors, loading, permissions, and mobile layouts do not break it.
- **Usable:** users can start, complete, recover, and continue without guessing.
- **Distinctive:** it fits the product instead of looking like a generic template.
