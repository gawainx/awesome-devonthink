---
name: dt-progress
description: 当某项需求完成实现并获得用户明确验收后，向 DEVONthink 中项目的 progress.md 追加一行进度记录。也可通过 /dt-progress 调用。
---

# 项目进度记录（`/dt-progress`）

通过 DEVONthink MCP 将已完成且经用户明确验收的需求记录到项目专用的 `progress.md` 中。**仅**在用户明确验收工作后才追加新条目。

## 内容规范

1. `progress.md` 必须保持为单个顶级无序列表。每条列表项对应一项需求，且必须为**单段落，内部不得换行**。
2. 以连贯文本记录需求摘要和用户的关键决策。
3. 每条记录格式为 `- <requirement-id>(<8-char git hash>): <连贯正文>`，例如：
   `- r001(asbdhxfs): 初始化插件仓库；用户明确要求支持 Antigravity 原生插件`
   其中 `<8-char git hash>` 为该需求改动提交后的 `HEAD` 提交哈希前 8 位。

### 禁止事项

- 不要记录底层实现细节（例如“使用 MainActor 实现了 X”）。
- 不要记录例行日志（例如“通过了单元测试”或“用户已验收”）。
- 不要修改、重排或重写已有条目。

## 执行流程

1. 按 `devonthink-target-resolution` 规则解析项目的 `progress.md` 文件或项目分组（仅采纳明确指定的进度文件或项目分组）。若存在多个候选进度文件，停止并询问用户。
2. 若项目分组已存在但尚无 `progress.md` 记录，直接在该项目分组中创建一份空的 `progress.md` 并继续。
3. 读取 `progress.md` 最后一行以确定当前最大需求 ID 并递增（若文件为空则从 `r001` 开始）。
4. 通过 DEVONthink MCP 严格追加新条目到文件末尾。除非用户明确要求，否则不要为文件或分组添加标签。
5. 汇报已更新的 `progress.md` 记录，附上其 Markdown `x-devonthink-item` 链接。
