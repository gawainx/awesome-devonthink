#!/usr/bin/env python3
"""Antigravity PreToolUse hook: block leaking raw DEVONthink item URLs into Git files or commits."""

import json
import os
import pathlib
import re
import subprocess
import sys


ITEM_URL_RE = re.compile(
    r"x-devonthink-item://[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
    re.IGNORECASE,
)

LOCAL_RULE_BASENAMES = {
    "AGENTS.local.md",
    "AGENTS.env.md",
    "GEMINI.local.md",
    "CLAUDE.local.md",
}

GIT_WRITE_CMD_RE = re.compile(r"\bgit\s+(?:commit|tag)\b", re.IGNORECASE)

DENY_FILE_REASON = (
    "Blocked by awesome-devonthink: raw DEVONthink item URL detected in a Git-tracked "
    "workspace file. Replace it with <DEVONthink item link>, or store project target URLs "
    "only in a gitignored local rule file (such as GEMINI.local.md or AGENTS.local.md)."
)

DENY_GIT_CMD_REASON = (
    "Blocked by awesome-devonthink: raw DEVONthink item URL detected in a git commit/tag "
    "command. Replace it with <DEVONthink item link>."
)


def emit(payload: dict) -> None:
    sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")


def find_git_root(path: pathlib.Path) -> pathlib.Path | None:
    cur = path if path.is_dir() else path.parent
    for candidate in (cur, *cur.parents):
        if (candidate / ".git").exists():
            return candidate
    return None


def is_allowed_local_target(path_str: str) -> bool:
    if not path_str:
        return True
    p = pathlib.Path(os.path.expanduser(path_str))
    name = p.name

    # Always allow standard local-only rule files
    if name in LOCAL_RULE_BASENAMES or ".local." in name:
        return True

    git_root = find_git_root(p)
    if git_root is None:
        return True

    # Never block writes inside .git metadata or global config directories
    try:
        rel = p.resolve(strict=False).relative_to(git_root.resolve(strict=False))
    except ValueError:
        return True

    if rel.parts and rel.parts[0] == ".git":
        return True

    # Allow files ignored by Git
    try:
        res = subprocess.run(
            ["git", "-C", str(git_root), "check-ignore", "-q", str(rel)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=2,
            check=False,
        )
        if res.returncode == 0:
            return True
    except Exception:
        pass

    return False


def collect_texts(tool_name: str, args: dict) -> list[str]:
    texts: list[str] = []
    if tool_name == "write_file":
        content = args.get("Content")
        if isinstance(content, str):
            texts.append(content)
    elif tool_name == "edit_file":
        rep = args.get("Replacement")
        if isinstance(rep, str):
            texts.append(rep)
        edits = args.get("Edits")
        if isinstance(edits, list):
            for item in edits:
                if isinstance(item, dict) and isinstance(item.get("Replacement"), str):
                    texts.append(item["Replacement"])
    return texts


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        emit({})
        return 0

    tool_call = data.get("toolCall")
    if not isinstance(tool_call, dict):
        emit({})
        return 0

    tool_name = str(tool_call.get("name") or "").lower()
    args = tool_call.get("args")
    if not isinstance(args, dict):
        args = {}

    if tool_name in {"write_file", "edit_file"}:
        target_path = str(args.get("Path") or "")
        if not is_allowed_local_target(target_path):
            for text in collect_texts(tool_name, args):
                if ITEM_URL_RE.search(text):
                    emit({"decision": "deny", "reason": DENY_FILE_REASON})
                    return 0

    elif tool_name == "run_command":
        cmd = str(args.get("CommandLine") or "")
        if GIT_WRITE_CMD_RE.search(cmd) and ITEM_URL_RE.search(cmd):
            emit({"decision": "deny", "reason": DENY_GIT_CMD_REASON})
            return 0

    emit({})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
