# HTML Experiment & Data Report Specification

Load this reference when `/dt-doc` produces an HTML deliverable (for experiment results or when the user explicitly requests HTML).

## Requirements

1. **Purpose-built HTML**: Design the page around interactive tables, visual hierarchy, and charts to improve readability. Do not use HTML for its own sake, and do not write Markdown first and mechanically convert it.
2. **Single self-contained file**: The deliverable must be a single HTML file that opens directly in a browser without external build steps.
3. **Math rendering**: Ensure all math formulas render cleanly (for example, via standard KaTeX/MathJax auto-render configuration or clean Unicode/HTML math where offline rendering is required).
4. **No base64 media**: Follow `devonthink-multimedia` rules—import images/attachments into the DEVONthink attachment group and reference them by `x-devonthink-item` link rather than base64 data URIs.
5. **No style-verification overhead**: Do not write unit tests for generated HTML, and do not launch browser automation or Computer Use solely to visually verify HTML styling.
6. **Delivery**: Save the final HTML record to the resolved DEVONthink target group through the DEVONthink MCP and report its Markdown item link.
