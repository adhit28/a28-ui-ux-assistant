# Design Foundations

Concrete starting values for a missing or inconsistent design system. Use shared roles and scales to prevent accidental drift between equivalent components.

These tables are defaults, not a whitelist. Custom scales, fluid type and spacing, content-driven dimensions, full-bleed layouts, sharp corners, multiple brand colors, and optical corrections are valid design choices. Judge them by legibility, hierarchy, cohesion, and behavior with real content.

If the project already defines tokens (Tailwind config, CSS variables, theme file, design system), use those instead. These are the defaults for greenfield work or when no system exists.

Use this as a lookup table: jump to the scale you need rather than reading end to end. Once you have committed to a set of values for a screen, you do not need to reload this file.

## Spacing Scale (4px base)

Use this 4px scale when it fits. An existing or deliberately chosen rhythm takes precedence; reuse it for equivalent roles.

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

Consistency guidance:
- Pick **one** padding value per surface type (all default cards use the same one).
- Related items share a smaller gap; unrelated groups get a perceptibly larger gap. Choose the difference for the content and density; 8 inside a group and 24 between groups is one example.
- Never mix 12 and 16 as "the same" padding on sibling elements. Choose one.

## Type Ramp

A compact, modular starting scale (~1.2–1.25 ratio). Dense tools often benefit from smaller type; editorial, brand, or accessible reading experiences may need a different ramp. Fluid type is useful when bounded to preserve reading and control layouts.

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

Consistency guidance:
- A small set of families and sizes simplifies hierarchy. Add roles only when they have a distinct purpose; the table is not a font-count limit.
- Usually make supporting labels quieter than key values, while keeping field labels, instructions, and warnings clearly readable.
- Use tabular numerals for any column of numbers meant to be compared.
- Body text line length: 60–75 characters. Constrain prose with `max-w-prose` / `max-w-[65ch]`.

## Radius Tiers

Pick shape roles that fit the product. The tiers below are one starting set; a sharp, pill-based, or expressive shape system can be equally coherent.

| Tier | px | Use |
|------|----|-----|
| sm | 6 | inputs, buttons, chips, small controls |
| md | 8–10 | cards, menus, popovers |
| lg | 12–16 | modals, large panels, media |
| full | 9999 | pills, avatars, circular icon buttons |

Consistency guidance: equivalent components share shape roles. For nested rounded surfaces, account for inset spacing so corners look concentric; do not apply a numeric comparison to unrelated elements such as a pill button inside a rectangular card.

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

- `bg` / `surface` / `surface-raised` — distinguish background, content, and elevated layers as needed
- `border` / `border-strong`
- `text` / `text-muted` / `text-subtle`
- `primary` / `primary-foreground` — the leading action role; add secondary brand or data roles when useful
- `success` / `warning` / `danger` / `info` — clear status roles, distinguishable from brand emphasis
- `focus-ring` (usually a translucent primary)

Consistency guidance:
- Keep action, brand, data, and status roles distinguishable. Multiple colors are valid; do not make warnings ambiguous or communicate state with color alone.
- Neutral surfaces suit many repeated-use tools. Immersive color, illustration, or vivid surfaces can fit a brand or consumer experience while preserving hierarchy.
- Target WCAG AA: 4.5:1 for body text, 3:1 for large text and UI boundaries.
- Every interactive element needs a visible focus ring using `focus-ring`.

## Component Sizing (control heights & padding)

Consistent control heights are the single biggest fix for "sloppy." Pick a size scale and apply it to every button, input, and select on the screen.

| Size | Height | X-padding | Font | Use |
|------|--------|-----------|------|-----|
| sm | 32px | 12px | 14 | dense toolbars, table row actions |
| md | 40px | 16px | 14–16 | default |
| lg | 48px | 20px | 16 | primary CTAs, mobile |

Consistency guidance:
- Comparable controls in a row/toolbar share a size; a leading action or secondary utility can differ deliberately.
- Inputs and their adjacent buttons must match height exactly.
- Icon-only buttons are square at the control height (32/40/48).
- Minimum touch target on mobile: 44×44px.

## Layout & Grid Defaults

- Content max-width: 1200–1280px for app shells; 640–720px for reading/forms.
- Page gutters: 16px mobile, 24px tablet, 32–48px desktop.
- A 12-column grid is one option for complex pages. Content-based tracks, intrinsic layouts, asymmetric grids, or full-bleed workspaces may fit better.
- Starting breakpoints: 640 / 768 / 1024 / 1280 / 1536. Introduce reflow where the content needs it, rather than targeting device labels alone.
- Align related content to shared axes; deliberate asymmetry and optical corrections can improve balance. Inspect the rendered relationships rather than demanding a single grid for every region.

## Density Presets

Choose one per surface up front, then keep it consistent:

- **Compact** (admin, tables, data tools): control size sm, card padding 16, row gap 8–12, body-sm text.
- **Default** (most apps): control size md, card padding 20–24, section gap 32–40, body text.
- **Spacious** (marketing, onboarding, focus flows): control size lg, generous section gaps 64–96, larger type.

Keep density consistent within an equivalent component family. Different regions may vary deliberately: a spacious orientation area can lead into a compact comparison table. The transition should communicate role rather than feel accidental.

## Minimum Bar Before Calling UI "Done"

If any of these are false, the result will read as basic or sloppy — fix before reporting:

- Repeated spacing follows shared tokens or rules; custom and fluid values serve a clear role.
- Comparable control heights in a group match; deliberate priority differences remain aligned.
- Inputs align with adjacent buttons.
- One consistent radius tier per component family.
- Color roles preserve action priority and unambiguous status.
- Type follows a coherent hierarchy; labels and values remain readable.
- Related content shares alignment axes; offsets improve the composition rather than compensate for mistakes.
- Visible focus states on all interactive elements.
- Empty / loading / error states exist for user-facing flows.
- Realistic (long, empty, huge) content does not break the layout.
