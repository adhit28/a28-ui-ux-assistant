# Consistency Checklist

A mandatory pre-completion gate. Run it before reporting any visible UI work as done. It exists to catch the exact failures that make output look "too basic" or "sloppy": inconsistent padding, mismatched sizes, off-grid alignment, and drifting styles.

Do not skip this because the code "looks fine." Most inconsistency is invisible while writing and obvious once rendered. Prefer to verify against the actual rendered UI or the source values, not memory.

## How to Run It

1. Grep/scan your own output for the specific tells below.
2. Fix every failure. Do not report "minor spacing could be improved" — fix it.
3. If a value is off-scale on purpose, keep it but be ready to justify it.

Check consistency against the project's system or the chosen direction, not against one prescribed aesthetic. Custom scales, fluid values, multiple brand colors, asymmetric composition, and different density by region are valid when coherent. Correct accidental inconsistencies; do not flatten meaningful variation into uniform styling. Accessibility and state/recovery checks still apply to every direction.

## Spacing Consistency

- [ ] Repeated padding/margin/gap roles use shared tokens or rules. Distinguish intentional custom/fluid values from accidental outliers.
- [ ] Equivalent cards/panels use consistent padding; differences correspond to different roles or composition.
- [ ] Spacing communicates grouping: related items sit closer than unrelated groups at the chosen density.
- [ ] Section rhythm is purposeful. Variation supports pacing or content hierarchy rather than drifting arbitrarily.
- [ ] No compensating negative margins hacking around a spacing mistake.

Quick scan (adapt to stack):
```
rg -n "\[[0-9]+px\]|[0-9]+px" <files>        # candidate literals; inspect their role, do not reject automatically
rg -n "p[trblxy]?-[0-9]+|gap-[0-9]+|m[trblxy]?-[0-9]+" <files>  # compare spacing roles across equivalent components
```

## Size Consistency

- [ ] Comparable buttons/inputs/selects share the chosen control-height rules; intentional priority differences remain aligned and usable.
- [ ] Inputs and adjacent buttons match height exactly.
- [ ] Icon-only buttons are square at the control height.
- [ ] Icon sizes are consistent within a group (e.g. all 16 or all 20, not mixed).
- [ ] Avatar/thumbnail sizes come from a fixed set, not arbitrary per-instance values.
- [ ] Repeated components have stable layout rules. Use fixed/min/max sizing when comparison needs it and content-driven heights when reading needs it.

## Alignment Consistency

- [ ] Elements align to the grid/columns; no element sits a few px off its neighbors.
- [ ] Left edges of labels, inputs, and section content line up on a shared axis.
- [ ] Numbers in comparable columns are right-aligned with tabular numerals.
- [ ] Icons and text on the same line share a baseline/center alignment (no icons floating high or low).
- [ ] Optical alignment applied where geometric alignment looks off (e.g. leading icons, glyph-heavy buttons).

## Style / Token Consistency

- [ ] Shape roles are consistent per component family; nested surface corners account for inset spacing, with unrelated pills/controls assessed by role.
- [ ] One shadow system; no border+shadow+gradient+glow pile-ups.
- [ ] Brand, action, data, and status colors have clear roles; multiple accents preserve hierarchy and unambiguous warnings.
- [ ] No hardcoded hex/rgb that bypasses theme tokens/roles.
- [ ] Type follows the chosen hierarchy, including bounded fluid sizes where useful; equivalent roles do not drift.
- [ ] Labels and values have clear priority while instructions, field labels, and warnings remain readable.
- [ ] Density is consistent within each role; transitions between spacious and compact regions have a purpose.

## State Consistency

- [ ] Hover, focus, active, disabled defined for every interactive element, styled consistently across the screen.
- [ ] Focus rings are visible and use one shared style.
- [ ] Active/selected states are stronger than hover states.
- [ ] Loading, empty, and error states exist for user-facing flows and match the product's visual language.
- [ ] Disabled controls preserve layout (no width jump on state change).

## Resilience Pass

- [ ] Long text (names, titles, translated strings) wraps or truncates gracefully, with a way to see full value.
- [ ] Empty data does not collapse the layout; preserve active filters and a recovery path when filtering returns no results.
- [ ] Large data (many rows/cards, huge numbers) stays formatted and scrollable, no overflow.
- [ ] No unintended horizontal scroll at 360, 768, 1280.
- [ ] Mobile keeps the primary action reachable; nothing critical hidden behind hover.

## Verdict

Only report the UI as done when every box is checked or every exception is deliberate and justified. If you could not verify some boxes (no browser/render access), say which ones and why, rather than implying they pass.
