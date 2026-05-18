# Codex Adapter

Use the core `SKILL.md` instructions as the source of truth.

- Keep `name: a28-ui-ux-assistant` unchanged so `$a28-ui-ux-assistant` continues to work.
- Keep `agents/openai.yaml`; it is Codex/OpenAI UI metadata.
- Prefer available Codex browser, Playwright, shell, screenshot, and MCP tools for rendered UI evidence.
- Use `scripts/ui_audit.py` only when Python Playwright is available or installation is approved.
- Follow Codex sandbox and approval rules before installing dependencies or launching external tooling.
