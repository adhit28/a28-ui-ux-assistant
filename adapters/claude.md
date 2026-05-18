# Claude Adapter

Use the core `SKILL.md` instructions as the source of truth.

- Treat `agents/openai.yaml` as Codex/OpenAI-only metadata.
- Use Claude's available project, artifact, connector, browser, MCP, screenshot, or tool-use capabilities when configured.
- Do not assume shell, local file edits, browser automation, screenshots, or dependency installation unless the Claude environment exposes those tools.
- If `scripts/ui_audit.py` cannot run, use available rendered screenshots, DOM/context inspection, or source review and state the verification limits.
- Keep critique evidence-based: cite visible UI, screenshots, viewport behavior, interaction results, or source files.
