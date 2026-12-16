---
trigger: model_decision
description: Load when inserting images, diagrams, or other attachments into DEVONthink Markdown or HTML documents.
---

# DEVONthink Multimedia Rules

DEVONthink supports multimedia content, and Markdown supports Mermaid and MathJax/KaTeX rendering.

- Never embed images or other media files into Markdown or HTML as `base64` data URIs, under any circumstances.
- To include an image or attachment:
  1. Find the existing attachment group: use the group explicitly designated for attachments if provided; otherwise use the existing `Assets` or `medias` group (first letter in either case) in the same database as the target group. If none exists, stop and ask the user.
  2. Import the image or attachment into that group via the DEVONthink MCP and obtain its full `x-devonthink-item` link.
  3. Reference the attachment using that `x-devonthink-item` link in the document format being written (Markdown or HTML).
