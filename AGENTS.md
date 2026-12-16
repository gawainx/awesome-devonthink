# AGENTS.md

## Directory Structure

- `plugin.json` is the Antigravity native plugin manifest
- `rules/` contains Antigravity native rules (`*.md` with YAML `trigger` frontmatter)
- `skills/` contains Antigravity skills / slash commands (`<name>/SKILL.md`), also compatible with `npx skills add`
- `hooks.json` and `hooks/` contain Antigravity `PreToolUse` lifecycle hooks for group-creation blocking and URL leak prevention
- `agents/` contains specialized Antigravity subagents
- `toolbar-scripts/` contains AppleScript scripts for the DEVONthink toolbar
- `git-rules/` contains host-side Git hooks for blocking leaked DEVONthink item URLs

## Development Principles

- The repository root must remain a valid Antigravity native plugin (`plugin.json`, `rules/*.md`, `skills/*/SKILL.md`, `hooks.json`, `agents/*.md`)
- Skills under `skills/` must also remain installable via `npx skills add`
- Keep `rules/*.md` minimal and properly scoped (`always_on` only for tiny universal invariants; `model_decision` for conditional protocols)
- Skills and rules must never instruct agents to create any group or subgroup in DEVONthink; when a required group is missing, the agent must stop and ask the user

## Version Management

This repository uses the standard `vx.y.z` version format, e.g. `v1.0.0`. When the user asks for a release, base the new version on the existing version tags. By default it is a major update, e.g. `v0.1.0` to `v0.2.0`. If the user says it is a bugfix, it is a patch update, i.e. `v0.1.0` to `v0.1.1`. First make sure everything in the working tree is committed, then create the tag and push it to the remote.

The initial version of this repository is `v1.0.0`.
