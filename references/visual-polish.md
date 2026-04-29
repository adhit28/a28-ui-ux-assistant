# Visual Polish

Use this reference for color balance, typography, visual hierarchy, premium feel, and memorable presentation.

## What Creates Wow

Wow comes from clarity plus craft, not decoration. Prioritize:

- Immediate recognition of the product/task
- A confident focal point
- Strong alignment and rhythm
- Deliberate contrast between primary and secondary content
- High-quality imagery, charts, data presentation, or interactive feedback
- Microcopy that feels precise and helpful
- Complete states and smooth transitions that never hide information

## Color Balance

Build the palette in layers:

1. Neutral background and surfaces
2. Text hierarchy and dividers
3. Brand/accent color
4. Status colors
5. Optional highlight or data colors

Guidelines:

- Keep large areas neutral unless the brand or experience requires color immersion.
- Use accent color for the action path, selected state, focus ring, or hero signal.
- Do not make every card colorful. Use color sparingly so it means something.
- Avoid one-note palettes dominated by a single hue family.
- For dark UI, vary surfaces by luminance as well as borders; avoid pure black with neon accents everywhere.
- For light UI, avoid low-contrast gray text and faint dividers.

## Typography

- Use no more than 2 type families unless a brand system requires more.
- Use size, weight, and spacing to create hierarchy before adding more colors.
- Avoid hero-scale type inside compact panels, tables, cards, and sidebars.
- Keep labels shorter and quieter than values.
- Make numbers easy to compare with tabular numerals when available.
- Avoid negative letter spacing and viewport-based font scaling.

## Depth and Surfaces

- Use shadows for elevation only when an element truly floats above the page.
- Prefer borders or subtle surface shifts for dense tools.
- Keep radius consistent; 6-8px works well for practical UI unless the product has a defined style.
- Avoid stacking multiple borders, shadows, gradients, and glows on the same component.
- Make active/selected states stronger than hover states.

## Imagery and Assets

- Use real product, place, object, gameplay, or workflow imagery when inspection matters.
- Avoid dark, blurred, overly cropped, generic stock-like imagery for primary content.
- If generating imagery, specify subject, composition, lighting, aspect ratio, and whether text must be avoided.
- Do not use decorative blobs/orbs as a substitute for meaningful visuals.

## High-Quality Detail Pass

Check:

- Every edge aligns with a grid or intentional offset.
- Icon sizes match neighboring text and controls.
- Button labels are action verbs, not vague nouns.
- Empty states are useful without being verbose.
- Important values have units and clear formatting.
- Error colors are visible but not visually louder than primary actions unless blocking.
- Animations are short, purposeful, and disabled or reduced when appropriate.

## Premium Feel Without Overdesign

Use these upgrades when a screen feels correct but ordinary:

- Replace generic headings with object-specific titles, statuses, or live values.
- Add a concise contextual summary near the top so users understand the current state.
- Improve data formatting: units, separators, relative dates, labels, and value emphasis.
- Introduce a restrained accent surface for the most important region only.
- Use one memorable product-specific visual detail, not many generic decorative effects.
- Refine microcopy in empty/error/success states so it sounds like the product, not a template.
- Make interaction feedback feel immediate: pressed states, optimistic updates, smooth but short transitions.

## Color Failure Modes

- Too many saturated colors: restrict saturated color to action, selection, or meaningful status.
- Weak contrast: darken text, strengthen dividers, or simplify the background.
- Status confusion: avoid using the same hue for brand action and warnings/errors.
- Monochrome fatigue: add neutral contrast, material contrast, or a secondary accent in small doses.
- Dark UI glare: avoid large pure-white text blocks and high-chroma borders everywhere.
- Light UI flatness: add hierarchy with surface contrast, typography, and subtle borders before shadows.

## Template Inspiration Categories

Adapt patterns from strong references without copying visuals directly:

- Stripe: clarity, restrained gradients, hierarchy, documentation quality
- Linear: dense app UI, shortcuts, command-oriented workflows, subdued dark surfaces
- Vercel: clean developer-product composition, strong whitespace, sharp typography
- Notion: approachable productivity flows and progressive disclosure
- Apple product pages: dramatic product focus, disciplined spacing, premium imagery
- Airbnb: trust-building marketplace flows and polished cards
- Figma: collaborative tool patterns, panels, canvas, inspectable controls
- Shopify admin: practical commerce dashboards, forms, and stateful workflows
- GitHub: dense developer workflows, tables, review states, strong information architecture
- Duolingo: playful progress feedback and habit-forming interaction

## Reference Translation Prompts

When using inspiration, ask:

- What is the reference doing with hierarchy?
- How does it create trust or excitement?
- Which parts are brand-specific and should not be copied?
- What would break if real product data replaced the perfect template content?
- How can the same principle be expressed using the current app's components and tokens?
