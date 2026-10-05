# Pattern Library

Use this reference to choose proven UI patterns and adapt design inspiration responsibly. These patterns are options, not an exhaustive menu or prescribed page structure. For visual comparisons and adaptation tradeoffs, read [Design Judgment](design-judgment.md).

## Rule for References

Do not copy a template blindly. Extract the principle, then adapt it to the product, data, brand, and component system.

Good reference use:

- Identify why a layout works.
- Translate the hierarchy, rhythm, and interaction model.
- Use project tokens and components.
- Adjust density to the user's actual workflow.

Poor reference use:

- Copy a visual style that conflicts with the product.
- Add decorative sections that do not help the task.
- Use a template that only works with perfect marketing content.
- Ignore existing design system constraints.

## Domain Fit

Choose patterns by what the app helps users do, not by what looks impressive in isolation.

- Repeated-use work apps need scan speed, stability, and predictable controls.
- High-stakes apps need explicit state, provenance, recovery, and conservative visual confidence.
- Consumer apps need approachability, progressive disclosure, and rewarding feedback.
- Brand and portfolio surfaces can spend more visual energy on first impression, pacing, and imagery.
- Games and immersive tools need immediate state readability, fast feedback, and clear controls before ornament.
- AI and developer tools need inspectability: source context, diffs, logs, previews, and reversible actions.

If a pattern fights the app's real usage frequency, stakes, or content shape, choose a different pattern.

## Silhouette Discipline

Before designing a page, choose a silhouette: the large-scale shape of the first viewport and next section. Different app/site types need different silhouettes.

- Do not default every website to `top nav + split hero + image card + metric row + three cards`.
- If producing several site types for comparison, let different tasks and evidence produce appropriate silhouettes: editorial, workbench-like, institutional/proof-led, commerce grid, immersive, or another fit. Do not force novelty when a shared structure serves the same task well.
- Judge silhouette before styling. If the wireframe already feels generic, color and imagery will not save it.
- Make the first viewport reveal the category: a portfolio should feel like a person's body of work; a company profile should feel like an institution with proof; a SaaS page should feel like a product/workflow.

## Portfolio vs Company Profile

Personal portfolios and company profiles are not interchangeable brand pages.

### Personal Portfolio

Purpose: make one person's taste, judgment, process, and selected work memorable.

Research-backed priorities:

- Make the reader understand the person's specialty, strengths, process, and design style quickly.
- Curate a few strong projects instead of showing everything. Prefer 3-5 case studies when enough work exists.
- For each featured project, expose problem, role, constraints, process, solution rationale, outcome, tradeoffs, and learning.
- Show real work artifacts where possible: sketches, whiteboards, prototype frames, research notes, annotated flows, rejected concepts, and final screens.
- Keep the homepage scannable for recruiters and peers who will not read every word.
- Make the person's future-fit visible: what kind of work they want more of, not only what they have done before.

Better silhouettes:

- **Case-study dossier:** compact personal intro plus 3-5 project dossiers with role, constraint, artifacts, outcome, and learning.
- **Process-first portfolio:** large annotated artifact or prototype flow, with project index and method notes around it.
- **Editorial manifesto:** personal thesis, small proof column, and a selected-work index peeking into the first viewport.
- **Interactive resume:** experience rail, selected work canvas, skill clusters, testimonials, and contact action.
- **Personal narrative:** short chapters by year/theme, each tied to a project and visible artifact.

Signature moments:

- A distinctive project index, annotated artifact, personal operating principles, handpicked case-study evidence, or availability/status treatment.
- Typography and pacing can be expressive. The person's point of view should be visible, not just their headshot.

Avoid:

- Corporate metric strips, generic facility imagery, anonymous office photos, and institutional trust language.
- Making all projects identical cards unless the card grid itself has a strong editorial system.
- Huge personal statements that hide work evidence below the fold.
- Polished screenshots without role, constraints, process, or outcome.

### Company Profile

Purpose: make an organization credible, capable, and easy to evaluate.

Research-backed priorities:

- Establish trust through professional design quality, clear organization, and unambiguous navigation labels.
- Disclose evaluation information upfront: what the company does, who it serves, where it operates, contact path, constraints, pricing/engagement model when relevant, and documentation access.
- Provide comprehensive, correct, current content that shows expertise and full range of services.
- Use proof that can be evaluated: certifications, locations, leadership, clients/sectors, process, case evidence, operating metrics, policies, external links, press, reviews, or third-party validation.
- Prefer real process/team/facility imagery over generic end-state or stock-like images.
- Show who users will work with and how delivery happens, especially for high-trust services.

