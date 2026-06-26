# Layout Review

Use this reference when planning, building, or reviewing layout structure, spacing, responsiveness, and broken visual composition.

## Fast Diagnosis

Ask these questions in order:

1. What is the primary task, and can the user see where to start?
2. Does the eye move through the screen in the intended order?
3. Are related elements grouped more strongly than unrelated elements?
4. Does the layout still work with realistic data, long labels, errors, and empty states?
5. Does mobile preserve task flow instead of merely stacking desktop panels?

## Composition Standards

Strong frontend design starts with structure, not decoration.

- Choose one dominant layout idea per screen: split workbench, master/detail, centered task flow, command center, object detail, or editorial reveal.
- For complex screens, compare at least two layout structures before committing. Evaluate each by semantic structure, emphasis, order, grouping, alignment, responsive behavior, and amount of visible work.
- Establish a visible reading path. Use size, position, grouping, and contrast so the eye does not bounce between equal-weight regions.
- Make the primary object large or central enough to anchor the screen. Do not let navigation, filters, or decorative areas overpower the work.
- Keep controls near the content they affect. Toolbars should feel attached to the canvas/table/form they operate on.
- Use asymmetric layouts only when the imbalance is intentional and supported by content weight.
- Give dense screens rhythm through alignment and grouping, not large empty margins.
- Use whitespace as a relationship tool: tight inside groups, wider between regions, widest between page sections.
- Favor semantic grouping before visual containers. Proximity, similarity, and shared alignment should communicate relationships before borders or cards are added.

## Spacing Standards

- Use consistent increments, usually 4px or 8px based on the existing system.
- Use internal padding to make a component readable; use external margin/gap to define relationships between components.
- Prefer `gap` in flex/grid layouts over scattered margins.
- Keep section spacing larger than component spacing so hierarchy is visible.
- Tighten vertical rhythm in dashboards and admin tools; use more whitespace for brand, editorial, and onboarding surfaces.
- Use spacing as hierarchy: small gaps for item internals, medium gaps for component groups, large gaps for regions and sections.
- Avoid equal spacing everywhere. Equal spacing implies equal relationship and equal priority.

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
- Prefer explicit grid/flex tracks over ad hoc widths. Name repeated layout primitives when the repo pattern supports it.
- Use columns, gutters, and margins deliberately. The most important regions should usually claim the strongest grid span or most stable position.
- Preserve key lines across header, toolbar, content, and actions so the eye can scan vertically and horizontally.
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

Responsive methods to consider:

- **Reposition:** move regions to preserve the natural scan path at wider widths.
- **Resize:** change region width, margins, and image/chart scale while preserving readability.
- **Reflow:** convert one column to multiple columns or multiple panes when space supports it.
- **Show/hide:** reduce secondary metadata on small screens while keeping essential context.
- **Re-architect:** split list/detail, filters/results, or canvas/inspector into different mobile steps when stacking would bury the task.

Responsive implementation standards:

- Prefer content-driven breakpoints over device-name breakpoints. Change layout when text, controls, tables, or media actually need a different structure.
- Use container queries for reusable components when component width matters more than viewport width.
- Use logical properties such as `inline-size`, `margin-inline`, and `padding-block` when the codebase supports internationalization or bidirectional layouts.
- Avoid fixed viewport-height layouts that fail on mobile browser chrome. Use dynamic viewport units or safe-area-aware constraints when sticky bottom actions, full-height panels, or mobile sheets are present.
- Keep touch targets at least 44px in the main mobile action path unless the existing platform standard defines a different minimum.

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
- Convert generic dashboard tiles into task-led regions: exceptions, next actions, live status, recently changed objects, or compare-and-decide tables.
- Use tabs only for peer-level views, not for required sequential steps.
- Use steppers or progress indicators for multi-step flows where order matters.
- Use split buttons or menus for rare secondary actions.
- Use sticky local action bars for long forms where save/cancel would otherwise be lost.

## Premium Layout Bar

Before considering layout finished, it should pass these checks:

- **Intentional first viewport:** the first screen shows the product object, current state, and primary action without explanatory filler.
- **Clear density:** power-user surfaces are compact and scannable; brand surfaces are spacious and image/data-led; neither feels accidentally sparse.
- **No generic card grids:** cards are used only where they improve recognition, comparison, or containment.
- **Stable real content:** long names, missing values, filters, counts, warnings, and loading states do not shift the whole composition.
- **Responsive re-composition:** mobile changes the structure where needed instead of blindly stacking desktop regions.
- **Strong key lines:** major text starts, controls, data, and actions align in ways that make scanning feel effortless.
- **Hierarchy by structure:** the layout still reads correctly if decorative color, shadows, and imagery are temporarily removed.

## Layout Archetypes

Use these proven structures before inventing a new composition:

- **Master/detail:** list or table on one side, selected object on the other. Good for admin workflows, inboxes, race management, CRM, inventory, and review queues.
- **Hub and drill-down:** overview page with strong cards/rows that navigate to detail pages. Good when detail screens are complex.
- **Workbench:** toolbar plus dominant canvas/table/editor area plus optional inspector. Good for tools, scoring, builders, maps, and editors.
- **Wizard:** ordered steps with clear progress and guardrails. Good when users must complete setup in a required sequence.
- **Command center:** compact summary, alerts, key metrics, and action queues. Good for dashboards where users monitor and intervene.
- **Editorial flow:** strong visual lead, paced content sections, and deliberate reveal. Good for brand/product pages and portfolios.

## Density Calibration

Match spacing and component size to usage frequency:

- Daily power-user screens should be compact, scannable, and keyboard-friendly.
- Occasional setup screens can use more guidance, larger targets, and clearer grouping.
- Public marketing pages can use larger type and image-led rhythm, but must still reveal the actual offer quickly.
- Data-heavy screens should optimize comparison and exception finding over decorative polish.

If the interface feels both busy and sparse, the issue is usually weak grouping: reduce borders, align starts, tighten related items, and increase separation only between major regions.
