# Before/After Examples

Use this reference to translate weak UI into stronger direction. Keep examples compact and adapt the principle, not the literal design.

Each "Better" example addresses the stated problem; it is not the only valid result. Choose structure from the actual task. See [Design Judgment](design-judgment.md) for visual studies where different compositions are both useful under different constraints.

## Dashboard

Weak:

- Large welcome hero pushes work below the fold.
- Metrics have equal weight and unclear units.
- Alerts, tasks, and recent activity compete in unrelated cards.
- Primary action is one of many buttons.

Better:

- Replace hero with compact page header: title, context, primary action, key status.
- Group metrics by decision: health, workload, revenue, exceptions.
- Put urgent exceptions near the top with clear severity.
- Use a two-column layout: main work queue plus side summary/activity.
- Format values with units and comparison labels.

## Mobile Form

Weak:

- Desktop two-column form stacks into random field order.
- Save button appears only at the bottom after long scrolling.
- Errors show in a toast.
- Optional fields distract from required setup.

Better:

- Reorder fields by user decision sequence.
- Use single-column groups with section labels.
- Show inline validation and preserve values.
- Put advanced/optional fields behind disclosure.
- Use sticky bottom save/cancel when the form is long.

## Landing Hero

Weak:

- Abstract gradient background with vague headline.
- Product is not visible in first viewport.
- CTA and supporting proof are disconnected.
- Next section starts far below the fold.

Better:

- Make the product/object/offer the first visual signal.
- Use a literal, specific H1 and concise support copy.
- Place CTA near proof: rating, user count, customer logo, demo state, or result.
- Let the next section peek into the first viewport.
- Use one strong image/video/interactive preview, not decorative blobs.

## Data Table

Weak:

- Many equal columns and centered text.
- Status colors are inconsistent.
- Row actions are hidden until hover.
- Mobile simply shrinks the table.

Better:

- Prioritize identifier, status, key metric, owner/date, primary action.
- Right-align numbers and durations.
- Use consistent status chips and muted missing values.
- Keep important row actions visible or in a predictable overflow menu.
- On mobile, use row cards when reading individual records dominates. Preserve a scrollable comparison table with clear context when comparing columns is essential.

## AI Interface

Weak:

- Chat box dominates without context.
- Generated output has no sources, preview, or accept/edit workflow.
- Progress is invisible during long operations.
- Regenerate replaces useful work without warning.

Better:

- Keep input persistent but leave room for output review.
- Show source context, preview, diff, or confidence where trust matters.
- Stream progress or show staged steps.
- Provide accept, edit, regenerate, and discard as explicit actions.
- Preserve previous output when regenerating.
