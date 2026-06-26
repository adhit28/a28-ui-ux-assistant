# Implementation Recipes

Use this reference when converting design critique into frontend structure.

## Responsive App Shell

- Use one top-level layout with named regions: header, nav/sidebar, main, optional aside, footer/action bar.
- Avoid nested scroll regions unless the product requires independent panes.
- Set `min-width: 0` on flex/grid children that contain text or tables.
- Use constrained content width for forms/detail pages; allow data tables/workbenches to use wider space.
- Keep sticky bars from covering content with bottom padding or scroll margin.
- Use content breakpoints and container queries where they reduce one-off viewport hacks.
- Account for mobile browser chrome and safe areas when using full-height regions, sticky footers, drawers, or bottom navigation.

## Toolbar With Filters

- Put title/context outside the filter toolbar.
- Keep frequent filters visible; move advanced filters into disclosure/drawer/menu.
- Show active filters as removable chips.
- Keep primary action on the same row on desktop and fixed or clearly placed on mobile.
- Avoid filters consuming the whole first mobile viewport.

## Card Grid

- Use cards for repeated objects, not arbitrary sections.
- Make the object identity, status, and next action visible.
- Keep card padding and min heights consistent.
- Do not let badges or optional metadata change card size unpredictably.
- Use CSS grid with `minmax()` and stable gaps.

## Master/Detail

- Use for review queues, inboxes, race management, CRM, inventory, and admin workflows.
- Left: searchable list/table with status and key metadata.
- Right: selected detail with primary action and tabs/sections.
- Preserve selected item in URL or state when navigation matters.
- On mobile, route or slide from list to detail instead of cramming both.

## Sticky Action Footer

- Use for long forms, destructive confirmations, setup flows, and mobile forms.
- Keep primary and secondary actions visible.
- Add top border or surface change so it reads as persistent UI.
- Ensure it does not cover validation messages or final fields.
- Disable or show loading only for the action being submitted.

## Table To Mobile Cards

- Pick 3-5 key fields for the mobile card.
- Put identifier and status at the top.
- Use metadata rows for secondary facts.
- Move rare actions into a menu; keep primary action visible if frequent.
- Preserve sorting/filtering affordances above the list.

## Dialog vs Drawer

- Use dialog for confirmation, short focused tasks, blocking decisions.
- Use drawer for contextual editing while preserving parent context.
- Avoid stacked dialogs.
- Ensure close/cancel/save behavior is predictable.
- Keep long content scrollable with visible actions.

## Visual QA CSS Checks

- Look for `overflow-x: hidden` masking real layout bugs.
- Avoid absolute positioning for ordinary layout.
- Prefer `gap` over scattered margins.
- Prefer tokens/theme variables over hardcoded values.
- Use `line-height`, `min-height`, and wrapping rules for labels/buttons/chips.
- Prefer restructuring, shortening copy, or changing layout over shrinking text until it becomes hard to scan.
- Check component behavior with the longest realistic label, largest likely number, and missing optional media.
