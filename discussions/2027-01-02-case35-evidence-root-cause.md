# 第35案：106b1472s `BLOCKED:evidence` 环境治本证据（2027-01-02）

files: discussions/2027-01-02-case35-evidence-root-cause.md, discussions/README.md

- evidence_type: `environment-remediation`
- task_level: `L1`
- title_key: `46ec7a824051|evidence`
- continuation_key: `ck-32c28cc17f240e97`
- checked_at: `2027-01-02T09:38:18+08:00`
- baseline: `origin/main@1fba8a0abe1e4d1606ee9414981e019a4b357cd2`
- evidence_ref: `discussions/2027-01-02-case35-evidence-root-cause.md`
- gh_degraded: `true`

## 1. 结论

**BLOCKED:evidence 已定位为环境/通道缺件，但本席无法补权，因此仍 BLOCKED。** 远端 Git 通道可用，已用配置 SSH 完成 `fetch` 与 `ls-remote`；GitHub CLI 通道不可用，`gh api user` 返回 HTTP 403 `Resource not accessible by integration`。因此不能核验 PR/checks、创建或合并 PR，也不能把 Git 探活当作原题交付证据。

原交付未在远端 `main`：`origin/main` 不包含 `discussions/2027-01-02-case35-evidence-root-cause.md`，且原分支名/提交 `46ec7a824051` 不存在于远端；故未判已交付，也未重复施工原题。

本单只治本 `BLOCKED:evidence`，不重跑原题施工、不降低验收门槛、不凭口头 done。

## 2. 缺件、根因与修复尝试

- 缺件：可读取 GitHub PR/checks 的有效 API 权限；可核验原交付分支/PR 的远端引用。
- 根因：当前 `GH_TOKEN` 对 GitHub API 是 integration token，但不具备访问 authenticated user、仓库 PR/checks 的权限；`gh` 已登录不等于 API 可用。
- 已完成修复/探活：在独立 worktree `wt-b042bffea6` 从最新 `origin/main` 建立干净基线；配置 SSH 代理下 `fetch` 与 `ls-remote` 成功；Python/Node/uv 可执行。
- 未能修复：无法在本席安全补发或猜测 GitHub token scope，也没有可替代的授权 API 通道；因此不能完成 PR/checks 核验或合并。

## 3. 最小探活实证

命令：

```bash
git worktree add C:/xinglian/a6luna7-work/wt-b042bffea6 \
  -b xinglian/wt-b042bffea6 origin/main

GIT_SSH_COMMAND="C:/Windows/System32/OpenSSH/ssh.exe -F C:/xinglian/a6luna7-home/.ssh/config" \
  git -C C:/xinglian/a6luna7-work/wt-b042bffea6 fetch origin main --prune

GIT_SSH_COMMAND="C:/Windows/System32/OpenSSH/ssh.exe -F C:/xinglian/a6luna7-home/.ssh/config" \
  git -C C:/xinglian/a6luna7-work/wt-b042bffea6 ls-remote origin \
  refs/heads/main refs/heads/xinglian/wt-b042bffea6

git -C C:/xinglian/a6luna7-work/wt-b042bffea6 rev-parse origin/main
git -C C:/xinglian/a6luna7-work/wt-b042bffea6 status --porcelain=v1
python --version
node --version
uv --version

gh --version
gh auth status
gh api user
```

输出：

```text
Preparing worktree (new branch 'xinglian/wt-b042bffea6')
branch 'xinglian/wt-b042bffea6' set up to track 'origin/main'.
HEAD is now at 1fba8a0 Multica 三缺口并入验收证据试点（参议院建议）

From github-ai-sdlc-playbook:haolixiang623/ai-sdlc-playbook
 * branch            main       -> FETCH_HEAD
1fba8a0abe1e4d1606ee9414981e019a4b357cd2  refs/heads/main
1fba8a0abe1e4d1606ee9414981e019a4b357cd2
<空输出>                         # status --porcelain=v1
Python 3.11.9
v22.23.2
uv 0.12.3 (507230998 2026-08-07 x86_64-pc-windows-msvc)
gh version 2.83.2 (2025-12-10)
✓ Logged in to github.com account xinglian-token-broker[bot] (GH_TOKEN)
{"message":"Resource not accessible by integration","status":403}
```

