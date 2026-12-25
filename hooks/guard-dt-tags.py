#!/usr/bin/env python3
"""Antigravity PostToolUse + PreToolUse hook: enforce DEVONthink read-before-write tagging policy."""

from __future__ import annotations

import json
import os
import pathlib
import re
import sys
from typing import Any


DEFAULT_POLICY: dict[str, Any] = {
    "require_list_before_write": True,
    "genre_tags": [
        "Design",
        "Plan",
        "Research",
        "Postmortem",
        "Experiment",
        "Handover",
        "Reference",
    ],
    "min_tags_on_create": 2,
    "max_tags": 5,
    "max_tag_length": 32,
    "document_types": [
        "markdown",
        "html",
        "rtf",
        "rtfd",
        "text",
        "formatted_note",
    ],
    "exempt_record_names": [
        "progress.md",
    ],
    "allowed_lowercase_tags": [],
    "canonical_casing": {
        # Genre tags
        "design": "Design",
        "plan": "Plan",
        "research": "Research",
        "postmortem": "Postmortem",
        "experiment": "Experiment",
        "handover": "Handover",
        "reference": "Reference",
        # Common models, frameworks, hardware, and technical topics
        "vllm": "vLLM",
        "vllm-omni": "vLLM-Omni",
        "vllmomni": "vLLM-Omni",
        "sglang": "SGLang",
        "deepseek": "DeepSeek",
        "qwen": "Qwen",
        "kimi": "Kimi",
        "nvidia": "NVIDIA",
        "ascend": "Ascend",
        "kubernetes": "Kubernetes",
        "envoy": "Envoy",
        "flashqla": "FlashQLA",
        "indextts": "IndexTTS",
        "index-tts": "IndexTTS",
        "llm": "LLM",
        "vlm": "VLM",
        "moe": "MoE",
        "gpu": "GPU",
        "mfu": "MFU",
        "tts": "TTS",
        "lora": "LoRA",
        "gdn": "GDN",
        "kda": "KDA",
        "nim": "NIM",
        "maas": "MaaS",
        "h100": "H100",
        "cnai": "CNAI",
        "kv-cache": "KV-Cache",
        "kvcache": "KV-Cache",
        "beam-search": "Beam-Search",
        "beamsearch": "Beam-Search",
        "capacity-planning": "Capacity-Planning",
        "capacityplanning": "Capacity-Planning",
        "prefill": "Prefill",
        "attention": "Attention",
        "profiling": "Profiling",
        "benchmark": "Benchmark",
        "deployment": "Deployment",
        "architecture": "Architecture",
        "kernel": "Kernel",
        "devonthink": "DEVONthink",
        "antigravity": "Antigravity",
    },
}

FILE_EXT_RE = re.compile(
    r"\.(?:py|js|ts|tsx|jsx|go|rs|c|cc|cpp|cxx|h|hpp|java|kt|swift|rb|php|sh|bash|zsh|"
    r"sql|md|markdown|txt|html|htm|css|scss|less|json|yaml|yml|toml|ini|cfg|conf|xml|"
    r"csv|tsv|pdf|png|jpg|jpeg|webp|gif|svg|scpt|ipynb|lock|log|env|dockerfile)$",
    re.IGNORECASE,
)
FORBIDDEN_CHARS_RE = re.compile(r"(?:://|[\\/()\[\]{};,=*\?<>`]|::)")
WHITESPACE_RE = re.compile(r"\s")
DATE_RE = re.compile(r"^(?:\d{4}[-/.]\d{1,2}[-/.]\d{1,2}|\d{8})$")
REQ_ID_RE = re.compile(r"^r\d{2,}$", re.IGNORECASE)
PURE_DIGITS_RE = re.compile(r"^\d+$")
HEX_HASH_RE = re.compile(r"^[0-9a-f]{7,40}$")
ALL_LOWERCASE_ASCII_RE = re.compile(r"^[a-z]+(?:-[a-z]+)*$")


