---
name: dt-progress
description: >-
  Append a single-line progress entry to the project's progress.md in
  DEVONthink after a requirement has been implemented and explicitly accepted
  by the user. Also invocable as /dt-progress.
---

# Project Progress Recording (`/dt-progress`)

Record completed, user-accepted requirements in the project's dedicated `progress.md` record through the DEVONthink MCP. Add a new entry **only** after the user has explicitly accepted the work.

## Content Rules

1. `progress.md` must remain a single top-level bullet list. Each item covers one requirement in a **single paragraph with no internal line breaks**.
2. Record the requirement summary and the user's key decisions as continuous prose.
3. Format each item as `- <requirement-id>(<8-char git hash>): <continuous prose>`, e.g.:
   `- r001(asbdhxfs): Initialized the plugin repository; the user explicitly required Antigravity native plugin support`
   where `<8-char git hash>` is the `HEAD` commit hash after the requirement's changes are committed.

### Prohibited

- Do not record low-level implementation details (e.g., "implemented X using MainActor").
- Do not record routine logs (e.g., "unit tests passed" or "user accepted").
- Do not modify, reorder, or rewrite existing entries.

## Workflow

1. Resolve the project's `progress.md` file or project group using the `devonthink-target-resolution` rule (accepting only explicitly designated progress files or project groups). If multiple candidate progress files exist, stop and ask the user.
2. If the project group exists but has no `progress.md` record yet, create an empty `progress.md` directly in that project group and continue.
3. Read the last line of `progress.md` to determine the highest existing requirement ID and increment it (start at `r001` if empty).
4. Append the new entry strictly at the end of the file via the DEVONthink MCP. Do not tag files or groups unless explicitly requested.
5. Report the updated `progress.md` record using its Markdown `x-devonthink-item` link.
