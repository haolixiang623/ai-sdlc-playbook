# Case 53：alert-only 自动建单与冻结闸

状态：✅ 本地 gate 自测通过；服务端调度器接入仍需在目标运行系统验证。

## 目的

`alert-only` 只能产生告警，导致没有后继责任单。Case 53 gate 把可行动告警转为一个幂等的 `CREATE_TASK` 事件；证据不全、派单冻结或低严重度告警直接 `BLOCKED`，不得用自动建单掩盖证据缺口。

## 输入契约

```json
{
  "finding": {
    "source": "watchdog",
    "subject": "task-123",
    "category": "stale-pending",
    "severity": "high",
    "checkpoint": true,
    "stale_pending": true,
    "heartbeat_same_stop": true,
    "dual_circuit_breaker": true,
    "no_idle_slot": true,
    "dispatch_frozen": false
  }
}
```

五项布尔字段是建单的证据闸：检查点、陈旧 pending、心跳同停、双熔断、无空闲位必须全部为 `true`。`dispatch_frozen=true` 永远阻断建单；`severity` 必须为 `high` 或 `critical`。

## 输出与幂等

- 证据完整且未冻结：`status=CREATE_TASK`，带 `idempotency_key` 和任务 payload。
- 证据缺失：`status=BLOCKED, reason=incomplete_evidence`，列出缺失字段。
- 冻结：`status=BLOCKED, reason=dispatch_frozen`。
- 输入不合法或不可行动：`status=BLOCKED`，不创建任务。

`idempotency_key` 由 `source + subject + category` 的规范化 JSON 做 SHA-256 截断生成。同一告警重复投递必须由下游按该 key 去重；下游写入失败时应保留事件并重试，不能降级为只报警。

## 冻结闸

冻结状态由调度层提供，gate 只接受显式布尔值。冻结期间不自动建单，待人工解除并重新投递原告警；这避免在双熔断、无空闲位等止损状态下扩大派单。

## 验收

```bash
python3 playbook/tools/case53_gate.py < fixture.json
python3 -m unittest discover -s playbook/tools -p 'test_case53_gate.py'
```

本仓只提供纯函数 gate 与契约，不声称已经接入外部任务系统；接入方必须保留 `idempotency_key`、`evidence` 和 `BLOCKED` 原因。

## 交付说明

files: playbook/tools/case53_gate.py, docs/case53-alert-only-gate.md, .github/workflows/self-check.yml

decisions: 将五项核查证据设为全量硬闸，输出幂等 CREATE_TASK 事件，并让冻结状态优先阻断；不伪造外部调度系统已接入。
assumptions: 调度层能把本 gate 的 JSON 输出交给具备幂等去重的任务创建器；外部系统接入未核实。
skipped: 未修改外部任务系统、未创建 GitHub PR（当前席位 gh 未认证）、未声称远端 checks 已通过。
waiver_type: none
waiver_reason: 无
waiver_scope: Case 53 gate 规格与本地门禁
waiver_evidence: 本地 Python unittest 与 self-check 结果
