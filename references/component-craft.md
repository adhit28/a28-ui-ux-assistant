# Component Craft

Use this reference when turning UI ideas into production components, reviewing component quality, or aligning with a design system.

## Component Selection

Choose the simplest component that matches the user's mental model:

- Button: immediate command.
- Link: navigation.
- Menu: secondary or overflow commands.
- Tabs: peer views at the same level.
- Stepper: ordered progress.
- Accordion: optional detail.
- Dialog: focused interruption or confirmation.
- Drawer: contextual editing without losing the parent screen.
- Toast: temporary feedback, not critical instructions.
- Inline alert: persistent state, warning, or recovery information.

Do not use cards as the default answer to every layout problem. Cards work best for repeated objects, contained tools, and grouped summaries.

## Buttons and Actions

- Use one primary action per region.
- Put destructive actions away from routine actions and require confirmation when irreversible.
- Keep button labels specific: `Save race`, `Invite racers`, `Export CSV`.
- Use icon-only buttons only for familiar actions or compact toolbars, and provide labels/tooltips.
- Preserve button width during loading so the layout does not jump.
- Show progress inside the control when the action is local; use page/section loading for broad fetches.

## Forms

- Group fields by decision, not database schema.
- Put required and high-impact fields first.
- Use helper text for ambiguous inputs, not obvious labels.
- Show validation near the field and keep submitted values intact after errors.
- Avoid placeholder-only labels.
- Use sensible defaults, examples, masks, or previews where they reduce user effort.
- For long forms, add a sticky action footer or repeat the primary action at the end.

## Tables and Lists

- Use tables when comparison matters; use cards/lists when recognition and quick action matter.
- Align numbers and durations consistently.
- Keep identifiers, status, and primary row action visible.
- Provide sort/filter/search only when users plausibly need them.
- For mobile, convert wide tables into scannable row cards or use intentional horizontal scrolling with visible affordance.
- Represent missing values consistently, usually with `-` or muted empty text from the product system.

## Empty and Error States

Good empty states answer:

- What happened?
- Is it expected?
- What can the user do next?

Guidelines:

- Hide filters when there is no data to filter.
- Keep empty-state copy short and task-specific.
- Include a primary action only when there is a useful next step.
- Use error states with retry, contact/support, or recovery details when possible.
- Do not rely on toast-only errors for blocking failures.

## Tokens and Consistency

- Reuse theme tokens for color, spacing, typography, radius, and shadows.
- Introduce new constants only when reuse or clarity justifies them.
- Keep component variants finite and named by purpose, not visual appearance alone.
- Avoid mixing multiple radius scales, icon weights, shadow styles, or border treatments.
- Use semantic color names when possible: success, warning, danger, info, primary, muted.

## Motion and Feedback

- Keep common UI transitions short: usually 120-240ms.
- Use easing that feels responsive, not sluggish.
- Animate opacity/transform more often than layout properties.
- Respect reduced-motion settings for decorative motion.
- Provide immediate feedback for taps, saves, changes, and destructive actions.

## Accessibility Details

- Make focus states visible and consistent.
- Keep keyboard order aligned with visual order.
- Use semantic heading levels.
- Ensure dialogs trap focus and restore it on close.
- Pair visual status with text or accessible labels.
- Check touch target sizes on mobile.
- Do not hide essential actions behind hover-only interactions.

## Implementation Smell Checks

- Many one-off pixel values in a component.
- Custom controls where native or library controls would work.
- Duplicate button/card/table styles across files.
- Hardcoded colors that bypass the theme.
- Layout depends on perfect content length.
- `position: absolute` used to fix normal document flow problems.
- Multiple nested scroll containers without a strong reason.
- Text truncation without a way to inspect the full value.
