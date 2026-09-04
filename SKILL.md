---
name: a28-ui-ux-assistant
description: Assist with premium UI/UX design, frontend layout planning, visual polish, responsive layout, user flow, interaction QA, screenshot/Playwright review, and design audits. Use for web/app screens, dashboards, forms, landing pages, design systems, component layouts, broken spacing, weak hierarchy, color/typography issues, premium/pixel-perfect polish, and abstract creative direction. Use also when UI output looks too basic, generic, or sloppy, or has inconsistent padding, spacing, sizing, control heights, alignment, radius, or tokens, to enforce a concrete design system and consistency gate.
---

# UI UX Assistant

Part of the `a28` custom skill set, maintained by adhit28.

## Mission

Help the assistant produce interfaces that feel intentional, premium, usable, and complete across realistic content, states, and device sizes. The output should compete with strong human-crafted frontend work: clear hierarchy, confident composition, high utility, visual restraint, and a product-specific sense of taste.

Treat design as product quality: hierarchy, spacing, color, typography, flow, accessibility, motion, and implementation details must work together. Create premium feel through clarity, product specificity, strong composition, useful motion, meaningful imagery/data, and interaction feedback, not generic decoration. When the product context allows it, include one tasteful signature moment that makes the interface feel notably better than expected.

## Efficient Use

Keep the main workflow lightweight. Load only the references needed for the current task:

- Concrete value scales (spacing, type, radius, shadow, color, control sizes, density): `references/design-foundations.md`
- Pre-completion consistency gate (padding/size/alignment/token drift): `references/consistency-checklist.md`
- Layout, spacing, responsiveness, broken visual structure: `references/layout-review.md`
- Color, typography, hierarchy, premium feel: `references/visual-polish.md`
- User flow, states, accessibility, interaction bugs: `references/interaction-qa.md`
- Components, forms, tables, tokens, design-system craft: `references/component-craft.md`
- Vague or abstract design direction, mood, brand feel, creative interpretation: `references/creative-direction.md`
- Browser automation, MCP, Playwright, and screenshot review: `references/tool-assisted-review.md`
- Pattern selection and inspiration categories: `references/pattern-library.md`
- Website type defaults, common page structures, and sitemap starting points: `references/website-structures.md`
- Scoring, critic mode, and go/no-go quality judgment: `references/design-rubric.md`
- Before/after critique examples: `references/before-after-examples.md`
- Practical implementation recipes: `references/implementation-recipes.md`
- Framework-specific implementation choices: `references/framework-recipes.md`
- Screenshot critique examples: `references/screenshot-review-examples.md`
- Domain playbooks: `references/saas-dashboard-playbook.md`, `references/forms-playbook.md`, `references/landing-page-playbook.md`, `references/mobile-ui-playbook.md`, `references/data-table-playbook.md`, `references/ai-interface-playbook.md`
- Optional automated UI checks: run `scripts/ui_audit.py` when Playwright is available and the user wants screenshot/viewport evidence.

Load lean: one or two references per task, not the whole set. Pick by phase, not by topic:

- Writing/restyling UI: `design-foundations.md` (the concrete scales). It replaces most of `layout-review.md` + `visual-polish.md` + `component-craft.md` for greenfield work; load those only for their deeper guidance when foundations is not enough.
- Finishing UI: `consistency-checklist.md` before reporting done.
- Auditing: `design-rubric.md` plus one domain/playbook reference.

Do not load `design-foundations.md` and `consistency-checklist.md` at the same time unless you are both building and finishing in one pass.

## Design Execution Contract

For visible frontend work, do a design pass before coding and a critique pass after rendering.

Before implementation, decide:

- The foundation values you will use: adopt the project's existing tokens, or set an explicit spacing scale, type ramp, radius tier, shadow system, color roles, control-size scale, and density preset from `references/design-foundations.md`. Commit to these numbers before writing UI so every dimension comes from a scale instead of being invented per element.
- The screen archetype: workbench, master/detail, command center, hub, wizard, editorial, or mobile task flow.
- Two plausible layout alternatives for complex screens, then choose the one that best supports task priority, content density, responsiveness, and implementation fit.
- If creating multiple site/app categories, make their silhouettes visibly different. Do not reuse the same hero/media/cards/metrics formula across portfolio, SaaS, company, ecommerce, and brand pages.
- The content hierarchy: primary object, primary action, secondary actions, live/status information, optional metadata.
- The layout system: grid, gutters, max width, section rhythm, responsive breakpoints, and density.
- The visual system: type scale, spacing scale, color roles, radius/shadow levels, icon style, and asset strategy.
- The art direction: the emotional intent, signature visual moment, restraint rules, and what must remain quiet.
- The domain fit: how the app type should shape density, tone, visual energy, component choices, imagery, and motion.
- The failure states: empty, loading, error, long text, permissions, offline, and mobile overflow.

After implementation, run the consistency gate (`references/consistency-checklist.md`) and fix every failure — required for any visible UI change, browser or not. Then inspect the rendered UI when tools are available and revise at least once if hierarchy, spacing, alignment, responsiveness, or polish is weak. Do not report complete while a gate item fails or while a practical browser check is skipped.

