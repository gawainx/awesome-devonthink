# HTML 实验与数据报告规范

当 `/dt-doc` 产出 HTML 交付物（用于实验结果记录或用户明确要求 HTML）时加载本参考文档。

## 规范要求

1. **按需设计 HTML**：围绕交互式表格、视觉层级和图表来组织页面以提升可读性。不要为了用 HTML 而用 HTML，也不要先写 Markdown 再机械转换。
2. **单文件自包含**：交付物必须是单个 HTML 文件，无需外部构建步骤即可直接在浏览器中打开。
3. **数学公式渲染**：确保所有数学公式渲染清晰（例如通过标准 KaTeX/MathJax 自动渲染配置，或在需要离线渲染时使用清晰的 Unicode/HTML 数学排版）。
4. **禁止 base64 媒体**：遵守 `devonthink-multimedia` 规则——将图片和附件导入 DEVONthink 附件分组，并通过 `x-devonthink-item` 链接引用，严禁使用 base64 data URI。
5. **不做冗余样式验证**：不要为生成的 HTML 编写单元测试，也不要仅为视觉检查 HTML 样式而启动浏览器自动化或 Computer Use。
6. **交付方式**：通过 DEVONthink MCP 将最终 HTML 记录保存至解析出的 DEVONthink 目标分组，并汇报其 Markdown 条目链接。
