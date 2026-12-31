# 星枢第 13 案：win1 调度现场报告（child B）

- **报告范围**：win1 scheduler lease、超时/熔断决策、释放审计、fallback 仓库、并行子席、gate/check 证据
- **任务 ID**：`t-20261231174847-cacffcec`
- **执行分支**：`t-20261231174847-cacffcec-child-b`
- **报告开始时间（UTC）**：`2026-12-31T09:54:55Z`
- **报告结束时间（UTC）**：`2026-12-31T09:56:39Z`（提交前自检记录）

## 1. Scheduler lease 事实

win1 调度席使用 `evidence/xingshu-win1-lease.json` 作为租约事实源。已记录的租约字段如下：

| 字段 | 值 |
|---|---|
| holder | `a6luna-win1` |
| acquired_at | `2026-12-31T17:51:00+08:00` |
| expires_at | `2026-12-31T18:21:00+08:00` |
| TTL | `1800` 秒（30 分钟） |
| status | `active` |
| release | `null`（本报告施工期间尚未记录释放） |

本次 lease 的判断是：在 `expires_at` 之前允许调度席继续施工；不能把租约仍为 `active` 解读为已完成释放。释放必须补写释放时间、释放主体和最终状态，并进行提交后审计。

## 2. 超时与 circuit-breaker 决策

- **超时边界**：租约 TTL 为 1800 秒，硬边界为 `2026-12-31T18:21:00+08:00`。到达边界仍未完成时，不再继续占用 win1 调度席；应停止派发、保留现场证据，并转入释放/恢复流程。
- **熔断状态**：租约记录明确为 `circuit_breaker: not-triggered`。当前没有证据表明发生了连续失败、超时升级或需要熔断，因此不虚构熔断触发。
- **决策**：本报告只确认“未触发熔断 + 有明确 TTL”。若后续出现租约超时、重复失败或 fallback 仓不可达，应先阻断新派单，再按熔断流程记录触发原因、时间、恢复条件和解除人；不能用延长 TTL 掩盖超时。

## 3. 释放审计

当前审计结论为 **未释放，待最终化**。依据是 lease JSON 的 `release: null`，且进度记录仅写明“租约记录已落仓，等待并行子席施工”。因此：

1. 本 child B 报告不宣称 lease 已释放；
2. 完成调度席工作后，scheduler 负责人必须更新 release 记录并提交；
3. release 审计至少应能回溯 `released_at`、释放主体、最终状态、关联提交和工作树 clean 结果；
4. 本文提交本身只能证明 child B 文档落仓，不能替代 scheduler 的释放动作。

## 4. 实际 fallback 仓库决策

实际采用的 fallback 仓库是本机已有且可推送的 **`ai-sdlc-playbook`**。原因和证据如下：

- 进度记录写明目标仓 `xinglian-replication` 本机无 clone；
- 远端 HTTPS 代理不可用；
- 已使用配置 SSH 对 fallback 仓执行只读 `fetch/ls-remote`，并确认 `main` 可达；
- 因此按兜底规则切至 `ai-sdlc-playbook`，而不是等待不可用的目标仓或虚构远端结果。

本报告仅在当前 child B 工作副本落地，不执行 main 合并，也不把 fallback 决策扩大解释为目标仓已完成发布。

## 5. 并行 child run 证据

以下只填写能够从本地 Git 真实核实的运行标识，不补造外部 run ID：

| 角色 | 可核实 child run / 分支标识 | 当前可见证据 |
|---|---|---|
| child A | `t-20261231174847-cacffcec-child-a` | 分支存在，当前指向共同基线提交 `ad4c6b4` |
| child B（本报告） | `t-20261231174847-cacffcec-child-b` | 当前工作分支；本报告提交后以新 commit 标识 |
| scheduler | `t-20261231174847-cacffcec-scheduler` | 分支存在，包含 lease 与 progress 两项证据，当前指向 `ad4c6b4` |

并行运行的可验证边界是分支名和提交图；没有独立 CI/job ID 的地方明确标为“未提供”，不将分支名冒充平台 run ID。

## 6. Gate / check 证据

本报告使用以下可复核 gate：

- **分支 gate**：当前分支必须是 `t-20261231174847-cacffcec-child-b`，且不切换、不合并 main。
- **范围 gate**：本次新增文件位于 `docs/`；未修改 `tools/`，未修改 docs 之外的工作文件。
- **租约 gate**：租约 holder、TTL、到期时间和 `not-triggered` 熔断状态均与 `evidence/xingshu-win1-lease.json` 一致。
- **fallback gate**：仓库选择与 `evidence/xingshu-win1-progress.md` 的实际记录一致，目标仓缺 clone、HTTPS 代理不可用、SSH fallback 的事实均保留。
- **证据 gate**：并行 child 只记录可由 `git branch`/`git log` 核验的标识，不伪造运行平台 ID。
- **提交 gate**：提交后检查 `git status --short --branch`；预期仅显示当前分支且工作树 clean。

## 7. 结论

win1 的 lease 已建立并在 30 分钟 TTL 内处于 active；当前 circuit breaker 未触发。实际仓库决策是切换到本机可达的 `ai-sdlc-playbook` fallback。child B 已将现场报告落在 `docs/`，但 scheduler 的 lease release 仍需负责人按上述审计字段完成，不能以本文提交替代释放证据。
