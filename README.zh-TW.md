# awesome-devonthink

[English](README.md) | [简体中文](README.zh-CN.md) | 繁體中文

本儲存庫是一個 **Antigravity Native Plugin** 兼 DEVONthink 實用工具集，包含分級 Rules、自訂 Slash Commands（Skills）、`PreToolUse` 安全鉤子、專用審計 Subagent，以及 DEVONthink 桌面腳本與教學。

## Antigravity 外掛

### 包含內容

- **分級 Rules（`rules/`）**
  - `devonthink-knowledge.md`（`always_on`）：將 DEVONthink 知識庫與專案原始碼、網路資料同等視為常規資訊來源，處理需求/設計/歷史決策前先查知識庫。
  - `devonthink-groups.md`（`always_on`）：任何情況下嚴禁建立 DEVONthink 群組或子群組，缺失時立即停止並詢問使用者。
  - `devonthink-target-resolution.md`（`model_decision`）：僅在讀寫 DEVONthink 紀錄時按需載入，依優先順序解析目標資料庫或專案群組。
  - `devonthink-multimedia.md`（`model_decision`）：僅在插入圖片/附件時按需載入，禁止 base64 嵌入，統一匯入至 `Assets`/`medias` 群組並以 `x-devonthink-item` 連結引用。
- **自訂 Slash Commands / Skills（`skills/`）**

| 指令 / 技能 | 用途 |
| --- | --- |
| `/dt-doc`（`dt-doc`） | 建立或修訂專案文件（需求釐清、設計文件、開發計畫、復盤、實驗紀錄），支援 Markdown 與單檔 HTML |
| `/dt-research`（`dt-research`） | 進行調研、先審閱大綱再撰寫/修訂調研報告 |
| `/dt-save`（`dt-save`） | 僅在使用者明確要求時將 PDF 原始檔或完整 HTML 網頁儲存至 `raw-resources` |
| `/dt-progress`（`dt-progress`） | 需求經使用者驗收後，於 `progress.md` 末尾追加單行進度紀錄 |
| `/dt-audit-leaks`（`dt-audit-leaks`） | 審計 Git 歷史中的 DEVONthink 條目連結外洩、診斷 hook 拒絕並清理歷史 |

- **Lifecycle Hooks（`hooks.json`、`hooks/`）**
  - `block-dt-group-create`：`PreToolUse` 硬門禁，直接攔截 `create_group_path` 與 `type="group"` 的 `create_record` 呼叫。
  - `block-dt-url-leak`：`PreToolUse` 硬門禁，攔截寫入 Git 追蹤檔案或 `git commit`/`git tag` 指令中的裸 `x-devonthink-item://` 連結（放行 `GEMINI.local.md`、`AGENTS.local.md` 等本機規則檔與 `.gitignore` 忽略檔案）。
- **專用 Subagent（`agents/dt-leak-auditor.md`）**
  - 於獨立唯讀上下文中執行 Git 歷史掃描與 `pre-push` 拒絕排查，避免污染主對話上下文。

### 安裝與更新

> 前置條件：於 Antigravity 中已設定 `devonthink` MCP server（`~/.gemini/config/mcp_config.json`）。

**作為 Antigravity 外掛一鍵安裝（推薦）：**

```sh
agy plugin install https://github.com/gawainx/awesome-devonthink.git
```

**僅安裝 Skills（跨端 `skills` CLI 相容）：**

```sh
npx skills add https://github.com/gawainx/awesome-devonthink/tree/master/skills --global --skill '*'
```

### 設定專案目標群組

請勿將裸 `x-devonthink-item://` 連結提交至共享 Git 檔案，建議寫入受 `.gitignore` 忽略的本機規則檔（如 `GEMINI.local.md` 或 `AGENTS.local.md`）。目標解析優先順序如下：

1. 目前使用者 Prompt 中直接提供的有效 DEVONthink URL
2. 目前對話歷史中已提及的有效目標
3. 工作區本機檔案：`GEMINI.local.md`、`AGENTS.local.md`、`AGENTS.env.md` 或 `.agents/rules/*.local.md`
4. 工作區共享檔案：`GEMINI.md`、`AGENTS.md` 或 `.agents/rules/*.md`
5. 全域 Antigravity 規則：`~/.gemini/config/rules/*.md` 或 `~/.gemini/GEMINI.md`

## 宿主機 Git Hooks（[git-rules](git-rules/README.md)）

可選的全域 Git hooks（`pre-commit`、`commit-msg`、`pre-push` 等），在手動或非 Agent 的 Git 操作中同樣阻止裸 `x-devonthink-item://` 連結進入儲存庫。詳見 [git-rules/README.md](git-rules/README.md)。

## 擴充美化腳本

- [KaTeX 支援腳本](extended-scripts/katex-support/devonthink-katex.js)：為 Markdown 預覽載入 KaTeX。使用教學請參考 [在 DEVONthink 中顯示 Markdown 數學公式](tutorials/markdown-math.zh-CN.md)（簡體中文）。
