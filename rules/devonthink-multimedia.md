---
trigger: model_decision
description: 向 DEVONthink Markdown 或 HTML 文档插入图片、图表或其他附件时加载。
---

# DEVONthink 多媒体规范

DEVONthink 支持多媒体内容，Markdown 支持 Mermaid 与 MathJax/KaTeX 渲染。

- 在任何情况下都严禁将图片或其他媒体文件以 `base64` data URI 形式嵌入 Markdown 或 HTML。
- 插入图片或附件时按以下流程执行：
  1. 定位已有附件分组：若已显式指定附件分组则直接使用；否则在目标分组所属的同一数据库中查找已有的 `Assets` 或 `medias` 分组（首字母大小写不限）。若均不存在，必须停止并询问用户。
  2. 通过 DEVONthink MCP 将图片或附件导入该分组，并获取其完整的 `x-devonthink-item` 链接。
  3. 在所编写文档对应格式（Markdown 或 HTML）中，使用该 `x-devonthink-item` 链接引用附件。
