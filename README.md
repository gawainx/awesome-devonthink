# awesome-devonthink

English | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md)

This repository is an **Antigravity native plugin** and companion toolkit for DEVONthink: tiered rules, slash commands (skills), `PreToolUse` safety hooks, a leak-auditing subagent, plus DEVONthink desktop scripts and guides.

## Antigravity Plugin

### What's Included

- **Tiered Rules (`rules/`)**
  - `devonthink-knowledge.md` (`always_on`): Treat DEVONthink as a regular information source alongside source code and web resources.
  - `devonthink-groups.md` (`always_on`): Never create DEVONthink groups or subgroups; stop and ask when a required group is missing.
  - `devonthink-target-resolution.md` (`model_decision`): Resolve target DEVONthink database/group URLs in priority order only when reading/writing records.
  - `devonthink-multimedia.md` (`model_decision`): Never embed base64 media; import attachments into `Assets`/`medias` and reference by `x-devonthink-item` link.
- **Slash Commands / Skills (`skills/`)**

| Command / Skill | Purpose |
| --- | --- |
| `/dt-doc` (`dt-doc`) | Create or revise project documents (requirements, designs, dev plans, retrospectives, experiment records) in Markdown or single-file HTML |
| `/dt-research` (`dt-research`) | Conduct research, review report outlines, and write or revise research reports |
| `/dt-save` (`dt-save`) | Save original PDFs and full HTML web pages to `raw-resources` on explicit user request |
| `/dt-progress` (`dt-progress`) | Append single-line progress entries to `progress.md` after user acceptance |
| `/dt-audit-leaks` (`dt-audit-leaks`) | Audit Git history for leaked DEVONthink item URLs, diagnose hook rejections, and clean history |

- **Lifecycle Hooks (`hooks.json`, `hooks/`)**
  - `block-dt-group-create`: `PreToolUse` hard guardrail blocking `create_group_path` and `create_record(type="group")`.
  - `block-dt-url-leak`: `PreToolUse` guardrail blocking raw `x-devonthink-item://` URLs from being written into Git-tracked workspace files or `git commit`/`git tag` commands (gitignored local rule files such as `GEMINI.local.md` and `AGENTS.local.md` remain allowed).
- **Subagent (`agents/dt-leak-auditor.md`)**
  - Isolated read-only Git forensics subagent for scanning history and diagnosing `pre-push` hook rejections without polluting the main conversation.

### Installation & Updates

> Prerequisite: Configure a `devonthink` MCP server in Antigravity (`~/.gemini/config/mcp_config.json`).

**Install as an Antigravity Plugin (Recommended):**

```sh
agy plugin install https://github.com/gawainx/awesome-devonthink.git
```

**Install Skills Only (Cross-Agent via `skills` CLI):**

```sh
npx skills add https://github.com/gawainx/awesome-devonthink/tree/master/skills --global --skill '*'
```

### Configuring Your Project's Target Group

Do not commit raw `x-devonthink-item://` links to shared Git files. Put your project's DEVONthink group URL in a gitignored local rule file (such as `GEMINI.local.md` or `AGENTS.local.md`). Resolution priority:

1. A valid DEVONthink URL in the current user prompt
2. A valid target mentioned earlier in the current conversation
3. Workspace local files: `GEMINI.local.md`, `AGENTS.local.md`, `AGENTS.env.md`, or `.agents/rules/*.local.md`
4. Workspace shared files: `GEMINI.md`, `AGENTS.md`, or `.agents/rules/*.md`
5. Global Antigravity rules: `~/.gemini/config/rules/*.md` or `~/.gemini/GEMINI.md`

## Host-Side Git Hooks ([git-rules](git-rules/README.md))

Optional global Git hooks (`pre-commit`, `commit-msg`, `pre-push`, etc.) that block raw `x-devonthink-item://` URLs even for manual or non-agent Git operations. See [git-rules/README.md](git-rules/README.md).

## Appearance Customization Scripts

- [KaTeX support script](extended-scripts/katex-support/devonthink-katex.js): Load KaTeX for Markdown previews. See [Displaying Markdown Math in DEVONthink](tutorials/markdown-math.md).
