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

## Shared Components and Styles

Trace an existing equivalent to its component, styles, tokens, and interaction states. Follow the project's established styling conventions. Share the smallest unit that should stay in sync.

| What should stay in sync | What to reuse |
| --- | --- |
| A design value or theme role | An existing token, theme value, or CSS custom property. |
| Presentation or layout across elements | An existing layout primitive, scoped CSS class, utility recipe, or visual variant. Keep common declarations in one place. |
| Markup, semantics, and interaction states | The existing component or template. Pass in content and actions, and use a purpose-named variant for intentional differences. |

Reusing the same rule or component lets a single change update equivalent instances and reduces drift in spacing, styling, and states. When the current change introduces a repeated pattern and no existing implementation fits, define the smallest shared component, template, or style at the nearest common scope. Keep one-off layouts and independently changing patterns local. Prefer native controls and CSS layout where they meet the need. Add wrappers, JavaScript, or dependencies only when they serve a concrete requirement.

- **Repeated structure and behavior.** Render more customer cards, list rows, field groups, or empty states through the existing component or template. Pass each instance its own content, data, or action. A matching footer **Save** uses the existing button variant and preserves the intended form association.
- **Shared layout.** When different sections should keep the same gutters, reuse the container, spacing token, or scoped layout rule. Keep each section's content structure appropriate to its purpose.

- **Shared styling.** A **Save** action and a **View report** link can share sizing and focus styles. Use a native button and an anchor with an `href` so each retains its expected behavior.

When changing a shared component or style, check the affected uses at relevant sizes and states. Use a scoped variant when the change applies to a subset of callers and existing variants cannot express it.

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
