---
name: dt-audit-leaks
description: >-
  Audit a Git repository for leaked DEVONthink item URLs, diagnose pre-push
  hook rejections, clean affected Git history with git-filter-repo, and verify
  local and remote results. Also invocable as /dt-audit-leaks.
---

# Audit DEVONthink URL Leaks (`/dt-audit-leaks`)

Run all Git commands serially. Use the `dt-leak-auditor` subagent for read-only repository/history scanning and hook-rejection reproduction to keep the main conversation clean, then execute history cleanup and remote verification carefully.

## 1. Locate Leaks (Delegate to `dt-leak-auditor` when appropriate)

1. Inspect the working tree, remotes, branches, and tags. Fetch remote updates, check divergence, and record the full object ID of every ref on the target remote.
2. Separately scan tracked files, staged content/paths, and all reachable historical objects (`git rev-list --objects --all` piped to `git cat-file --batch`; optionally include `--reflog`).
3. Match full DEVONthink item URLs case-insensitively across blobs, trees, commits, annotated tags, filenames, symlink targets, and raw binary bytes, keeping at least 128 bytes of overlap across read chunks:

```regex
(?i)x-devonthink-item:\/\/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}
```

4. For each matching object, record its object ID, type, historical path, line number, introducing/removing commits (`git log --all --find-object=<oid>`), and affected branches/tags.
5. **Never echo raw item URLs** in reports, commit messages, test samples, or Git-tracked files—always use `<DEVONthink item link>`.

## 2. Diagnose Hook Rejections

1. Check `git config --show-origin --get-all core.hooksPath` (or `.git/hooks/`), inspect `pre-push` and chained scripts (including LFS), and reconstruct the exact scan range for existing branch updates, new branches, and new tags.
2. Reproduce read-only with the checker script directly (skip full hooks if they perform uploads). Keep original hooks active throughout cleanup and pushing.

## 3. Clean History

1. Clone an isolated copy into a separate temporary directory (`--no-local` for local clones) containing all affected refs. Record the old-to-new object ID map for every ref. Keep replacement rule files outside the repo with restricted permissions (`chmod 600`).
2. Run `git-filter-repo --replace-text` to replace exact matched URLs with `<DEVONthink item link>` (add `--replace-message` if commit/tag messages matched; use `--invert-paths --path` if whole files must be purged).
3. Restrict rewriting to affected commits/descendants across all related branches and tags. Verify no ref still points to old history, and confirm only target replacements changed.
4. Re-scan all objects reachable from every rewritten ref and validate with the original hook checker (including full tag history).
5. Push with an explicit ref list and `--force-with-lease=<ref>:<recorded-old-id>` (plus `--atomic` when supported; empty expected old value for new refs). Verify remote refs match after pushing.

## 4. Clean Local Objects & Verify Remote

1. Confirm no unsaved changes in the main working tree, sync the cleaned remote history, migrate any unmerged work off old refs, delete old refs, expire reflogs, and run `git gc --prune=now`.
2. Enumerate stored objects via `git cat-file --batch-all-objects --batch-check` to confirm zero matches remain locally.
3. Delete isolated clones and temporary replacement rule files.
4. Check forks, PR refs, and old object accessibility via the hosting platform API (report only HTTP status and object IDs, never original content).

## Deliverables

- Matching files, historical line numbers, introducing/removing commits, and affected refs.
- Cleaned refs with old/new commit IDs, diff verification, and original hook check results.
- Local object scan results, remote ref verification, and hosting-platform object accessibility status.
