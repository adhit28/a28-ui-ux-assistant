# AI Interface Playbook

Use for chat, generation, review, copilots, assistants, prompt builders, and AI-assisted workflows.

## Priorities

- Make input easy, but make output review trustworthy.
- Preserve context and user control.
- Show progress for long-running work.
- Provide clear accept/edit/discard paths.

## Structure

- Persistent input or clear creation affordance.
- Context/source panel when trust matters.
- Output preview with actions close to the result.
- History or previous versions when regeneration can lose work.

## Common Fixes

- Add examples only for first-run help; remove clutter once work begins.
- Stream or stage progress instead of showing a vague spinner.
- Show sources, diffs, previews, or affected files when possible.
- Keep regenerate separate from accept/apply.
- Make user intent editable before execution.

## Quality Checks

- Does the user understand what the AI will do before it runs?
- Can they inspect and modify the result before accepting?
- Is failure recoverable without losing prompt/context?
- Is generated content visually separated from controls and metadata?
