# Screenshot Review Examples

Use this reference when reviewing screenshots or rendered UI. Lead with visible evidence, not abstract taste.

## Example 1: Cramped Dashboard Header

Observation:

- Header title, filters, and primary action are competing on one line.
- On mobile, the action wraps below filters and loses priority.

Impact:

- Users cannot quickly tell whether they should filter, act, or inspect status first.

Fix:

- Split header into title/context row and compact action/filter row.
- Keep primary action right-aligned on desktop and full-width or sticky on mobile.
- Move advanced filters into a menu or drawer.

## Example 2: Weak Card Grid

Observation:

- Cards have similar visual weight, inconsistent heights, and optional badges shift content.

Impact:

- The grid feels noisy and comparison is harder than it should be.

Fix:

- Standardize card padding, title height, metadata order, and status placement.
- Reserve accent color for status or primary action only.
- Use a consistent footer/action region.

## Example 3: Low-Trust Form

Observation:

- Required fields are mixed with optional details.
- Error appears as a toast and the first invalid field is off-screen.

Impact:

- Users may lose confidence and repeat mistakes.

Fix:

- Group required fields first.
- Add inline validation and focus/scroll to the first error.
- Keep save actions visible and preserve all typed values.

## Example 4: Generic Landing Page

Observation:

- The hero uses abstract visuals and a vague headline.
- The product is not visible in the first viewport.

Impact:

- The page may look polished but fails to communicate a specific offer.

Fix:

- Replace abstract art with product, place, object, or result imagery.
- Make the offering clear through headline, supporting copy, and imagery together; keep an expressive headline when the context makes it understandable.
- Add proof near the CTA and reveal the next section.

## Example 5: Broken Mobile Table

Observation:

- Table columns shrink until labels and values clip.
- Row actions are hidden behind hover behavior.

Impact:

- Touch users cannot compare or act reliably.

Fix:

- Use mobile cards with identifier/status/key metric/action when record inspection dominates; retain a usable scrollable table when cross-row comparison is the task.
- Keep overflow menu visible.
- Preserve filters and sort state above the list.