补充对账：

```text
origin/main 上不存在 discussions/2027-01-02-case35-evidence-root-cause.md
cat-file: 46ec7a824051: not a valid object name
```

探活解释：Git/本地工具链和隔离 worktree 正常；`gh` 登录态存在但 API 权限缺失。`gh_degraded=true` 仅标记降级核验路径，不构成 done，也不构成 checks 通过。

## 4. 回写

```text
current_progress: BLOCKED:evidence
root_cause: gh API integration token lacks required repository/PR/checks read scope; gh api user returns HTTP 403 Resource not accessible by integration
repair_attempt: SSH proxy fetch/ls-remote succeeded; isolated worktree created at C:/xinglian/a6luna7-work/wt-b042bffea6; origin/main=1fba8a0abe1e4d1606ee9414981e019a4b357cd2; worktree clean; no token changes attempted
missing_items: authorized GitHub API token or equivalent read access for PR/checks and original branch/commit lookup
BLOCKED:evidence: persists; original task remains not restarted
 evidence_ref: discussions/2027-01-02-case35-evidence-root-cause.md
 gh_degraded: true
 waiver_type: none
 waiver_reason: 无豁免；降级 Git 探活不能替代 PR/checks 核验，不能凭降级核验宣称 done
 waiver_scope: title:46ec7a824051|evidence
 waiver_evidence: 本文件第3节命令与原始输出
 restart_criterion: 新单须提供具备目标仓库 PR/checks 读取权限的 GitHub token/API 通道；以 git fetch/ls-remote 先确认最新 main 与原分支，随后复核原交付、rebase 最新 main、运行全部门禁，且仅在 checks 全绿后允许合并；若 API 仍 403 或 checks 不可核验，继续 BLOCKED:evidence
 senate_recommendation: 给具备目标仓库 read PR/checks 权限的最小范围 token，或由有权限席位完成 PR/checks 核验并回传 PR URL、head SHA、checks 全绿证据；不得要求本席猜测/修改凭证，也不得以 Git-only 降级结果放行
```

## 5. 原题重启判据

原题不得因本文件自动重跑。只有以下新单成立后才可重启：

1. 新单明确引用 `title:46ec7a824051|evidence`、本 `evidence_ref`、原题编号、目标 `main` SHA、责任席位和验收窗口；
2. 先用 Git SSH `fetch`/`ls-remote` 核对远端 `main` 与原分支，确认原交付是否已在 main，避免重复合并/重复施工；
3. 具备可读取 PR/checks 的授权 API 通道，并能核验 PR head、合并状态、required checks；
4. 如需施工，必须在独立 worktree 中只改任务清单内文件，rebase 最新 main 后重跑原门禁；合并前 checks 必须全绿；
5. 任一 API 403、原分支不可查、证据缺失或 checks 不可核验，立即回写 `BLOCKED:evidence`，不得降门槛。

## 6. decisions / assumptions / skipped

decisions: 先用 Git SSH fetch/ls-remote 对账；确认原交付不在 origin/main 后才接力；建立 wt-b042bffea6 隔离 worktree；标记 gh_degraded=true；waiver_type=none；因 PR/checks 权限缺失维持 BLOCKED:evidence，不重复原题施工。
assumptions: origin/main@1fba8a0abe1e4d1606ee9414981e019a4b357cd2 是本次 SSH fetch 后可见的最新基线；远端不存在原分支名和 46ec7a824051 引用；GH_TOKEN 由 integration token 提供且当前席位无权补发 scope。
skipped: 未重跑原题测试/施工/部署/业务验收；未创建 PR、未合并、未声称 checks 全绿；未修改 token/SSH 配置；未猜测凭证；未对外联系或花费；未删除共享 worktree。
