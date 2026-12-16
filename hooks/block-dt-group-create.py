#!/usr/bin/env python3
"""Antigravity PreToolUse hook: block creating DEVONthink groups or subgroups."""

import json
import sys


DENY_REASON = (
    "Blocked by awesome-devonthink: creating groups or subgroups in DEVONthink "
    "is forbidden under all circumstances. Stop and ask the user."
)


def emit(payload: dict) -> None:
    sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")


def is_group_creation(tool_name: str, args: dict) -> bool:
    name_lower = tool_name.lower()

    # Lazy MCP invocation via call_mcp_tool
    if name_lower == "call_mcp_tool":
        server = str(args.get("ServerName") or args.get("serverName") or "").lower()
        mcp_tool = str(args.get("ToolName") or args.get("toolName") or "").lower()
        mcp_args = args.get("Arguments") or args.get("arguments") or {}
        if not isinstance(mcp_args, dict):
            mcp_args = {}

        if "devonthink" not in server:
            return False
        if mcp_tool == "create_group_path":
            return True
        if mcp_tool == "create_record":
            record_type = str(mcp_args.get("type") or "").strip().lower()
            return record_type in {"group", "smart group", "smart_group"}
        return False

    # Direct / eager MCP tool invocation
    if "create_group_path" in name_lower:
        return True
    if "create_record" in name_lower:
        record_type = str(args.get("type") or "").strip().lower()
        return record_type in {"group", "smart group", "smart_group"}

    return False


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

    tool_name = str(tool_call.get("name") or "")
    args = tool_call.get("args")
    if not isinstance(args, dict):
        args = {}

    if is_group_creation(tool_name, args):
        emit({"decision": "deny", "reason": DENY_REASON})
    else:
        emit({})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
