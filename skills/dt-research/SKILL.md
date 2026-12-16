---
name: dt-research
description: >-
  Conduct research, review an outline with the user, and write or revise
  research and analysis reports saved in DEVONthink. Also invocable as
  /dt-research.
---

# Research Report (`/dt-research`)

Write, revise, and save research documents and analysis reports through the DEVONthink MCP. Follow the plugin's DEVONthink rules for target resolution, multimedia handling, and the hard ban on creating groups or subgroups.

## Content Rules

1. Faithfully present the research findings and cite research sources accurately.
2. Do not use marketing or filler phrases such as "one-sentence summary" or "building a mental map". The report informs the user's decisions—do not decide on the user's behalf.
3. Draw conclusions strictly from the available evidence without unsolicited hedging or disclaimers (e.g., "the available information focuses on version X and does not prove conclusion Y for all scenarios").
4. Do not dump raw experiment data. Without explicit user consent, never include information about the user's local environment, absolute paths, or source directory layout.
5. Deliver in **Markdown** by default unless the user specifies another format.
6. Use level-2 headings (`##`) to separate distinct aspects of the report.
7. Cross-reference relevant existing records in DEVONthink appropriately.
8. If the user asks to archive original source materials (PDFs or full web pages), use `/dt-save` (`dt-save`).

## Workflow

1. Research thoroughly across the web, codebase, and existing DEVONthink records, and hold any necessary discussion with the user.
2. Draft the report outline and ask the user to review it before writing the full report.
3. Incorporate the user's feedback, perform any supplementary research, and resolve the write target using the `devonthink-target-resolution` rule.
4. Before writing, check whether a matching research report already exists in the target group. If so, read it, compare differences, and confirm whether to modify or append (skip confirmation if the user already specified).
5. Write the report via the DEVONthink MCP. You may add 2 to 3 tags, preferring existing DEVONthink tags (never use project internals such as requirement IDs as tags).
6. Report the saved document location with its Markdown `x-devonthink-item` link.
