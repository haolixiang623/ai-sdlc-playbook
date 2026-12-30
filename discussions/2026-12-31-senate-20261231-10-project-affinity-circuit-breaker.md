# 参议院落地证据：项目亲和与同因熔断

> 议题：`senate-20261231-10`
> 落地单：`senate-20261231-10` 第 9 案④
> 日期：2026-12-31
> 决定：同项目固定主力机与席组共享 clone/缓存；跨机仅溢出或故障转移；同题同因 `BLOCKED` 两次熔断停派并报参议院。

## 落地内容

- `playbook/dispatch-efficiency.md` 新增「项目亲和」规则：主力机/席组优先、跨机理由、共享工作面、跨机接续消重和注册信息缺失时 fail closed。
- 同文件新增「同因熔断」规则：以 `project_id + cause_key` 聚合同因阻断；两次经核实 `BLOCKED` 后停止自动派发，要求 evidence_ref、解除动作和参议院决策；根因修复或参议院解除前不得绕过恢复。
- 协调层派活前自检新增项目亲和与同因熔断两项。
- `playbook/templates/task-card.md` 新增项目亲和和同因熔断声明字段。

## 实测证据

- `python3 playbook/tools/link-check.py --self-test`：通过（本地运行）。
- `python3 playbook/tools/link-check.py .`：通过（本地运行）。
- `python3 playbook/tools/context-budget-check.py --self-test`：通过（本地运行）。
- `python3 playbook/tools/context-budget-check.py playbook/templates/AGENTS.md playbook/templates/constitution.md`：通过（本地运行）。
- `python3 playbook/tools/ontology-trigger-check.py --self-test`：通过（本地运行）。
- 变更范围实测：仅修改 `playbook/dispatch-efficiency.md`、`playbook/templates/task-card.md` 和本证据文件；未涉及花费、对外联系或签约。

## 验收结论

本地自检覆盖断链、上下文预算和本体触发门禁；项目亲和与同因熔断的规则、字段和前置清单已落仓。远端 CI/PR checks 需在提交后以实际 PR 状态核验，未绿前不合并。

decisions: 采用项目键+主力机/席组亲和和 project_id+cause_key 两次 BLOCKED 熔断；不把换机换模型视为解除；仅修改 playbook 与任务卡模板。
assumptions: 项目注册表、席组和共享缓存由运行侧维护，本仓只定义派发声明与门禁；具体派发工具尚未纳入本仓。
skipped: 未自动改造派发器、未创建机器注册表、未执行跨机真实派发；未在 checks 未绿前合并。
