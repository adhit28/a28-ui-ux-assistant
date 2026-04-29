# Interaction QA

Use this reference when reviewing user flow, broken interactions, forms, states, accessibility, and frontend behavior.

## Flow Review

Trace the path as a user:

1. Entry: where does the user land and what context is preserved?
2. Decision: what choice must they make next?
3. Action: what control performs the primary task?
4. Feedback: how do they know it worked, failed, or is still running?
5. Recovery: what can they do after an error or cancellation?
6. Continuation: what is the next best action?

If any step requires guessing, improve labels, hierarchy, placement, state feedback, or navigation.

## Required States

Cover states that are likely for the component or flow:

- Loading, skeleton, and slow network
- Empty data and filtered-empty data
- Error and retry
- Validation errors near the field
- Disabled controls with understandable reasons
- Permission, plan, or role restrictions
- Saving, optimistic update, and rollback
- Success confirmation
- Long content and truncated content
- Offline or queued actions for offline-capable apps

## Forms

- Group fields by user intent, not backend schema order.
- Put required decisions before optional details.
- Use field labels that remain visible while typing.
- Provide helper text only where it removes ambiguity.
- Keep validation specific and actionable.
- Preserve user input after failed submit.
- Make submit disabled only when the user understands why, or show errors on submit.
- For long forms, keep save/cancel available near the end or in a sticky footer.

## Navigation

- Preserve context when moving between list, detail, edit, and create flows.
- Keep back behavior predictable.
- Avoid sending users to a dead end after completion.
- Use breadcrumbs only when hierarchy is real and useful.
- Use tabs for peer views; use steppers for ordered tasks; use accordions for optional detail.

## Accessibility and Keyboard

- Use native buttons, links, inputs, and selects when possible.
- Ensure visible focus states.
- Ensure controls are reachable and usable by keyboard.
- Pair icon-only controls with accessible labels and visual tooltips when helpful.
- Do not use color alone to communicate status.
- Check contrast for text, placeholder text, disabled text, icons, and focus rings.
- Respect reduced-motion preferences for nonessential animation.

## Broken Interaction Symptoms

- Button clicks have no visible response.
- Loading disables the wrong controls or traps the user.
- Menus open off-screen or behind overlays.
- Modals cannot be closed predictably.
- Click targets are too small on mobile.
- Keyboard focus moves behind dialogs or lost after closing them.
- Toast messages replace necessary inline feedback.
- Disabled actions give no reason when the user expects access.
- Hover-only controls hide essential actions on touch devices.

## Verification Methods

When possible:

- Run the app locally if needed and permitted by the project instructions.
- Use browser automation or screenshots for visual verification.
- Test at mobile and desktop viewport sizes.
- Click the primary flow manually or with automation.
- Inspect console errors for broken components or missing assets.
- Use realistic long strings, empty data, and edge-case counts.

## Microinteraction Checklist

Check the small moments users feel directly:

- Tap/click response is immediate.
- Hover states do not shift layout.
- Focus state is visible and not clipped.
- Loading state preserves context and prevents duplicate destructive actions.
- Save success confirms what changed.
- Undo/cancel is available when mistakes are likely.
- Menus and popovers align to their trigger and stay inside the viewport.
- Drag, reorder, or direct manipulation has clear before/after feedback.
- Animations explain direction or cause, especially for drawers, sheets, and list changes.

## Review Output Format

When asked to review UI/UX, lead with concrete findings:

- **Severity:** blocker, high, medium, low.
- **Location:** page/component/viewport/state.
- **Issue:** what is broken or weak.
- **Impact:** why users will struggle or why the design feels less polished.
- **Fix:** specific change to make.

Avoid vague feedback like "make it cleaner" unless paired with exact spacing, hierarchy, grouping, or component changes.