## Core Rules

1. Start from the product context: audience, primary task, user behavior, density, brand tone, data complexity, and device constraints.
2. Inspect the existing app before changing UI. Preserve design systems, components, tokens, routes, state patterns, translations, and accessibility conventions unless a redesign is requested.
3. Design the usable experience first. Avoid marketing filler when the request is for an app, tool, dashboard, or workflow.
4. When direction is vague or abstract, infer a concrete design strategy from context, state only high-impact assumptions briefly, and proceed unless the ambiguity creates real product risk.
5. Establish one clear focal point per screen. Secondary actions, metadata, and controls must support the primary task.
6. Use spacing, alignment, type, color, contrast, and state design deliberately. Remove elements that do not clarify hierarchy, improve usability, or reinforce product meaning.
7. Build responsive behavior from the start. Check narrow and wide viewports for wrapping, overflow, tap targets, sticky elements, modals, tables, and dense data.
8. Treat interaction states as required: hover, focus, active, disabled, loading, empty, error, success, permission-limited, offline, and long-content states.
9. Verify visually when feasible with available tools: browser automation, MCP/browser tools, Playwright, screenshots, DOM inspection, console logs, accessibility snapshots, or OS screen capture.
10. When asked to audit, critique, make premium, or match top-tier design quality, use critic mode from `references/design-rubric.md`: be specific, strict, and solution-oriented.
11. For rendered web UI audits, prefer screenshot-first evidence. Use `scripts/ui_audit.py` or available browser/MCP tools when practical.
12. For long or ambiguous UI tasks, ground decisions in inspected files, screenshots, docs, or user references. Track assumptions, unknowns, checkpoints, and verification; do not invent constraints or visual evidence.
13. Prefer in-thread checkpoints. Use scratch files only for long tasks, handoffs, audit matrices, or large visual inventories; keep them temporary, avoid committing unless asked, and summarize conclusions.
14. Use observed or stated user behavior to guide UX decisions. Infer behavior from product context, workflows, roles, data density, repeated actions, and failure states; if behavior is not observable, state assumptions briefly. Let this shape hierarchy, density, defaults, shortcuts, confirmations, progressive disclosure, empty/error states, and recovery paths.
15. Prefer a few strong, explainable decisions over many weak flourishes: one focal composition, one primary accent, one radius system, one shadow model, one icon style, and a compact type scale.
16. Make delight earned. Add a memorable visual or interaction detail only when it clarifies the product, improves confidence, reveals state, rewards completion, or strengthens brand feel.
17. Match the design direction to the app type. Do not apply the same expressive style to an admin console, finance tool, AI workbench, ecommerce flow, portfolio, game, and mobile habit app.
18. Never invent dimensions. Every padding, margin, gap, size, radius, and font value must come from an explicit scale (`references/design-foundations.md`) or the project's tokens. Off-scale one-off values are a defect unless deliberately justified. This is the primary defense against sloppy, inconsistent spacing and sizing.
19. Keep controls and surfaces consistent. All controls in a group share one height; inputs align with adjacent buttons; sibling cards share identical padding; one radius tier and one shadow system per component family; one density preset per surface.
20. Refuse the default-basic result. A plain stack of centered cards, a single accent gradient, uniform padding everywhere, and stock section order is a starting point, not a deliverable. Before finishing, ensure the screen has real hierarchy, an intentional focal point, a product-specific detail, and complete states. If it could belong to any product, it is not done.

## Workflow

### 1. Frame

Define:

- Who uses this screen.
- What they are trying to finish.
- How often they do it, what they repeat, and where mistakes or recovery are likely.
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

- SaaS/admin/operations: dense, calm, precise, scannable, restrained; signature detail should clarify status, priority, or next action.
- Finance/health/legal/security: trustworthy, legible, conservative, explicit; use restrained confidence, clear provenance, strong recovery, and avoid playful ambiguity.
- Consumer/productivity: approachable, efficient, progressive; add warmth through copy, defaults, subtle motion, and satisfying completion feedback.
- Ecommerce/booking/marketplaces: visual, comparative, trust-building; foreground product, price, availability, constraints, reviews, and selected choices.
- AI/devtools/workbenches: information-rich, command-oriented, inspectable; preserve source context, diffs, previews, logs, and fast reversible actions.
- Creative/portfolio/brand: expressive, image-led, memorable; use bolder art direction while preserving the object's first-viewport presence.
- Games/immersive tools: visual assets, motion, state feedback, low-friction controls; prioritize game state, affordances, and responsive interaction.
- Mobile-first flows: thumb-friendly, compact labels, obvious navigation, preserved context; make action placement and interruption recovery central.
- Kanban boards: treat the board as a high-density workflow map, not a full database list. On desktop, preserve full multi-column boards with fixed-width columns, horizontal scroll, edge fades, clear drop states, drag-first state changes from most of the card surface, and top shortcuts for jumping to columns. Edge fades must communicate additional scrollable content: hide the left fade at the leftmost scroll position, hide the right fade at the rightmost scroll position, hide both when there is no overflow, and transition opacity smoothly as state changes. Keep cards minimal for scanning; use hover/focus peek for brief context and a modal for full details, editing, and exceptional actions. Keep active lanes complete, but cap terminal or archive lanes to recent items with links to full archive/list views so the board stays operational. Do not rely on visible drag handles unless the interaction is otherwise unclear. On mobile, switch to a single active lane with segmented/tabs, counts, full-width cards, touch-sized details/edit actions, and no reliance on drag/drop.

