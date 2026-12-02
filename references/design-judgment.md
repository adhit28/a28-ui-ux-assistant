# Design Judgment

Use when choosing a substantial new frontend composition, interpreting visual references, or revising a result that feels generic. A focused bug fix can keep the existing design. This reference teaches selection and adaptation; it does not prescribe a layout or aesthetic.

## Turn Context Into Design Decisions

Begin with the actual content and task, then form a brief design hypothesis:

- What must users notice, understand, compare, or manipulate first?
- What information changes their next action, and what can wait?
- How do use frequency, uncertainty, brand, device, and content shape affect density and expression?
- What composition and visual language support those needs? What is the main tradeoff?

For example: "Dispatchers scan exceptions repeatedly, so lead with a compact priority queue and persistent detail. This favors speed over geographic overview." The same domain could justify a map-first canvas if route proximity drives assignment. Category names alone do not choose the design.

For an ambiguous redesign, compare genuinely different compositions before committing: changing the information priority, work area, or navigation is more useful than changing a card's color. Keep this lightweight; implement the chosen direction, not a collection of alternatives the user did not request.

Before building a substantial new screen, replace the product name in the sketch with one from a different domain. If the sketch still serves that different product unchanged, improve one decision tied to this brief: feature the object users work with, surface the data they compare, or put the next decision in the area they already scan. With real content in place, retain dividers, labels, numbering, and motion where they show grouping, order, or a change of state. [Anthropic frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md)

## Read a Reference for Its Reasoning

Use the user's references first when provided. Seek additional references only when they resolve a specific uncertainty; browsing inspiration is not required for every task. Prefer relevant rendered products and complete flows over isolated beauty shots when evaluating usability.

For an inspected reference, identify:

| Extract | Ask | Adapt |
| --- | --- | --- |
| Attention | What attracts the eye, and what makes it dominant? | Use emphasis on this product's priority, not the reference's hero. |
| Relationships | What is grouped, aligned, separated, or persistent? | Keep useful relationships while changing arrangement and dimensions. |
| Density and rhythm | Why are some regions compact and others spacious? | Match scanning, reading, comparison, and brand pacing. |
| Visual language | How do type, color, imagery, shape, and motion support the subject? | Establish coherent roles using available assets and the project's system. |
| Behavior | What happens on resize, selection, failure, or long content? | Verify behavior directly; a screenshot cannot establish it. |

Separate observation from inference. Record a source and capture context for real examples. Do not claim an untested screen improves conversion or usability because it looks polished.

Keep the principle that transfers and discard assumptions that do not. A luxury campaign's pacing may help an editorial product page while its full-screen navigation would harm a repeated-use workbench. Reconcile influences through a common direction instead of copying several layouts into one page.

## Contrasting Visual Studies

Inspect [the visual studies](visuals/design-choices.png) with an image tool when composition guidance would help. These are original schematic examples, not screenshots of real products or evidence of user testing. Their dimensions, colors, copy, and component placement are illustrative; do not reproduce them as a default.

### Dispatch: Queue First or Map First

**Queue first** emphasizes urgent records, comparable fields, and persistent detail. It fits repeated triage when priority, deadlines, and ownership determine the next action. Its risk is hiding geographic relationships.

**Map first** makes proximity, coverage, and routes the main work area, with a compact exception list and contextual controls. It fits assignment based on location. Its risk is weaker precise comparison and reliance on an accurate, accessible spatial view.

Both can be well designed. Choose from the decision users make most often; a map is not automatically more premium than a table.

On mobile, the queue might become list then detail while retaining filters and back context. A map might keep one selected job and a reachable bottom sheet, with a list alternative for access and precision. Do not shrink all desktop regions into a stack without choosing what remains primary.

### Commerce: Editorial Story or Comparison First

**Editorial story** gives one object a large visual field, expressive type, and a compact purchase area. It fits a considered purchase where material, craft, and imagery answer uncertainty. Its risk is pushing options and practical details too far away.

**Comparison first** gives a range of products comparable media, specifications, price, and filtering. It fits buyers choosing among alternatives. Its risk is making a distinctive product feel anonymous or overwhelming buyers with fields.

Both preserve clear product identity, purchase conditions, and a next step. Their density, typography, palette, and pacing can differ substantially.

On mobile, an editorial page can pace media and purchase details in sequence. A comparison view should preserve selected criteria and comparable values; choose a list, cards, or an explicitly scrollable table according to the comparison task.

## Keep Creativity Productive

The fixed requirements are usable task paths, accessible controls, readable content, honest states, resilient layout, and coherent repeated components. Explore composition, typography, palette, media, shape, density, and motion within those requirements.

- Use expressive color, asymmetric grids, custom type scales, fluid dimensions, or unconventional navigation when they support the direction and remain usable.
- A quiet conventional screen is a valid outcome. Distinctiveness can come from precise content and interactions rather than a visual spectacle.
- Break a default for a reason connected to the user, content, or brand. Routine choices need no approval ceremony or exhaustive written justification.
- Treat screenshots, sample tokens, and playbooks as evidence or hypotheses, not universal rules. A reference's success conditions may not hold here.

## Refine From the Rendered Result

Inspect the whole viewport before polishing individual components. Check whether the intended focal point wins, related information reads as a group, density fits the task, and the content has a deliberate scan path. If not, change priority, proportions, or arrangement before adding effects.

Choose the most consequential weakness visible in the result, make a targeted revision, then compare at the same viewport and content. Verify mobile behavior and relevant long, empty, loading, and failure states. Change typography, assets, or material treatment when those are the actual weakness; structural change is not always necessary.

Stop when the task, visual direction, and consistency/state checks hold. Do not keep adding novelty or polishing unrelated regions to satisfy an abstract idea of premium. Report observed improvements and verification limits without claiming a checklist guarantees good design.
