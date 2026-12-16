# awesome-devonthink

[English](README.md) | 简体中文 | [繁體中文](README.zh-TW.md)

本仓库是一个 **Antigravity Native Plugin** 兼 DEVONthink 实用工具集，包含分级 Rules、自定义 Slash Commands（Skills）、`PreToolUse` 安全钩子、专用审计 Subagent，以及 DEVONthink 桌面脚本与教程。

## Antigravity 插件

### 包含内容

- **分级 Rules（`rules/`）**
  - `devonthink-knowledge.md`（`always_on`）：将 DEVONthink 知识库与项目源码、网络资料同等视为常规信息源，做需求/设计/历史决策前先查知识库。
  - `devonthink-groups.md`（`always_on`）：任何情况下严禁创建 DEVONthink 分组或子分组，缺失时立即停止并询问用户。
  - `devonthink-target-resolution.md`（`model_decision`）：仅在读写 DEVONthink 记录时按需加载，按优先级解析目标数据库或项目组。
  - `devonthink-multimedia.md`（`model_decision`）：仅在插入图片/附件时按需加载，禁止 base64 嵌入，统一导入到 `Assets`/`medias` 分组并用 `x-devonthink-item` 链接引用。
- **自定义 Slash Commands / Skills（`skills/`）**

| 命令 / 技能 | 用途 |
| --- | --- |
| `/dt-doc`（`dt-doc`） | 创建或修订项目文档（需求澄清、设计文档、开发计划、复盘、实验记录），支持 Markdown 与单文件 HTML |
| `/dt-research`（`dt-research`） | 开展调研、先审大纲再撰写/修订研究报告 |
| `/dt-save`（`dt-save`） | 仅在用户明确要求时将 PDF 原件或完整 HTML 网页保存到 `raw-resources` |
| `/dt-progress`（`dt-progress`） | 需求经用户验收后，向 `progress.md` 末尾追加单行进度记录 |
| `/dt-audit-leaks`（`dt-audit-leaks`） | 审计 Git 历史中的 DEVONthink 条目链接泄漏、诊断 hook 拒绝并清理历史 |

- **Lifecycle Hooks（`hooks.json`、`hooks/`）**
  - `block-dt-group-create`：`PreToolUse` 硬门禁，直接拦截 `create_group_path` 以及 `type="group"` 的 `create_record` 调用。
  - `block-dt-url-leak`：`PreToolUse` 硬门禁，拦截向 Git 跟踪文件或 `git commit`/`git tag` 命令写入裸 `x-devonthink-item://` 链接（放行 `GEMINI.local.md`、`AGENTS.local.md` 等本地规则文件及 `.gitignore` 忽略的文件）。
- **专用 Subagent（`agents/dt-leak-auditor.md`）**
  - 在独立只读上下文中执行 Git 历史扫描与 `pre-push` 拒绝排查，避免污染主会话上下文。

### 安装与更新

> 前置条件：在 Antigravity 中已配置 `devonthink` MCP server（`~/.gemini/config/mcp_config.json`）。

**作为 Antigravity 插件一键安装（推荐）：**

```sh
agy plugin install https://github.com/gawainx/awesome-devonthink.git
```

**仅安装 Skills（跨端 `skills` CLI 兼容）：**

```sh
npx skills add https://github.com/gawainx/awesome-devonthink/tree/master/skills --global --skill '*'
```

### 配置项目目标分组

不要把裸 `x-devonthink-item://` 链接提交进共享 Git 文件，建议写入被 `.gitignore` 忽略的本地规则文件（如 `GEMINI.local.md` 或 `AGENTS.local.md`）。目标解析优先级如下：

1. 当前用户 Prompt 中直接给出的有效 DEVONthink URL
2. 当前对话历史中已提及的有效目标
3. 工作区本地文件：`GEMINI.local.md`、`AGENTS.local.md`、`AGENTS.env.md` 或 `.agents/rules/*.local.md`
4. 工作区共享文件：`GEMINI.md`、`AGENTS.md` 或 `.agents/rules/*.md`
5. 全局 Antigravity 规则：`~/.gemini/config/rules/*.md` 或 `~/.gemini/GEMINI.md`

## 宿主机 Git Hooks（[git-rules](git-rules/README.md)）

可选的全局 Git hooks（`pre-commit`、`commit-msg`、`pre-push` 等），在手工或非 Agent 的 Git 操作中同样阻止裸 `x-devonthink-item://` 链接进入仓库。详见 [git-rules/README.md](git-rules/README.md)。

## 扩展美化脚本

- [KaTeX 支持脚本](extended-scripts/katex-support/devonthink-katex.js)：为 Markdown 预览加载 KaTeX。使用教程参考 [在 DEVONthink 中显示 Markdown 数学公式](tutorials/markdown-math.zh-CN.md)。
