# Consistency Checklist

A mandatory pre-completion gate. Run it before reporting any visible UI work as done. It exists to catch the exact failures that make output look "too basic" or "sloppy": inconsistent padding, mismatched sizes, off-grid alignment, and drifting styles.

Do not skip this because the code "looks fine." Most inconsistency is invisible while writing and obvious once rendered. Prefer to verify against the actual rendered UI or the source values, not memory.

## How to Run It

1. Grep/scan your own output for the specific tells below.
2. Fix every failure. Do not report "minor spacing could be improved" — fix it.
3. If a value is off-scale on purpose, keep it but be ready to justify it.

## Spacing Consistency

- [ ] Every padding/margin/gap value comes from the spacing scale (0,4,8,12,16,20,24,32,40,48,64,80,96). No stray `13px`, `p-[15px]`, `gap-[18px]`.
- [ ] Sibling cards/panels use **identical** padding, not "close" values (no card at 16 next to a card at 20).
- [ ] Related items use one gap; unrelated groups use a larger gap; the two are clearly different (≥2 steps apart), not both 16.
- [ ] Vertical rhythm between sections is consistent, not hand-tuned per section.
- [ ] No compensating negative margins hacking around a spacing mistake.

Quick scan (adapt to stack):
```
grep -nE "\[[0-9]+px\]|[0-9]+px" <files>        # off-scale literals in Tailwind/CSS
grep -nE "p[trblxy]?-[0-9]+|gap-[0-9]+|m[trblxy]?-[0-9]+" <files>  # list every spacing value, look for outliers
```

## Size Consistency

- [ ] All buttons/inputs/selects in the same row or toolbar share one control height (32/40/48).
- [ ] Inputs and adjacent buttons match height exactly.
- [ ] Icon-only buttons are square at the control height.
- [ ] Icon sizes are consistent within a group (e.g. all 16 or all 20, not mixed).
- [ ] Avatar/thumbnail sizes come from a fixed set, not arbitrary per-instance values.
- [ ] Repeated components (cards, rows, list items) share fixed or min/max dimensions so realistic content does not make them jitter.

## Alignment Consistency

- [ ] Elements align to the grid/columns; no element sits a few px off its neighbors.
- [ ] Left edges of labels, inputs, and section content line up on a shared axis.
- [ ] Numbers in comparable columns are right-aligned with tabular numerals.
- [ ] Icons and text on the same line share a baseline/center alignment (no icons floating high or low).
- [ ] Optical alignment applied where geometric alignment looks off (e.g. leading icons, glyph-heavy buttons).

## Style / Token Consistency

- [ ] One radius tier per component family; nested radius ≤ parent radius.
- [ ] One shadow system; no border+shadow+gradient+glow pile-ups.
- [ ] One primary accent; status colors used only for status.
- [ ] No hardcoded hex/rgb that bypasses theme tokens/roles.
- [ ] Type comes from the ramp; no random one-off font sizes.
- [ ] Labels are consistently quieter (weight/color) than the values they describe.
- [ ] One density preset per surface (no compact table wedged into a spacious panel).

## State Consistency

- [ ] Hover, focus, active, disabled defined for every interactive element, styled consistently across the screen.
- [ ] Focus rings are visible and use one shared style.
- [ ] Active/selected states are stronger than hover states.
- [ ] Loading, empty, and error states exist for user-facing flows and match the product's visual language.
- [ ] Disabled controls preserve layout (no width jump on state change).

## Resilience Pass

- [ ] Long text (names, titles, translated strings) wraps or truncates gracefully, with a way to see full value.
- [ ] Empty data does not collapse the layout; filters hide when there is nothing to filter.
- [ ] Large data (many rows/cards, huge numbers) stays formatted and scrollable, no overflow.
- [ ] No unintended horizontal scroll at 360, 768, 1280.
- [ ] Mobile keeps the primary action reachable; nothing critical hidden behind hover.

## Verdict

Only report the UI as done when every box is checked or every exception is deliberate and justified. If you could not verify some boxes (no browser/render access), say which ones and why, rather than implying they pass.