When the app type and user-provided vibe conflict, let the app type set safety and usability boundaries. For example, make a finance app warm without making it playful, or make an admin tool premium without turning it into a marketing page.

Avoid defaulting to purple-blue gradients, beige monochrome, oversized cards, nested cards, decorative blobs, or generic stock-style sections.

Choose one signature moment when it fits the product:

- A striking first-viewport composition using real product, data, map, object, workflow, or generated bitmap imagery.
- A domain-specific visual treatment, such as a race timeline, model output diff, booking path, portfolio canvas, financial risk band, or live operational status strip.
- A refined microinteraction, such as a confident selected state, optimistic save feedback, smooth inspector reveal, useful hover preview, or completion transition.
- A distinctive but restrained material system, such as crisp glass, editorial contrast, tactile controls, precise mono data typography, or warm consumer surfaces.
- A memorable empty/loading/error state that feels native to the product and helps the user recover.

Keep everything around the signature moment quieter so it can land. If every region is expressive, the design loses taste.

Use this fast composition test before coding:

- Can a new user tell what object or workflow the screen is about within 3 seconds?
- Does the eye land on the intended focal point first?
- Are scan paths obvious from left-to-right/top-to-bottom or from canvas-to-controls?
- Is there a clear difference between page, section, component, and metadata hierarchy?
- Would realistic data still look intentional, or does the design depend on perfect demo copy?
- Would a different archetype make the task easier, such as master/detail instead of dashboard tiles, workbench instead of forms, or compact command center instead of a hero?
- What is the one visual or interaction detail users would remember, and does it make the product clearer rather than noisier?
- Does the layout look meaningfully different from adjacent categories? A personal portfolio, SaaS dashboard, and company profile should be distinguishable from silhouette alone.

### 4. Compose and Implement

- Use the repo's component library, theme tokens, layout primitives, and icons.
- Prefer strong grids, consistent gutters, and predictable section rhythm. Draw every spacing, size, radius, and type value from the scales in `references/design-foundations.md` unless the existing system defines a different one. Do not hand-tune per-element values.
- Fix control sizing early: choose one control-size scale and one density preset per surface, then apply them to every button, input, and select. Consistent control heights and matching input/button alignment remove most "sloppy" tells before they appear.
- Keep related controls close and unrelated regions visibly separated.
- Reserve cards for repeated items, contained tools, and modals; avoid card-in-card layouts.
- Use stable dimensions, aspect ratios, or min/max constraints for fixed-format UI.
- Treat responsive design as re-composition, not only stacking: reposition, resize, reflow, show/hide secondary detail, or split list/detail into separate mobile steps when that preserves focus.
- Preserve semantic controls, labels, keyboard flow, focus states, and contrast.
- Localize strings and update user-facing help/docs when the repo requires it.
- Avoid layout-by-decoration: do not solve weak structure with extra gradients, glows, oversized shadows, random badges, or ornamental backgrounds.
- Make compact product surfaces feel designed through alignment, spacing, typography, and state clarity before adding visual effects.

### 5. Verify

Before finalizing visible UI work:

- Run the full consistency gate in `references/consistency-checklist.md`. Fix every failure; do not merely note it. This step is required even without a browser.
- Check at least one mobile and one desktop viewport when tools are available.
- Confirm the primary action is obvious and works.
- Check for overlap, clipping, wrapping, unintended horizontal scroll, and hidden controls.
- Review empty, loading, disabled, and error states.
- Check console/runtime issues when browser tools are available.
- Compare the rendered result against the design execution contract. If it reads as generic, flat, cluttered, or template-like, revise composition before reporting completion.
- Report what was verified and any limits.

For long tasks, checkpoint after context review, design direction, implementation, and verification: evidence used, uncertainty, and next validation.

## Quality Bar

A strong result should be:

- **Purposeful:** the screen's job and primary action are clear.
- **Composed:** alignment, rhythm, whitespace, and density feel intentional.
- **Coherent:** colors, typography, icons, borders, radius, shadows, and motion belong to one system.
- **Consistent:** spacing, control sizes, alignment, and tokens are uniform; every value traces to a scale, with no ad-hoc padding or mismatched sizing.
- **Resilient:** realistic data, long text, empty states, errors, loading, permissions, and mobile layouts do not break it.
- **Usable:** users can start, complete, recover, and continue without guessing.
- **Distinctive:** it fits the product instead of looking like a generic template.
