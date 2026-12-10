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
- Choosing composition, learning from visual references, and preserving creative freedom: `references/design-judgment.md`
- Website type defaults, common page structures, and sitemap starting points: `references/website-structures.md`
- Scoring, critic mode, and go/no-go quality judgment: `references/design-rubric.md`
- Before/after critique examples: `references/before-after-examples.md`
- Practical implementation recipes: `references/implementation-recipes.md`
- Framework-specific implementation choices: `references/framework-recipes.md`
- Screenshot critique examples: `references/screenshot-review-examples.md`
- Domain playbooks: `references/saas-dashboard-playbook.md`, `references/forms-playbook.md`, `references/landing-page-playbook.md`, `references/mobile-ui-playbook.md`, `references/data-table-playbook.md`, `references/ai-interface-playbook.md`
- UX research, standards, or evidence for a specific design decision or audit finding. Read the relevant section of [UX Practices](references/ux-practices.md).
- Style selection when a new direction is open or the user asks for options. Use [Visual Style Catalog](references/visual-style-catalog.md) to match the task, surface, and brand to suitable directions and verify their tradeoffs.
- Optional automated UI checks: run `scripts/ui_audit.py` when Playwright is available and the user wants screenshot/viewport evidence.

Start with one or two references for the current phase:

- Writing/restyling UI: use the project's tokens; load `design-foundations.md` when a foundation is missing or inconsistent. For substantial new screens or redesigns, use `design-judgment.md` to choose composition before styling. Load deeper layout/component guidance only as needed.
- Finishing UI: `consistency-checklist.md` before reporting done.
- Auditing: `design-rubric.md` plus one domain/playbook reference.

Skip the research references when the existing design system or a focused playbook already answers the question. For routine fixes, follow the established visual direction.

Do not load `design-foundations.md` and `consistency-checklist.md` at the same time unless you are both building and finishing in one pass.

## Design Judgment and Creative Freedom

Separate requirements from defaults. Accessible controls, readable content, clear task paths, honest state feedback, responsive resilience, and coherent repeated components are requirements. Layout archetypes, scales, palettes, section order, symmetry, density, and signature moments are adjustable design choices.

The reference tables and playbooks are starting hypotheses, not templates or an exhaustive list of valid designs. Let the user's direction, existing product, content, and workflow determine which choices fit. Preserve the purpose of a guideline when changing its form: a different spacing rhythm can still group content clearly; a vivid palette can still establish action priority.

Use references to understand relationships and tradeoffs, then compose for the actual task. Judge originality by product fit and considered decisions, not by forced novelty. A simple conventional interface can be excellent. See `references/design-judgment.md` for contrasting visual studies and an evidence-based refinement loop.

## Design Execution Contract

For a new screen or redesign, decide the content hierarchy and composition before choosing components or writing code. Scale the design pass to the scope. For a focused repair, identify the intended behavior, reuse the existing design rules, and verify the affected components.

1. **Lead with the user's primary object and decision.** Identify what they came to inspect, compare, create, or change. Give it the most useful space in the first viewport and place the next action, relevant status, and supporting information where the decision happens.
2. **Sketch with representative content.** Use the actual headline, labels, images, and data when available. Use realistic examples for missing content and let its length, density, and proportions shape the layout. Plan for the relevant long, dense, empty, loading, error, permission, and offline states as part of the design.
   - **Choose cues from the product itself.** Identify what people use to recognize, compare, or locate an object. A thumbnail can distinguish similar layouts, a waveform can locate a pause in audio, and a text excerpt can identify a draft. Use the cue that helps with that task. Give meaningful visual cues an accessible equivalent.
3. **Choose the composition.** When the structure is meaningfully open, sketch two different arrangements using the same content. Change the reading order, navigation, or main work area. Choose based on the task and content density, then establish the grid, gutters, maximum width, and rhythm. Use [Design Judgment](references/design-judgment.md) for examples.
   - **Size navigation to its job.** Consider how many destinations people need, how deep the hierarchy goes, and how often they switch. A few peer views can share a compact switcher. Frequent movement through a deep hierarchy can justify a persistent navigation area. Keep familiar routes and labels where they serve the workflow.
   - **Design for the mobile use context.** Use the brief or observed behavior to decide what people need to accomplish on the device and which information or action should stay within reach. If the context is unknown, carry the core task onto the smaller screen. When someone opens details, switches views, or resumes after an interruption, preserve their relevant place and work, such as a playhead, text selection, form draft, or scroll position.
