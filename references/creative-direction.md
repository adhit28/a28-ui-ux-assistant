# Creative Direction

Use this reference when a user gives abstract, mood-based, or taste-based direction. Convert the vibe into product-specific UI decisions and move forward.

## Default Behavior

- Infer boldly for low-risk visual direction. State assumptions briefly only when they change the design.
- Offer 2-3 distinct concepts for full redesigns, brand-defining pages, or prompts asking for options.
- Ask a clarifying question only when the audience, product purpose, or brand constraints are unknowable and materially affect the result.
- Treat mood as a constraint on usability, not permission to add decoration.

## Translation Framework

For vague direction, decide:

1. Emotional intent: what the user should feel.
2. Product goal: what the mood should help users understand, trust, compare, or complete.
3. Visual strategy: composition, density, type, color, contrast, depth, imagery, and focal point.
4. Interaction strategy: hover/focus feedback, motion, state transitions, progressive disclosure, and empty/error tone.
5. Guardrails: what would make the design generic, distracting, inaccessible, or off-brand.

## Taste Framework

Use taste as disciplined selection, not extra styling.

1. Name the desired reaction: trust, momentum, precision, calm, play, drama, craft, or warmth.
2. Calibrate the reaction to the app type and user stakes.
3. Decide whether a signature moment helps create that reaction. Quiet precision can be the whole direction; do not add a spectacle to satisfy a quota.
4. Make the signature moment product-specific: real data, object, workflow, status, domain metaphor, or meaningful imagery.
5. Suppress nearby noise so the moment has contrast.
6. Remove any effect that does not survive realistic data, mobile, loading, empty, and error states.

Good taste usually means fewer visual moves, executed more precisely. A surprising UI should feel inevitable after seeing it, not arbitrary.

## App-Type Calibration

- **Operational/admin:** quiet confidence, dense scanning, compact command surfaces, restrained accents, status clarity, exception-first hierarchy.
- **Finance/health/legal/security:** credibility, explicit labels, readable numbers, provenance, confirmations, visible risk states, conservative motion.
- **Consumer/productivity:** friendly efficiency, lighter guidance, clear progress, forgiving recovery, warm empty states, subtle delight after completion.
- **Commerce/booking:** inspectable visuals, trust signals, comparison, price/availability clarity, persistent selections, low-friction checkout.
- **AI/devtools:** source context, preview/diff, log/status visibility, reversible actions, keyboard-friendly density, precise mono/data typography.
- **Personal portfolio:** visible point of view, selected work evidence, process artifacts, expressive type/pacing, memorable project index, clear availability.
- **Company profile:** institutional credibility, capabilities, operating footprint, certifications, leadership, audited metrics, durable visual tone.
- **Creative/brand:** stronger visual voice, artful pacing, high-quality imagery, expressive type, asymmetry, memorable first viewport.
- **Games/immersive:** state-rich visuals, responsive feedback, readable controls, motion with cause, clear win/loss/progress states.
- **Education/habit:** progress, encouragement, milestones, forgiving tone, approachable visuals, continuity across sessions.

If unsure, choose the quieter interpretation for high-stakes or repeated-use apps, and the more expressive interpretation for brand, creative, entertainment, and low-risk consumer experiences.

## Anti-Sameness Check

When two outputs share the same broad site type family, identify what must differ before designing:

- **Subject:** individual person, product, institution, marketplace, place, event, or tool.
- **Proof:** case studies, UI preview, audited metrics, testimonials, certifications, inventory, outcomes, or live state.
- **Silhouette:** editorial manifesto, workbench, proof stack, product demo, map, case wall, comparison grid, timeline, or immersive media.
- **Voice:** personal, operational, institutional, persuasive, playful, technical, or cinematic.

If the silhouette ignores meaningful differences in subject, proof, or task, reconsider it. Shared structure can be appropriate; changing colors alone cannot fix a poor content model, and forced novelty cannot improve a good one.

For contrasting composition studies, reference adaptation, and deciding which visual risks to take, read [Design Judgment](design-judgment.md).

## Vibe Translations

- Premium: disciplined spacing, restrained palette, strong typography, precise copy, high-quality imagery/data, fewer but better accents.
- Cinematic: immersive composition, strong focal framing, dramatic scale contrast, rich imagery or live product visuals, smooth transitions, minimal chrome.
- Calm: lower visual noise, predictable layout, soft but legible contrast, clear grouping, gentle status language, stable motion.
- Trustworthy: explicit status, provenance, constraints, confirmations, readable data, conservative color use, clear recovery paths.
- Bold: confident scale, decisive contrast, simpler hierarchy, fewer competing elements, one strong accent or visual move.
- Playful: friendly microcopy, expressive feedback, rounded or animated details in small doses, bright accents tied to interaction.
- Futuristic: crisp geometry, high information clarity, subtle glow or depth only where meaningful, precise motion, avoid sci-fi clutter.
- Editorial: strong type hierarchy, image-led or story-led pacing, generous whitespace, composed asymmetry, purposeful section rhythm.
- Tactile: material contrast, believable elevation, pressed states, subtle texture only when supported by the product.
- Minimal: remove secondary noise, preserve affordances, sharpen hierarchy, rely on spacing and type before color.
- Weird: introduce one unexpected product-relevant detail, asymmetry, copy voice, or interaction pattern while keeping the core task obvious.
- Alive: show system state, real data, optimistic feedback, hover/pressed responses, lightweight motion, and visible progress.

## Implementation Moves

- Composition: choose one dominant region, then make supporting controls quieter and closer to their object.
- Typography: use scale, weight, and line length to express mood before adding more colors.
- Palette: pick color temperature and accent behavior; avoid turning the whole UI into one hue family.
- Imagery: prefer product, place, object, workflow, data, or generated bitmap imagery that reveals the subject.
- Motion: use short transitions that explain cause, direction, or completion; avoid ambient motion that competes with work.
- Copy: make labels and states match the desired tone without becoming vague or cute at the expense of clarity.
- States: apply the same mood to empty, loading, disabled, error, success, and permission-limited states.
- Signature detail: make one part feel unusually considered, such as an inspectable preview, rich status treatment, precise chart, elegant transition, or object-specific header.
- Domain fit: change the same mood by app type. `Premium` in an admin tool means quiet precision; `premium` in a portfolio may mean dramatic imagery and type; `premium` in healthcare means trust and calm.

## Avoid

- Literal mood-board copying without adapting to the product task.
- Decorative blobs, generic gradients, and random animations as substitutes for direction.
- Making "premium" mean low contrast, huge whitespace, or hidden controls.
- Making "playful" mean childish when the domain requires trust.
- Making every region expressive; surprise needs contrast and quiet supporting structure.
- Asking for clarification when a reasonable design interpretation can be made from context.

## Example Translations

- "Make this dashboard feel more premium but not flashy." Use tighter grid alignment, calmer surfaces, sharper data typography, one restrained accent for the decision path, and richer empty/error copy. Avoid gradients and oversized marketing-style cards.
- "Give this landing page a cinematic, high-trust feel." Lead with an inspectable product/place/result image, strong focal framing, concise credibility signals, and smooth section transitions. Keep claims specific and visible.
- "This form feels dead; make it more alive." Add responsive field feedback, progress/state indicators, contextual helper text, better success/error recovery, and subtle focus/submit motion. Do not add decoration around the form.
- "Make it playful but still credible for finance users." Keep data precise and hierarchy conservative, then add warmth through copy, small accent moments, friendly empty states, and soft interaction feedback.
