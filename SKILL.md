---
name: a28-ui-ux-assistant
description: Assist with premium UI/UX design, frontend layout planning, visual polish, responsive layout, user flow, interaction QA, screenshot/Playwright review, and design audits. Use for web/app screens, dashboards, forms, landing pages, design systems, component layouts, broken spacing, weak hierarchy, color/typography issues, premium/pixel-perfect polish, and abstract creative direction. Use also when UI output looks too basic, generic, or sloppy, or has inconsistent padding, spacing, sizing, control heights, alignment, radius, or tokens, to enforce a concrete design system and consistency gate. Use for requested offline HTML Before & After comparisons and Improvement Summaries of Git contributions for personal, weekly, release or stakeholder updates.
---

# UI/UX Assistant

Part of the `a28` custom skill set, maintained by adhit28.

Design for the decision people need to make. A polished interface gives the primary object useful space, makes the next action clear, and stays usable across devices, realistic content and failure states. Use composition, typography, color, imagery, motion and interaction feedback to express the product’s character.

Accessible controls, readability, clear task paths, honest feedback, responsive resilience and coherent repeated components are requirements. Layout patterns, scales, palettes, symmetry, density and signature details are choices. Treat examples as starting points. Adapt them to the brief and existing product. A conventional design can be excellent.

## Choose one report when requested

HTML reports are opt-in. Keep ordinary updates and verification inline. Generate one file for the requested purpose. Reuse reviewed evidence when available. Avoid regenerating an existing report with the same scope and evidence. Never commit or publish a report without separate explicit permission.

- **Improvement Summary** answers what changed for users over a period. For a requested personal, weekly, release or stakeholder HTML update, follow [Improvement Summary](references/improvement-summary.md). Include selected examples within that report. Skip the separate comparison offer and viewer generation.
- **Before & After** supports close inspection of matched screens in Overview, Compare and Focus. Follow [visual comparison](references/visual-comparison.md) for consent, capture and the detailed generator. Create both formats only if explicitly requested.

## Choose the scope

Inspect the existing UI and nearby equivalents before changing markup or styling. Start with the smallest scope that addresses the task.

For meaningful visual edits, preserve a safe baseline before editing when feasible. Offer a Before & After report once per task when useful, respecting any existing choice. For approved comparisons use matching labels for `--pair` and `--captions`, give the visible observations and add the actual `--view-check`. Include known page and device details. Keep routine verification independent of report approval.

- **Focused repair.** Identify the intended behavior and affected components. Follow the established visual direction, reuse its rules, and check the changed area and nearby behavior for regressions.
- **Component improvement.** Trace the component, its variants and consumers. Consider an alternative arrangement if the current structure creates friction. Review realistic content, interaction states, responsive behavior and adjacent layout.
- **New screen or substantial redesign.** Decide hierarchy and composition before choosing components or writing code. When the structure is open, sketch two arrangements with the same content. Vary the reading order, navigation or main work area. Choose one based on the task and density. Establish grid, gutters, maximum width, rhythm, control sizes and visual roles. Critique the rendered result and refine it.
- **Audit or critique.** Identify friction before suggesting visuals. Prefer screenshot evidence for rendered web UI. Describe specific problems, their effects and practical fixes. Report findings and evidence. Use critic mode for audits, critiques, premium polish and top-tier quality requests.

For long or ambiguous work, ground decisions in inspected files, screenshots, documentation or user references. Track evidence, assumptions, uncertainties and next checks in the thread after context review, design direction, implementation and verification. Reserve temporary scratch files for lengthy work, handoffs, audit matrices or large visual inventories. Summarize conclusions and keep scratch files out of commits unless requested.

For every new file, follow project instructions, tooling and nearby examples for naming and placement. Reuse folders and leave unrelated files in place.

Keep drafts and raw captures in a private task folder outside the project with separate before/after paths. Reuse the project’s existing external report folder and layout across skills. Otherwise use the sibling `<project>-reports/ui-comparison/YYYY-MM-DD/` for approved detailed comparisons or `<project>-reports/improvement-summary/YYYY-MM-DD/` for summaries. Honor an explicitly chosen flat parent layout for summaries outside Git. Use unique filenames. Keep evidence and reports out of commits and deployments.

## Make design decisions

**Understand the task.** Identify the audience, entry point, primary action, success moment and path to completion. Consider frequency, repeated actions, interruptions, mistakes and recovery. Use observed or stated behavior first. When needed, infer it from roles, workflows, data density and failure modes. State consequential assumptions briefly. Let them guide defaults, shortcuts, confirmations, disclosure and recovery.

**Lead with the work.** Decide what people must see immediately, what helps them decide and what can wait. Establish a clear focal point in the first viewport. Place actions, status and supporting information where the decision happens. Remove competing decoration, marketing filler and unnecessary controls. Keep supporting areas quiet.

**Sketch with real content.** Use actual labels, data, headlines and assets when available. Otherwise use representative examples. Let length, density and proportions influence the layout. Choose product-specific cues people use to identify, compare or locate objects, such as thumbnails for layouts, waveforms for audio or excerpts for drafts. Provide accessible equivalents.

**Choose navigation and mobile behavior.** Match navigation to destination count, depth and switching frequency. A compact switcher can serve peer views. Frequent movement through a deep hierarchy may justify persistent navigation. Preserve familiar routes and labels. Use known mobile workflows or carry the core task onto small screens. Keep important actions reachable. Retain relevant work and position across view changes, detail views and interruptions, including drafts, selections, scroll position or playback.