4. **Turn brand intent into visual choices.** Use the project's tokens and assets where they exist. Define the roles of typography, color, spacing, radius, elevation, icons, imagery, and control sizing for the chosen composition. For a calm, precise operations screen, use aligned tabular numbers, compact spacing for repeated data, and distinct colors for meaningful status changes. Use [Design Foundations](references/design-foundations.md) when the project needs defaults.
5. **Give one distinctive detail a job.** When it helps the task, choose a visual or interaction detail that clarifies a decision or state, then keep supporting areas quiet. An inventory row can show current stock and its reorder threshold on a shared scale so the user can see how close it is to running out.

For a new screen or substantial redesign, critique the rendered result. After implementation, apply `references/consistency-checklist.md` to the changed UI and nearby behavior the change could affect. Fix regressions and in-scope failures. In an audit, report findings and evidence. Use rendered checks when an authorized preview and browser are available, and identify any checks you could only assess in source.

## Core Rules

1. Start from the product context: audience, primary task, user behavior, density, brand tone, data complexity, and device constraints.
2. **Prioritize reuse in implementation.** Inspect the existing UI before writing markup or styles. Reuse the same existing component or template for equivalent UI across controls, content, layouts, and states. Share existing style rules when only presentation matches. Use supported props or variants for specific content, actions, and styling. Preserve the existing design system, routes, state patterns, translations, and accessibility conventions within the scope of the request.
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
15. Prefer a few strong, explainable decisions over many weak flourishes. Establish clear visual priority and coherent roles for color, type, shape, elevation, and icons; the number and style of those roles should fit the product.
16. Make delight earned. Add a memorable visual or interaction detail only when it clarifies the product, improves confidence, reveals state, rewards completion, or strengthens brand feel.
17. Match the design direction to the app type. Do not apply the same expressive style to an admin console, finance tool, AI workbench, ecommerce flow, portfolio, game, and mobile habit app.
18. Avoid accidental dimension drift. Repeated elements should use shared tokens or rules. Custom scales, fluid values, content-driven sizes, and optical corrections are valid when they serve the composition; use `references/design-foundations.md` as a fallback, not a whitelist.
19. Keep comparable controls and surfaces consistent. Inputs align with adjacent buttons; equivalent cards share padding and style. Different component roles can use different sizes, density, or treatments when their relationship remains clear.
20. Avoid generic output produced without considering the task. Before finishing, check hierarchy, realistic content, product-specific affordances, and complete states. A simple stack, familiar layout, or restrained palette is valid when it serves the user; do not add decoration or novelty just to appear designed.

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

Infer and act for low-risk visual direction. For a full redesign or brand-defining work, present options when the direction is open and the user's choice would materially change the outcome. Ask a clarifying question only when audience, product purpose, or hard brand constraints are unknowable and materially affect the outcome.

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

Avoid choosing purple-blue gradients, beige monochrome, oversized cards, nested cards, decorative blobs, or stock-style sections by habit. Any treatment should earn its place through brand, content, or interaction needs; it is not forbidden solely because it is familiar.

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

- Trace nearby equivalents to their components and CSS or utility classes. Start with the repo's layout primitives and icons. Use [Shared Components and Styles](references/component-craft.md#shared-components-and-styles) when deciding what to share.
- Prefer strong alignment, coherent gutters, and purposeful rhythm. Use shared tokens for repeated elements; adapt scales, fluid sizing, and deliberate offsets to the composition instead of imposing the foundation defaults on every product.
- For a new or substantially redesigned surface, choose control sizes and density early. For a focused repair, align affected controls with the established sizing rules and check related elements for regressions.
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

- Apply the consistency gate to the requested scope, using source checks where rendering is unavailable.
- Check at least one mobile and one desktop viewport when tools are available.
- Confirm the primary action is obvious and works.
- Check for overlap, clipping, wrapping, unintended horizontal scroll, and hidden controls.
- Review the empty, loading, disabled, and error states relevant to the changed flow.
- Check console/runtime issues when browser tools are available.
- Compare the rendered result with the requested design change. For a new or substantially redesigned screen, revise the composition if the hierarchy or product focus falls short.
- Report what was verified and any limits.

For long tasks, checkpoint after context review, design direction, implementation, and verification: evidence used, uncertainty, and next validation.

## Quality Bar

A strong result should be:

- **Purposeful:** the screen's job and primary action are clear.
- **Composed:** alignment, rhythm, whitespace, and density feel intentional.
- **Coherent:** colors, typography, icons, borders, radius, shadows, and motion belong to one system.
- **Consistent:** comparable components share spacing, sizing, and style rules; differences express role, content, or intentional composition rather than accidental drift.
- **Resilient:** realistic data, long text, empty states, errors, loading, permissions, and mobile layouts do not break it.
- **Usable:** users can start, complete, recover, and continue without guessing.
- **Distinctive:** it fits the product instead of looking like a generic template.
