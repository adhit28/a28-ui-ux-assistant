# Framework Recipes

Use this reference when implementing UI improvements in a specific frontend stack. Prefer the host app's established patterns over these defaults.

## React

- Keep layout decisions close to the component that owns the region.
- Use derived data with memoization when filtering/sorting visible UI.
- Avoid storing duplicate UI state that can be derived from props, URL, or server data.
- Split components by user-facing region, not every tiny visual element.
- Keep loading, empty, error, and success states in the same component path as the happy state.

## MUI

- Use theme tokens and `sx` consistently before custom CSS.
- Prefer MUI layout primitives and documented component variants.
- Use `Grid`/`Stack`/`Box` intentionally; avoid arbitrary nested `Box` wrappers.
- Use `TextField`, `Select`, `Autocomplete`, `DatePicker`, `Dialog`, `Drawer`, and `Menu` rather than custom controls unless needed.
- Keep dialog content scrollable and actions visible.
- Use semantic colors for alerts/status, but do not overuse saturated chips.

## Tailwind

- Extract repeated component recipes into local components or class helpers.
- Avoid long, one-off class strings repeated across files.
- Use responsive prefixes intentionally; check mobile-first behavior.
- Prefer design tokens in config for custom colors, shadows, radius, and spacing.
- Avoid stacking many effects on a single element.
- Use container-query utilities or local CSS when component-level responsiveness is clearer than viewport breakpoints.

## shadcn/ui

- Preserve accessible Radix behavior.
- Use variants for repeated button/card/badge/table patterns.
- Avoid turning every section into a card.
- Keep form descriptions and validation close to fields.
- Check dark mode and focus states after styling.

## Plain HTML/CSS

- Use semantic HTML first: buttons, links, labels, inputs, headings, tables, lists.
- Use CSS grid/flex with `gap`.
- Use custom properties for repeated colors, spacing, radius, and shadows.
- Add `min-width: 0` to flex/grid children that can overflow.
- Avoid layout based on fixed pixel heights unless content is truly fixed-format.
- Prefer logical properties for spacing and sizing when the layout may support RTL or localization.
