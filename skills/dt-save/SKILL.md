---
name: dt-save
description: 在用户明确要求时，将原始参考资料（原始 PDF 或完整 HTML 网页）保存至 DEVONthink。严禁在常规调研或引用过程中自动触发。也可通过 /dt-save 调用。
---

# 原始资料归档（`/dt-save`）

通过 DEVONthink MCP 收集并归档原始 PDF 文件和完整 HTML 网页。严格遵守本插件的 DEVONthink 目标位置解析规范以及严禁创建分组或子分组的硬性约束。

## 内容规范

1. **仅**在用户明确要求保存原始资料时执行归档，且严格限定在用户要求的范围内。常规调研、阅读或引用绝不能自动触发归档。
2. PDF 必须保留为原始 PDF 文件，严禁以提取文本或摘要替代。
3. 网页默认保存为完整 HTML 并关闭正文提取：调用支持 `readability` 参数的网页抓取工具时，必须显式设置 `readability: false` 和 `format: "html"`（除非用户明确要求其他格式）。

## 执行流程

1. 从对话历史和前置调研步骤中识别待保存的 PDF 文件或网页 URL。上下文中已明确的 URL 不要反复向用户索取。
2. 按 `devonthink-target-resolution` 规则解析目标数据库（或使用用户明确指定的保存位置）。默认保存至该数据库根目录下的 `raw-resources` 分组。若无法确定唯一数据库或 `raw-resources` 分组不存在，必须停止并询问用户。
3. 按插件的 `devonthink-tagging` 规则先调用 `list_database_tags` 读取目标库已有标签，通过 DEVONthink MCP 导入原始 PDF 或抓取完整 HTML 网页并为其打标（固定包含体裁标签 `Reference`，搭配 1 至 3 个规范大小写的技术标签）。遇到 PDF 下载链接时，必须先获取真实 PDF 文件——严禁将 HTML 落地页或下载页当作 PDF 保存。保留来源 URL 以便溯源。
4. 校验已保存记录与预期资料及格式一致后，返回其 Markdown `x-devonthink-item` 链接。