Better silhouettes:

- **Institutional proof stack:** capability summary, certifications, operating footprint, client sectors, and audited metrics.
- **Capability matrix:** services by industry, region, compliance, capacity, and delivery model.
- **Operations map:** facilities, supply chain, service areas, process timeline, and escalation structure.
- **Leadership and governance:** executive profile, principles, board/advisors, policies, and proof points.
- **Investor/vendor profile:** company facts, financial/operational signals, risk controls, documents, and contact path.

Signature moments:

- A capability matrix, facility/service map, certification ledger, timeline, client-sector band, or audited performance snapshot.
- Visual tone should feel accountable and durable. Expressiveness should come from proof, structure, and photography, not personal flair.

Avoid:

- Portfolio-style personal voice, dramatic individual hero treatment, vague brand poetry, and case-study layouts that obscure what the company actually does.
- Generic metrics without definitions or context.
- Anonymous imagery that does not show people, process, facilities, product, or evidence.
- Hiding practical evaluation details behind a contact form.

## Pattern Choices

### Dashboards

Use when users monitor and act on changing information.

- Top summary only for metrics that change decisions.
- Group charts by question, not chart type.
- Put alerts and exceptions before vanity metrics.
- Keep tables dense and sortable when comparison matters.
- Use drill-down paths from summary to detail.

### Data Tables

Use when users compare rows or need precision.

- Keep core identifiers sticky or visually strong.
- Use right alignment for comparable numbers.
- Use status chips sparingly and consistently.
- Provide pagination or virtualization for large data.
- Offer card/list alternatives on small screens when columns collapse badly.

### Forms and Creation Flows

Use when users create or configure something.

- Start with fields that define the object identity.
- Split complex setup into logical sections.
- Use previews when configuration affects visible output.
- Save drafts or preserve values where loss would be costly.
- Use confirmation only for destructive or irreversible actions.

### Detail Pages

Use when users inspect one object and act on it.

- Header should identify object, status, and primary action.
- Put key facts near the top in a scannable block.
- Use tabs for major categories of related information.
- Use activity/history near actions if trust or auditability matters.

### Landing/Hero Pages

Use when persuasion is the job.

- First viewport must show the product, place, object, person, or offer clearly.
- Make the offer identifiable through the headline, supporting copy, imagery, or their combination. An expressive H1 is valid when the surrounding content makes the subject clear.
- Use supporting copy to resolve the audience's next question.
- Provide a clear path into further content; a section peek is one option, not a requirement.
- Prefer meaningful imagery or immersive interaction over abstract decoration.

### Tools and Editors

Use when users manipulate an object or state repeatedly.

- Keep the object/canvas/work area dominant.
- Put frequent tools close to the work area.
- Use icons with tooltips for familiar tool actions.
- Keep inspector/settings panels predictable.
- Make undo/redo, save, and status visible when relevant.

### Mobile App Screens

Use when the primary experience is phone-sized.

- Keep the main action within comfortable thumb reach when possible.
- Avoid placing too many controls in the top bar.
- Use bottom sheets for contextual actions and filters.
- Keep lists scannable with clear primary text, secondary metadata, and one obvious row action.
- Preserve vertical space by using compact headers after scroll when the screen is task-focused.

### Commerce and Booking

Use when users compare, choose, reserve, or buy.

- Make price, availability, constraints, and trust signals visible before commitment.
- Separate browsing from checkout/confirmation flows.
- Keep filters fast and reversible.
- Show selected options persistently during multi-step booking.
- Use confirmations that summarize the user's exact choice.

### AI and Assistant Interfaces

Use when users ask, generate, review, or refine.

- Make input affordance obvious and persistent.
- Show examples only when they help users start, then get out of the way.
- Stream or stage progress for long-running work.
- Preserve source context, citations, diffs, or previews where trust matters.
- Make regenerate, accept, edit, and discard choices explicit.

## Final Quality Bar

A strong result should feel:

- Easy to start using without instructions
- Clearly aligned and intentionally spaced
- Visually balanced across the whole viewport
- Responsive without losing task priority
- Complete across real states, not only happy path
- Distinct enough to avoid looking like a generic template

## Anti-Patterns

- Dashboard hero sections that bury the user's actual work.
- Form pages with no clear save location or validation recovery.
- Beautiful cards that cannot handle real content length.
- Tables replaced with cards when comparison is the main task.
- Sidebars with too many equal-weight navigation items.
- Icons used as decoration rather than recognition or action.
- Empty states that explain the feature but do not help the user proceed.
- Modals stacked on modals.
- Filters that reset unexpectedly or hide active criteria.
