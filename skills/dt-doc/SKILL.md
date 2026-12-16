---
name: dt-doc
description: >-
  Create or revise project documents in DEVONthink (requirement clarifications,
  design documents, development plans, retrospectives, or experiment result
  records). Supports Markdown and single-file HTML. Also invocable as /dt-doc.
---

# Project Document Writing (`/dt-doc`)

Create, revise, and save project documents through the DEVONthink MCP. Follow the plugin's DEVONthink rules for target resolution, multimedia handling, and the hard ban on creating groups or subgroups.

## Document Types

- **Engineering-state documents (default)**: Requirement clarifications, designs, development plans, development process records, retrospectives, and experiment result records. Faithfully record current project state, existing implementation, plans, and process facts without repeatedly confirming the type.
- **External release documents**: Do not disclose internal engineering-state details such as mock APIs or automated tests; keep only formal content intended for the audience.
- If the document type cannot be reliably determined, confirm with the user before writing.

## Format Selection

- Prefer **Markdown** for requirement clarifications, designs, development plans, handoff docs, and retrospectives.
- Use **HTML** when presenting experiment data or when explicitly requested by the user. Before writing HTML, read [html-report.md](./references/html-report.md).

## Content Rules

1. Unless explicitly requested, do not record routine development logs (such as "xx tests passed" or "added xx files, xx functions").
2. Put the date at the beginning of the document, precise to the day only (no time of day).
3. Use DEVONthink cross-references appropriately to link related records.
4. When content originates from another skill's output or a conversation summary, apply these formatting rules without altering the core content.
5. For a single requirement, keep "requirement clarification, design document, development plan" in one document by default, separated by level-2 headings (`##`).
6. Reflect user-provided information and objective project facts faithfully, without exaggeration or omitting existing implementation. Do not add unsolicited hedging or disclaimers (such as "scope of applicability", "cannot prove", or "experiment has not been run so X cannot be determined").
7. Write in the user's common language, keeping code and technical terms in English. Keep each Markdown body paragraph on a single line; break lines only for structural elements (headings, lists, tables, code blocks) and never insert hard line breaks for display width.
8. Use absolute paths when referencing files; for non-local environments, include the server IP.

## Naming Rules

1. Name the document from its subject with the matching extension, e.g., `Project Init.md` or `Experiment Results.html`.
2. Use readable titles with normal spaces; do not replace spaces with hyphens or underscores. Keep names concise.
3. Add or preserve a requirement ID prefix (`r001`, `r002`, ...) **only** when:
   - revising an existing document that already has an ID prefix,
   - the user provides a specific ID, or
   - the user explicitly asks to use requirement IDs (in which case increment from the highest ID in the target group, or start at `r001`).
   Never invent a requirement ID otherwise.

## Workflow

1. Resolve the target group using the plugin's `devonthink-target-resolution` rule. If unresolved, stop and ask the user.
2. When given only the project group, write directly into that project group. Never create or use a `docs` subgroup.
3. Write or update the record via the DEVONthink MCP. Do not add tags unless the user explicitly asks.
4. Report every written document explicitly with a Markdown link containing its `x-devonthink-item` URL, e.g., `Document written: [Prefill P1 GPU0 GEMM and Chunk Validation](<DEVONthink item link>)`. Never write silently.
