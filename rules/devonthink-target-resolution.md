---
trigger: model_decision
description: 读写 DEVONthink 记录时，用于定位目标数据库、项目分组或进度文件。
---

# DEVONthink 目标位置解析

向 DEVONthink 写入或更新记录时，按以下优先级依次查找，取首个提供有效 DEVONthink URL 的来源作为目标位置并停止查找：

1. 用户当前提示词中直接给出的有效 DEVONthink URL
2. 当前对话此前明确提及的有效目标
3. 工作区本地指令或规则文件：`GEMINI.local.md`、`AGENTS.local.md`、`AGENTS.env.md` 或 `.agents/rules/*.local.md`
4. 工作区共享指令或规则文件：`GEMINI.md`、`AGENTS.md` 或 `.agents/rules/*.md`
5. 全局 Antigravity 规则：`~/.gemini/config/rules/*.md` 或 `~/.gemini/GEMINI.md`

## 解析规则

- 通过 DEVONthink MCP 直接按 DEVONthink 链接中的 UUID/标识符定位记录和分组，不要按显示名称重新搜索。
- 当需要目标数据库（例如 `/dt-save`），而来源提供的是项目分组或条目链接时，通过 MCP 解析其所属数据库，并使用该数据库根目录下的 `raw-resources` 分组。
- 执行 `/dt-progress` 时，仅采纳明确指定为当前项目进度文件或项目分组的来源，忽略无关文档链接。
- 若无法确定唯一目标，或所需分组不存在，必须停止并询问用户。严禁创建分组或静默选择兜底位置。
- 若 DEVONthink MCP 不可用或调用失败，必须停止并报告错误；严禁擅自回退为写入代码仓库本地的 `docs/` 目录。