**Translate the brief.** For abstract direction such as “premium,” “calm” or “cinematic,” decide what people should feel, notice, trust or finish. Express that through density, composition, type, palette, imagery, feedback and motion. Infer low-risk choices and proceed. Present options for open-ended brand work or full redesigns when the user’s choice would materially change the result. Ask for clarification only when unknown audience, purpose or hard brand constraints create real product risk.

**Fit the domain.** Protect usability and safety when the desired mood conflicts with the product’s job.

- Operations and SaaS benefit from compact, scannable information, comparable numbers and clear status or next actions.
- Finance, health, legal and security flows need legibility, provenance, explicit consequences and reliable recovery.
- Consumer and productivity tools benefit from approachable defaults, warm copy and satisfying completion feedback.
- Commerce and booking put the product, price, availability, constraints, reviews and selected options within easy reach.
- AI and developer tools need inspectable results, source context, diffs, previews, logs and reversible actions.
- Portfolios and brand sites allow expressive art direction. Give the featured work a strong first-viewport presence.
- Games and immersive experiences prioritize game state, meaningful assets, motion, responsive controls and low-friction feedback.
- For Kanban boards, follow [the board playbook](references/kanban-playbook.md) for desktop navigation, cards, drag behavior, archive limits and mobile lanes.

**Give distinctive details a purpose.** When useful, choose one memorable visual or interaction that makes a decision clearer, signals state, builds confidence, rewards completion or reinforces the brand. For example, show stock and reorder thresholds on a shared scale. A selected state, save confirmation or inspector reveal can be enough. Use gradients, large cards, monochrome themes or expressive motion only when they fit the product.

Before building a new design, check whether a newcomer could recognize the task within a few seconds. Does the eye land on the intended object? Is the scan path clear? Would a different composition make the work easier? Would the design still hold up with imperfect data? If it could serve any unrelated product unchanged, revisit a decision tied to this product.

## Implement with the existing system

- Trace equivalent controls, layouts, content and states to their components, templates and styles. Reuse components for equivalent behavior and share style rules for common presentation. Use supported props or variants. Preserve routes, state patterns, translations and accessibility conventions. Localize strings and update help or docs when the repository requires it.
- Start with existing layout primitives, assets, icons and tokens. Define clear roles for typography, color, spacing, radius, elevation and control size. Use shared rules for repeated dimensions. Allow fluid values, content-driven sizing and optical corrections when they serve the composition.
- Establish aligned edges, purposeful gutters and a clear distinction between page, section, component and metadata. Group related controls closely. Align adjacent inputs and buttons. Match padding and sizing across equivalent surfaces. Vary density or emphasis when roles differ. Use tabular numbers for comparable values and reserve status colors for meaningful distinctions.
- Use cards for repeated items, contained tools and modals. Avoid nested cards and compensating decoration. Give fixed-format media stable dimensions or aspect ratios. Fix structural weaknesses through layout, hierarchy and spacing.
- Design responsive behavior from the start. Reposition or resize controls, reflow information, disclose secondary details or split list and detail into mobile steps. Maintain the primary task, reading order, touch access and recovery paths.
- Keep semantic controls, accessible names, labels, keyboard order, visible focus and readable contrast. Account for hover, focus, active, selected and disabled states where supported. Cover applicable loading, empty, error, success, permission-limited, offline and long-content states in the affected flow. Reuse established recovery paths. Check that feedback stays truthful and that people can resume their work.

## Verify and refine

Apply [the consistency checklist](references/consistency-checklist.md) to every visible change. Scope it to affected components, states and nearby behavior. For a broad redesign, check the whole surface.

1. Use an authorized preview and browser when available. Check at least one mobile and one desktop viewport. Include relevant breakpoints and inspect actual rendered output through screenshots, browser automation, DOM inspection, accessibility snapshots or screen capture. Where rendering is unavailable, check source values and state the limits.
2. Inspect the whole viewport before fine details. Verify the intended hierarchy, realistic content, scan path and product focus. On a new or redesigned screen, revise the composition if the principal object or action loses priority.
3. Exercise the primary action and relevant recovery paths. Check keyboard navigation, focus, touch targets, disabled controls and state feedback. Try representative long, dense, empty, loading and failure cases. Watch for wrapping, clipping, overlap, unintended scrolling, hidden controls and problems with sticky elements, modals or tables. Check console and runtime errors when browser tools are available.
4. Compare the result with the request and existing system. Correct in-scope failures and regressions. Recheck changed areas at the same viewport with the same content. Preserve deliberate exceptions. Stop when the task, visual direction, consistency and applicable state checks hold.
5. Report verified outcomes, unresolved findings and checks limited to source. Distinguish observed evidence from assumptions. Avoid claims about usability or conversion that the available evidence cannot establish.

## Load references as needed

Start with one or two references for the current phase. Use existing project rules first. Skip research when the design system or a focused playbook answers the question. Load foundations and the finishing checklist together only when building and finishing in the same pass.


- For substantial new screens and redesigns, use [design judgment](references/design-judgment.md) before styling. Follow the existing direction for routine repairs.
- Use [design foundations](references/design-foundations.md) for missing or inconsistent foundations. Treat its values as defaults.
- For an audit, combine [the design rubric](references/design-rubric.md) with one relevant domain playbook. Use the rubric’s critic mode when requested above. For rendered reviews prefer screenshot evidence and available browser tools.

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
