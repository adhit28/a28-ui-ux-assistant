# Visual Polish

Use this reference for color balance, typography, visual hierarchy, premium feel, and memorable presentation.

## What Creates Premium Feel

Premium feel comes from clarity plus craft, not decoration. Prioritize:

- Immediate recognition of the product/task
- A confident focal point
- Strong alignment and rhythm
- Deliberate contrast between primary and secondary content
- High-quality imagery, charts, data presentation, or interactive feedback
- Microcopy that feels precise and helpful
- Complete states and smooth transitions that never hide information

## Artistic Taste

Use art direction to make the interface feel considered and memorable.

- Use a signature moment when it benefits the direction; quiet precision can carry the design without a conspicuous flourish.
- Tie the memorable detail to product meaning: object preview, live state, data shape, user progress, domain material, or completion feedback.
- Use contrast intentionally: quiet chrome around expressive content, calm surfaces around vivid data, precise type around rich imagery.
- Make asymmetry feel composed by balancing visual weight, not by randomly offsetting sections.
- Use texture, glass, gradients, blur, illustration, or motion only when they reinforce brand or comprehension.
- Let negative space frame important content. Do not fill quiet areas just because they are empty.
- Keep the final result inspectable: users should understand the product faster because of the art direction.

## Aesthetic Calibration

Make the interface look designed, not merely styled.

- Start with a neutral, durable base. Add accent color only where it guides action, selection, status, or brand recognition.
- Use contrast in four layers: scale, weight, spacing, and color. Avoid relying on color alone to create hierarchy.
- Test hierarchy mentally in grayscale. If priority disappears without accent colors, strengthen size, position, grouping, weight, or spacing.
- Keep type scales tight in apps and tools. Large display type belongs in true heroes, product showcases, and major empty states.
- Choose one memorable detail that fits the product: a data visualization, object preview, command surface, rich state badge, domain-specific iconography, or contextual imagery.
- Avoid visual novelty that cannot survive realistic data, localization, dark/light themes, or mobile.
- Prefer crisp, inspectable imagery and product-specific visuals over abstract gradients, blurred backgrounds, and generic stock-like decoration.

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
- Tune tracking for the chosen typeface and role. Bounded fluid type such as `clamp()` can support responsive composition; check readability, wrapping, and zoom rather than banning viewport units.
- In dense UI, default to smaller line-height and clearer grouping instead of oversized text.
- Keep task labels and operational headings clear and object-specific. Expressive editorial or brand headings are valid when nearby copy or imagery makes the subject understandable.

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
- The first viewport has one dominant signal, one clear action path, and no equal-weight decorative competition.

## Premium Feel Without Overdesign

Use these upgrades when a screen feels correct but ordinary:

- Replace generic headings with object-specific titles, statuses, or live values.
- Add a concise contextual summary near the top so users understand the current state.
- Improve data formatting: units, separators, relative dates, labels, and value emphasis.
- Introduce a restrained accent surface for the most important region only.
- Use one memorable product-specific visual detail, not many generic decorative effects.
- Refine microcopy in empty/error/success states so it sounds like the product, not a template.
- Make interaction feedback feel immediate: pressed states, optimistic updates, smooth but short transitions.
- Replace a generic top region with a composed product signal: current object, live state, key visualization, primary artifact, or high-quality subject image.
- Add a small moment of craft to the highest-value interaction: selection, save, publish, compare, inspect, generate, book, or complete.

## Anti-Generic Pass

Run this pass before finalizing any polished UI:

- Remove decorative blobs, generic glows, random gradients, and repeated colorful cards unless they have a product-specific job.
- Replace filler copy with real labels, realistic counts, domain terms, or concise status language.
- Replace vague icons with familiar library icons plus labels/tooltips where needed.
- Reduce competing accents until the primary action and selected/current state are visually dominant.
- Check whether the screen could belong to any product. If yes, add specificity through content structure, data formatting, workflow affordances, and meaningful assets rather than louder styling.
- Check whether the signature moment competes with usability. If yes, simplify it until the task becomes clearer.

## Color Failure Modes

- Too many saturated colors: restrict saturated color to action, selection, or meaningful status.
- Weak contrast: darken text, strengthen dividers, or simplify the background.
- Status confusion: avoid using the same hue for brand action and warnings/errors.
- Monochrome fatigue: add neutral contrast, material contrast, or a secondary accent in small doses.
- Dark UI glare: avoid large pure-white text blocks and high-chroma borders everywhere.
- Light UI flatness: add hierarchy with surface contrast, typography, and subtle borders before shadows.
