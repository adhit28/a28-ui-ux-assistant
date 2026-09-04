# Design Foundations

Concrete, copy-ready primitives. Load this whenever you write or restyle UI. Its job is to stop "too basic" and "sloppy" output by replacing ad-hoc values (`p-3` here, `14px` there, `gap-5` elsewhere) with one enforced system.

Rule of thumb: **every dimension you type should come from a scale below, not from your head.** If a value is not on a scale, it is a bug until proven otherwise.

If the project already defines tokens (Tailwind config, CSS variables, theme file, design system), use those instead. These are the defaults for greenfield work or when no system exists.

Use this as a lookup table: jump to the scale you need rather than reading end to end. Once you have committed to a set of values for a screen, you do not need to reload this file.

## Spacing Scale (4px base)

Use only these steps. Never invent in-between values.

| Token | px | Tailwind | Typical use |
|-------|----|----------|-------------|
| 0 | 0 | `0` | flush |
| 1 | 4 | `1` | icon-to-text gap, tight inline |
| 2 | 8 | `2` | inside compact controls, chip padding |
| 3 | 12 | `3` | input/button vertical padding, list row gap |
| 4 | 16 | `4` | default component padding, card padding (compact) |
| 5 | 20 | `5` | card padding (default) |
| 6 | 24 | `6` | card/panel padding (comfortable), gap between cards |
| 8 | 32 | `8` | section inner spacing |
| 10 | 40 | `10` | between distinct sections |
| 12 | 48 | `12` | page section rhythm |
| 16 | 64 | `16` | large section breaks, hero padding |
| 20 | 80 | `20` | major landing section gaps |
| 24 | 96 | `24` | hero vertical padding (desktop) |

Enforcement:
- Pick **one** padding value per surface type (all default cards use the same one).
- Related items share the smaller gap; unrelated groups get a larger gap. The jump between "related" and "unrelated" gaps should be at least 2 steps (e.g. 8 inside a group, 24 between groups).
- Never mix 12 and 16 as "the same" padding on sibling elements. Choose one.

## Type Ramp

A tight, modular scale (~1.2–1.25 ratio). Apps stay in the small-to-medium range; display sizes are for true heroes only.

| Role | Size / line-height | Weight | Notes |
|------|--------------------|--------|-------|
| Display | 48–60 / 1.05 | 600–700 | hero only |
| H1 | 30–36 / 1.15 | 600 | page title |
| H2 | 24 / 1.25 | 600 | section |
| H3 | 20 / 1.3 | 600 | subsection / card title |
| Body-lg | 18 / 1.5 | 400 | lead paragraph |
| Body | 16 / 1.5 | 400 | default text |
| Body-sm | 14 / 1.45 | 400–500 | dense UI, table cells, secondary |
| Caption | 12–13 / 1.4 | 500 | labels, metadata, badges |

Enforcement:
- Max 2 font families. Max ~6 sizes actually used on one screen.
- Labels are smaller and quieter (lower contrast / medium weight) than the value they describe.
- Use tabular numerals for any column of numbers meant to be compared.
- Body text line length: 60–75 characters. Constrain prose with `max-w-prose` / `max-w-[65ch]`.

## Radius Tiers

Pick one scale per product and stick to it.

| Tier | px | Use |
|------|----|-----|
| sm | 6 | inputs, buttons, chips, small controls |
| md | 8–10 | cards, menus, popovers |
| lg | 12–16 | modals, large panels, media |
| full | 9999 | pills, avatars, circular icon buttons |

Enforcement: a button and the card it sits in should not use conflicting radii from unrelated tiers. Nested radius should be equal or smaller than its parent, never larger.

## Elevation / Shadow Tiers

Fewer, semantic levels. Not a decorative gradient of shadows.

| Level | Use | Example |
|-------|-----|---------|
| 0 | flush surfaces, dense tools | border only, no shadow |
| 1 | resting cards | `0 1px 2px rgba(0,0,0,.06), 0 1px 3px rgba(0,0,0,.10)` |
| 2 | hover / raised | slightly larger, softer |
| 3 | popovers, dropdowns | medium |
| 4 | modals, command palettes | large, diffuse |

Enforcement: never stack border + heavy shadow + gradient + glow on one element. In dense tools prefer borders and subtle surface shifts over shadows.

## Color Roles (semantic, not raw hex everywhere)

Define these roles once, then reference them. Do not scatter raw hex values through components.

- `bg` / `surface` / `surface-raised` — three neutral luminance steps
- `border` / `border-strong`
- `text` / `text-muted` / `text-subtle`
- `primary` / `primary-foreground` (the one action accent)
- `success` / `warning` / `danger` / `info` (status only, never as brand)
- `focus-ring` (usually a translucent primary)

Enforcement:
- One primary accent. Status colors are reserved for status, never for decoration.
- Keep large areas neutral. Color earns its place by marking action, selection, or status.
- Target WCAG AA: 4.5:1 for body text, 3:1 for large text and UI boundaries.
- Every interactive element needs a visible focus ring using `focus-ring`.

## Component Sizing (control heights & padding)

Consistent control heights are the single biggest fix for "sloppy." Pick a size scale and apply it to every button, input, and select on the screen.

| Size | Height | X-padding | Font | Use |
|------|--------|-----------|------|-----|
| sm | 32px | 12px | 14 | dense toolbars, table row actions |
| md | 40px | 16px | 14–16 | default |
| lg | 48px | 20px | 16 | primary CTAs, mobile |

Enforcement:
- All controls in the same row/toolbar share the same size.
- Inputs and their adjacent buttons must match height exactly.
- Icon-only buttons are square at the control height (32/40/48).
- Minimum touch target on mobile: 44×44px.

## Layout & Grid

- Content max-width: 1200–1280px for app shells; 640–720px for reading/forms.
- Page gutters: 16px mobile, 24px tablet, 32–48px desktop.
- Use a 12-column grid for complex pages; simple flex/stack for the rest.
- Standard breakpoints: 640 / 768 / 1024 / 1280 / 1536.
- Align everything to the grid. A single element 3px off the column edge reads as "sloppy" even when nothing else is wrong.

## Density Presets

Choose one per surface up front, then keep it consistent:

- **Compact** (admin, tables, data tools): control size sm, card padding 16, row gap 8–12, body-sm text.
- **Default** (most apps): control size md, card padding 20–24, section gap 32–40, body text.
- **Spacious** (marketing, onboarding, focus flows): control size lg, generous section gaps 64–96, larger type.

Do not mix presets on the same surface. A compact table next to spacious hero padding on the same panel is the classic sloppy tell.

## Minimum Bar Before Calling UI "Done"

If any of these are false, the result will read as basic or sloppy — fix before reporting:

- All padding/margins come from the spacing scale.
- All control heights in a group match.
- Inputs align with adjacent buttons.
- One consistent radius tier per component family.
- One primary accent; status colors used only for status.
- Type uses the ramp; labels are quieter than values.
- Everything sits on the grid; no stray off-alignment.
- Visible focus states on all interactive elements.
- Empty / loading / error states exist for user-facing flows.
- Realistic (long, empty, huge) content does not break the layout.