def emit(payload: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")


def load_policy() -> dict[str, Any]:
    policy = {
        k: (dict(v) if isinstance(v, dict) else list(v) if isinstance(v, list) else v)
        for k, v in DEFAULT_POLICY.items()
    }
    plugin_data = os.environ.get("PLUGIN_DATA", "").strip()
    if not plugin_data:
        return policy

    override_path = pathlib.Path(plugin_data) / "tagging-policy.json"
    if not override_path.is_file():
        return policy

    try:
        user_cfg = json.loads(override_path.read_text(encoding="utf-8"))
    except Exception:
        return policy

    if not isinstance(user_cfg, dict):
        return policy

    for key in (
        "require_list_before_write",
        "min_tags_on_create",
        "max_tags",
        "max_tag_length",
    ):
        if key in user_cfg:
            policy[key] = user_cfg[key]

    for key in (
        "genre_tags",
        "document_types",
        "exempt_record_names",
        "allowed_lowercase_tags",
    ):
        if isinstance(user_cfg.get(key), list):
            policy[key] = [str(item) for item in user_cfg[key] if isinstance(item, str)]

    if isinstance(user_cfg.get("canonical_casing"), dict):
        merged = dict(policy["canonical_casing"])
        for k, v in user_cfg["canonical_casing"].items():
            if isinstance(k, str) and isinstance(v, str):
                merged[k.lower()] = v
        policy["canonical_casing"] = merged

    return policy


def extract_dt_call(tool_name: str, args: dict[str, Any]) -> tuple[str | None, dict[str, Any]]:
    name_lower = tool_name.lower()

    if name_lower == "call_mcp_tool":
        server = str(args.get("ServerName") or args.get("serverName") or "").lower()
        if "devonthink" not in server:
            return None, {}
        mcp_tool = str(args.get("ToolName") or args.get("toolName") or "").lower()
        mcp_args = args.get("Arguments") or args.get("arguments") or {}
        if not isinstance(mcp_args, dict):
            mcp_args = {}
        return mcp_tool, mcp_args

    for candidate in ("list_database_tags", "create_record", "set_record_tags"):
        if name_lower == candidate or name_lower.endswith(f"_{candidate}") or name_lower.endswith(f"-{candidate}"):
            return candidate, args

    return None, {}


def get_state_path(data: dict[str, Any]) -> pathlib.Path | None:
    artifact_dir = str(data.get("artifactDirectoryPath") or "").strip()
    if artifact_dir:
        return pathlib.Path(artifact_dir) / "scratch" / ".dt_tags_checked.json"
    plugin_data = os.environ.get("PLUGIN_DATA", "").strip()
    if plugin_data:
        return pathlib.Path(plugin_data) / ".dt_tags_checked.json"
    return None


def read_state(path: pathlib.Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    try:
        parsed = json.loads(path.read_text(encoding="utf-8"))
        return parsed if isinstance(parsed, dict) else {}
    except Exception:
        return {}


def write_state(path: pathlib.Path, state: dict[str, Any]) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(state, ensure_ascii=False), encoding="utf-8")
        tmp.replace(path)
    except Exception:
        pass


def handle_post_tool_use(data: dict[str, Any], mcp_tool: str, mcp_args: dict[str, Any]) -> None:
    if mcp_tool != "list_database_tags":
        return
    if data.get("error"):
        return

    conv_id = str(data.get("conversationId") or "").strip()
    state_path = get_state_path(data)
    if not conv_id or state_path is None:
        return

    db_uuid = str(mcp_args.get("database_uuid") or "default").strip() or "default"
    state = read_state(state_path)
    entry = state.get(conv_id)
    if not isinstance(entry, dict):
        entry = {"checked": True, "databases": []}
    databases = entry.get("databases")
    if not isinstance(databases, list):
        databases = []
    if db_uuid not in databases:
        databases.append(db_uuid)
    entry["checked"] = True
    entry["databases"] = databases
    state[conv_id] = entry
    write_state(state_path, state)


def is_tags_checked(data: dict[str, Any]) -> bool:
    conv_id = str(data.get("conversationId") or "").strip()
    state_path = get_state_path(data)
    if not conv_id or state_path is None:
        return True
    state = read_state(state_path)
    entry = state.get(conv_id)
    return isinstance(entry, dict) and bool(entry.get("checked"))


def suggest_title_case(tag: str) -> str:
    return "-".join(part.capitalize() for part in tag.split("-") if part)


def validate_tag_list(
    tags: Any,
    policy: dict[str, Any],
    *,
    require_min: bool,
    require_genre: bool,
) -> list[str]:
    errors: list[str] = []
    if not isinstance(tags, list) or not all(isinstance(t, str) for t in tags):
        if require_min:
            return ["`tags` must be a non-empty list of strings."]
        return ["`tags` must be a list of strings."]

    min_tags = int(policy["min_tags_on_create"])
    max_tags = int(policy["max_tags"])
    max_len = int(policy["max_tag_length"])
    genre_set = set(policy["genre_tags"])
    allowed_lower = set(policy["allowed_lowercase_tags"])
    canonical_map: dict[str, str] = policy["canonical_casing"]

    if require_min and len(tags) < min_tags:
        errors.append(
            f"Too few tags ({len(tags)}); provide {min_tags} to {max_tags} tags "
            f"(1 genre tag + 1-3 technical tags)."
        )
    if len(tags) > max_tags:
        errors.append(f"Too many tags ({len(tags)}); maximum allowed is {max_tags}.")

    seen_lower: dict[str, str] = {}
    has_genre = False

    for raw in tags:
        tag = raw
        if not tag or tag != tag.strip():
            errors.append(f"Invalid tag {raw!r}: empty or has leading/trailing whitespace.")
            continue
        if len(tag) > max_len:
            errors.append(f"Tag '{tag}' exceeds max length ({max_len} chars).")
        if WHITESPACE_RE.search(tag):
            errors.append(f"Tag '{tag}' contains whitespace; use hyphens (e.g. 'KV-Cache').")
            continue
        if FILE_EXT_RE.search(tag):
            errors.append(f"Tag '{tag}' looks like a filename with an extension.")
            continue
        if FORBIDDEN_CHARS_RE.search(tag):
            errors.append(f"Tag '{tag}' contains forbidden path/URL/code characters.")
            continue
        if "_" in tag:
            errors.append(f"Tag '{tag}' contains '_' (looks like a code identifier); use hyphens instead.")
            continue
        if DATE_RE.match(tag):
            errors.append(f"Tag '{tag}' looks like a date; dates do not belong in tags.")
            continue
        if REQ_ID_RE.match(tag):
            errors.append(f"Tag '{tag}' looks like a requirement ID; internal IDs do not belong in tags.")
            continue
        if PURE_DIGITS_RE.match(tag):
            errors.append(f"Tag '{tag}' is purely numeric; use a descriptive canonical name (e.g. 'RTX-5090').")
            continue
        if HEX_HASH_RE.match(tag):
            errors.append(f"Tag '{tag}' looks like a commit/hex hash.")
            continue

        lower_key = tag.lower()
        compact_key = lower_key.replace("-", "")
        canonical = canonical_map.get(lower_key) or canonical_map.get(compact_key)
        if canonical and tag != canonical:
            errors.append(f"Non-canonical casing for '{tag}'; use '{canonical}'.")
            continue

        if ALL_LOWERCASE_ASCII_RE.match(tag) and tag not in allowed_lower:
            errors.append(
                f"All-lowercase English tag '{tag}' is disallowed; use canonical casing or "
                f"Title-Case (e.g. '{suggest_title_case(tag)}')."
            )
            continue

        if lower_key in seen_lower:
            errors.append(f"Duplicate tag '{tag}' conflicts with '{seen_lower[lower_key]}'.")
        else:
            seen_lower[lower_key] = tag

        if tag in genre_set:
            has_genre = True

    if require_genre and not has_genre and not errors:
        errors.append(
            "Missing required genre tag; include at least one of: "
            + ", ".join(policy["genre_tags"])
            + "."
        )
    elif require_genre and not has_genre and len(tags) >= min_tags:
        errors.append(
            "Missing required genre tag; include at least one of: "
            + ", ".join(policy["genre_tags"])
            + "."
        )

    return errors


def handle_pre_tool_use(
    data: dict[str, Any],
    mcp_tool: str,
    mcp_args: dict[str, Any],
    policy: dict[str, Any],
) -> dict[str, Any]:
    if mcp_tool == "create_record":
        record_type = str(mcp_args.get("type") or "").strip().lower()
        if record_type in {"group", "smart group", "smart_group"}:
            return {}

        record_name = str(mcp_args.get("name") or "").strip().lower()
        exempt_names = {name.lower() for name in policy["exempt_record_names"]}
        if record_name in exempt_names:
            return {}

        is_doc = record_type in {t.lower() for t in policy["document_types"]}
        tags = mcp_args.get("tags")
        if not is_doc and not tags:
            return {}

        if policy["require_list_before_write"] and not is_tags_checked(data):
            return {
                "decision": "deny",
                "reason": (
                    "Blocked by awesome-devonthink: call list_database_tags on the target "
                    "database before creating DEVONthink records so you reuse existing canonical tags."
                ),
            }

        errors = validate_tag_list(
            tags,
            policy,
            require_min=is_doc,
            require_genre=is_doc,
        )
        if errors:
            return {
                "decision": "deny",
                "reason": "Blocked by awesome-devonthink tag policy: " + " ".join(errors),
            }
        return {}

    if mcp_tool == "set_record_tags":
        mode = str(mcp_args.get("mode") or "replace").strip().lower()
        if mode == "remove":
            return {}

        tags = mcp_args.get("tags")
        if mode == "replace" and isinstance(tags, list) and len(tags) == 0:
            return {}

        if policy["require_list_before_write"] and not is_tags_checked(data):
            return {
                "decision": "deny",
                "reason": (
                    "Blocked by awesome-devonthink: call list_database_tags on the target "
                    "database before setting DEVONthink tags so you reuse existing canonical tags."
                ),
            }

        errors = validate_tag_list(
            tags,
            policy,
            require_min=False,
            require_genre=False,
        )
        if errors:
            return {
                "decision": "deny",
                "reason": "Blocked by awesome-devonthink tag policy: " + " ".join(errors),
            }
        return {}

    return {}


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        emit({})
        return 0

    if not isinstance(data, dict):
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

    mcp_tool, mcp_args = extract_dt_call(tool_name, args)
    if not mcp_tool:
        emit({})
        return 0

    event = str(data.get("hookEventName") or "")
    if event == "PostToolUse":
        handle_post_tool_use(data, mcp_tool, mcp_args)
        emit({})
        return 0

    if event == "PreToolUse":
        policy = load_policy()
        emit(handle_pre_tool_use(data, mcp_tool, mcp_args, policy))
        return 0

    emit({})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
