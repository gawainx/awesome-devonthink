---
name: dt-audit-leaks
description: 审计 Git 仓库中泄露的 DEVONthink 条目 URL，诊断 pre-push hook 拦截原因，使用 git-filter-repo 清理受影响的 Git 历史，并验证本地与远端结果。也可通过 /dt-audit-leaks 调用。
---

# 审计 DEVONthink URL 泄露（`/dt-audit-leaks`）

所有 Git 命令必须串行执行。使用 `dt-leak-auditor` 子代理执行只读仓库/历史扫描与 hook 拦截复现，保持主对话上下文整洁，随后谨慎执行历史清理与远端验证。

## 1. 定位泄露（适当时委派给 `dt-leak-auditor`）

1. 检查工作区、远端（remotes）、分支与标签（tags）。拉取远端更新，检查分叉状态，并记录目标远端上每个 ref 的完整对象 ID。
2. 分别扫描已跟踪文件、暂存区内容与路径，以及所有可达历史对象（将 `git rev-list --objects --all` 通过管道送入 `git cat-file --batch`，可按需附加 `--reflog`）。
3. 跨 blob、tree、commit、annotated tag、文件名、符号链接目标及原始二进制字节，不区分大小写匹配完整的 DEVONthink 条目 URL，分块读取时至少保留 128 字节重叠区：

```regex
(?i)x-devonthink-item:\/\/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}
```

4. 对每个命中对象，记录其对象 ID、类型、历史路径、行号、引入与移除该对象的提交（`git log --all --find-object=<oid>`），以及受影响的分支和标签。
5. **严禁在报告、提交信息、测试样例或 Git 跟踪文件中回显原始条目 URL**——统一使用 `<DEVONthink item link>` 代替。

## 2. 诊断 Hook 拦截

1. 检查 `git config --show-origin --get-all core.hooksPath`（或 `.git/hooks/`），查看 `pre-push` 及串联脚本（包含 LFS），还原已有分支更新、新建分支与新建标签对应的精确扫描范围。
2. 直接调用检查脚本进行只读复现（若完整 hook 会触发上传操作则跳过）。整个清理与推送过程中保持原有 hook 处于启用状态。

## 3. 清理历史

1. 将包含全部受影响 refs 的仓库克隆到独立的临时目录（本地克隆需加 `--no-local`）。记录每个 ref 重写前后的对象 ID 映射。替换规则文件必须放在仓库外部并收紧权限（`chmod 600`）。
2. 执行 `git-filter-repo --replace-text` 将精确命中的 URL 替换为 `<DEVONthink item link>`（若提交信息或标签信息也命中，则追加 `--replace-message`；若需彻底清除整个文件，则使用 `--invert-paths --path`）。
3. 将历史重写范围限制在所有相关分支与标签中受影响的提交及其后代。核查不存在仍指向旧历史的 ref，并确认变更仅包含目标替换内容。
4. 重新扫描每个重写后 ref 可达的全部对象，并使用原有 hook 检查器校验（包括完整的标签历史）。
5. 使用显式 ref 列表配合 `--force-with-lease=<ref>:<recorded-old-id>` 推送（支持时追加 `--atomic`；新建 ref 的期望旧值为空）。推送后校验远端 refs 是否一致。

## 4. 清理本地对象并验证远端

1. 确认主工作区没有未保存改动，同步已清理的远端历史，将未合并工作从旧 ref 迁移出来，删除旧 refs，过期 reflog，并执行 `git gc --prune=now`。
2. 通过 `git cat-file --batch-all-objects --batch-check` 枚举本地全部存储对象，确认零命中残留。
3. 删除隔离克隆目录和临时替换规则文件。
4. 通过代码托管平台 API 检查 fork、PR refs 以及旧对象的可访问性（仅汇报 HTTP 状态码与对象 ID，严禁输出原始内容）。

## 交付物

- 命中文件、历史行号、引入/移除提交以及受影响的 refs。
- 已清理 refs 的新旧提交 ID、diff 校验结果与原有 hook 检查结果。
- 本地对象扫描结果、远端 ref 校验结果及托管平台旧对象可访问性状态。
