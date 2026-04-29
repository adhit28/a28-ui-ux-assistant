# Forms Playbook

Use for create/edit flows, onboarding, setup, checkout, settings, and admin forms.

## Priorities

- Reduce decisions per screen.
- Preserve user input.
- Make validation recovery clear.
- Keep save/cancel reachable.

## Structure

- Start with identity and required setup.
- Group related fields under clear section headings.
- Put advanced or rare fields behind disclosure.
- Use previews when configuration changes visible output.
- Use sticky actions for long forms.

## Common Fixes

- Reorder fields by user intent instead of backend schema.
- Replace placeholder-only labels with persistent labels.
- Convert vague errors into specific field-level messages.
- Add helper text only where ambiguity exists.
- Split long forms when sequencing matters.

## Quality Checks

- Can the user submit successfully without reading instructions?
- Does failed submit preserve input and focus the first issue?
- Are optional fields clearly optional?
- Does mobile avoid cramped two-column remnants?
