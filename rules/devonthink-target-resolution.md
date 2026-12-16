---
trigger: model_decision
description: Load when locating a target DEVONthink database, project group, or progress file for reading or writing records.
---

# DEVONthink Target Resolution

When writing or updating records in DEVONthink, determine the target location using the first source below (in order of priority) that provides a valid DEVONthink URL, and stop there:

1. A valid DEVONthink URL given directly in the user's current prompt
2. A valid target mentioned earlier in the current conversation
3. Workspace local instruction/rule files: `GEMINI.local.md`, `AGENTS.local.md`, `AGENTS.env.md`, or `.agents/rules/*.local.md`
4. Workspace shared instruction/rule files: `GEMINI.md`, `AGENTS.md`, or `.agents/rules/*.md`
5. Global Antigravity rules: `~/.gemini/config/rules/*.md` or `~/.gemini/GEMINI.md`

## Resolution Rules

- Locate records and groups directly by the UUID/identifier in the DEVONthink link through the DEVONthink MCP; do not re-search by display name.
- If a source provides a project group or item link when a database is needed (such as for `/dt-save`), resolve its parent database via the MCP and use the root `raw-resources` group of that database.
- For `/dt-progress`, accept only sources explicitly designated as the current project's progress file or project group; ignore unrelated document links.
- If no unique target can be determined, or the required group does not exist, stop and ask the user. Never create a group or silently pick a fallback location.
- If the DEVONthink MCP is unavailable or fails, stop and report the error; do not fall back to writing into a local `docs/` folder in the code repository on your own.
