---
name: dt-save
description: >-
  Save raw source materials (original PDFs or full HTML web pages) to
  DEVONthink when explicitly requested by the user. Never trigger automatically
  during routine research or citation. Also invocable as /dt-save.
---

# Raw Source Capture (`/dt-save`)

Collect and archive original PDF files and complete HTML web pages through the DEVONthink MCP. Follow the plugin's DEVONthink rules for target resolution and the hard ban on creating groups or subgroups.

## Content Rules

1. Capture **only** when the user explicitly asks to save raw materials, limited strictly to the requested scope. Routine research, reading, or citation must never trigger archiving.
2. Keep PDFs as original PDF files; never substitute extracted text or a summary.
3. Save web pages as full HTML by default with content extraction disabled: when calling a web capture tool that supports `readability`, explicitly set `readability: false` and `format: "html"` (unless the user explicitly requests another format).

## Workflow

1. Identify the PDF files or web page URLs to save from the conversation history and prior research steps. Do not repeatedly ask the user for URLs already established in context.
2. Resolve the target database via the `devonthink-target-resolution` rule (or use an explicitly specified save location). By default, save into the `raw-resources` group at the root of that database. If no unique database can be determined or `raw-resources` does not exist, stop and ask the user.
3. Import the original PDF or capture the full HTML page via the DEVONthink MCP. For a PDF download link, fetch the actual PDF file first—never save an HTML landing/download page as the PDF. Preserve the source URL for traceability.
4. Verify that the saved record matches the intended material and format, then return its Markdown `x-devonthink-item` link.
