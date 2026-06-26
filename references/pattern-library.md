# Pattern Library

Use this reference to choose proven UI patterns and adapt design inspiration responsibly.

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
- H1 should be the brand/product/place/person name or literal offer/category.
- Use supporting copy for value proposition.
- Hint at next section content in the first viewport.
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
