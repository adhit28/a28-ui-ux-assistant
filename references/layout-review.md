# Layout Review

Use this reference when planning, building, or reviewing layout structure, spacing, responsiveness, and broken visual composition.

## Fast Diagnosis

Ask these questions in order:

1. What is the primary task, and can the user see where to start?
2. Does the eye move through the screen in the intended order?
3. Are related elements grouped more strongly than unrelated elements?
4. Does the layout still work with realistic data, long labels, errors, and empty states?
5. Does mobile preserve task flow instead of merely stacking desktop panels?

## Spacing Standards

- Use consistent increments, usually 4px or 8px based on the existing system.
- Use internal padding to make a component readable; use external margin/gap to define relationships between components.
- Prefer `gap` in flex/grid layouts over scattered margins.
- Keep section spacing larger than component spacing so hierarchy is visible.
- Tighten vertical rhythm in dashboards and admin tools; use more whitespace for brand, editorial, and onboarding surfaces.

Common practical ranges:

- Compact controls: 4-8px gaps
- Form fields in a group: 12-16px gaps
- Card content padding: 16-24px
- Dashboard panel gaps: 16-24px
- Page section spacing: 32-80px depending on density
- Mobile page side padding: 16-20px
- Desktop constrained content width: 1120-1440px unless the data view needs more

## Grid and Alignment

- Align titles, content starts, and action groups to the same grid line.
- Avoid centered text in dense operational UIs; it slows scanning.
- Use equal-height cards only when comparison matters; otherwise allow content to define height.
- Use stable widths for toolbars, icon buttons, counters, chips, and tabular controls.
- Do not let badges, filters, or action buttons change layout when content updates.
- Avoid nested cards. If a card needs subregions, use dividers, subtle surface differences, or spacing.

## Responsive Checks

Check at least:

- 360x740 mobile
- 768x1024 tablet
- 1280x800 desktop
- A wide desktop if the app has dashboards or data tables

Look for:

- Horizontal scroll outside intentional tables
- Text inside buttons/chips wrapping poorly
- Sticky headers/footers covering content
- Modals taller than the viewport without usable scrolling
- Tables that need card/list alternatives on mobile
- Filters that consume the whole first viewport
- Primary action pushed below secondary controls
- Dense cards becoming unreadable after stacking

## Broken Layout Symptoms

- Equal visual weight everywhere
- Too many border boxes fighting each other
- Large empty areas next to cramped content
- Buttons not aligned with the content they affect
- Labels far away from inputs or values
- Icons with unclear meaning and no tooltip/label
- Truncated text without a way to inspect the full value
- Content hidden under fixed navigation
- Inconsistent border radius or shadow levels

## Fix Patterns

- Replace scattered cards with a two-column master/detail layout for complex workflows.
- Move secondary metadata into compact rows, chips, accordions, or side panels.
- Convert large filter blocks into a toolbar with collapsible advanced filters.
- Use tabs only for peer-level views, not for required sequential steps.
- Use steppers or progress indicators for multi-step flows where order matters.
- Use split buttons or menus for rare secondary actions.
- Use sticky local action bars for long forms where save/cancel would otherwise be lost.
