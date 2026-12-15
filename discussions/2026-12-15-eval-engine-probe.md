# 探查结论：评测判定 `judge()` 能否接真实预审/规则引擎

- 日期：2026-12-15（铸剑行动，任务2）
- 探查对象：`~/workspace/ontology-base-evals60/`（60 条，`scripts/run-evals.mjs` 内置确定性 `judge()`）；backend 本地快照 `~/workspace/ontology-base-debt/backend/`（248 个 .py），与 `~/workspace/repos/ontology-base/backend/app/services/decision/runtime.py` 对比仅 import 顺序一处差异。未读 GitHub（本地快照足够判定语义问题；结论对 main 的适用性以快照为准，合入前需复核）。
- 证据脚本：同目录 `probe_engine.py`，实跑输出 `probe-output.txt`（用 `~/workspace/ontology-base-debt-resume/.venv` 的 Python 3.12 实测导入并调用真实代码，非静态推断）。

## 结论（先行）

**现在不能接。不是「接线工作量」问题，而是 backend 里不存在材料预审判定引擎**：没有接收「已提交材料」的输入、没有 `pass / hard_missing / manual_review` 判定输出、没有材料→条款引用。强行接入只能把 `judge()` 的逻辑搬进适配层（或现编 CEL 表达式）再冒充引擎判定，60 条照样全绿但证明力为零——正是防假绿要防的。故不做接入实现，改产出任务卡 T-146（同目录 `T-146-precheck-engine-eval-wiring.md`）：先在 backend 建真实预审判定服务并补材料数据模型，再把评测切过去。

当前 60 条指标维持原样实跑确认：误放行 0.0% (0/23)、召回 100.0% (232/232)、引用 100.0% (60/60)，退出码 0——但这仍只证明门禁与条目自洽（扩充说明已如实标注）。

## backend 实际有什么

### 1. 决策运行时是「导办」，不是「预审」

入口链：`POST /decision/turn`（`app/api/routers/decision.py`）→ `decide_turn(session, request)`（`app/services/decision/runtime.py:918`，需 DB `AsyncSession` 查已发布本体版本）→ `evaluate_snapshot(snapshot, version, request)`（`runtime.py:662`）。

- 输入 `DecisionRequest`（`app/schemas/decision.py:9`）：`stage / raw_utterance / selected_code / ontology_version / region_code / business_goal / semantic_candidates / facts / selected_options / narrowed / intent_view / unconfirmed_round`。**没有已提交材料字段**；全仓 grep 无 `submitted_materials`、无 `hard_missing` / `manual_review` 字面量。
- 输出 `decision ∈ {LOCATED, PATH, CLARIFY, SUPPLEMENT, EXCLUSIVE, MATERIALS, DEGRADE}`（`app/schemas/decision.py:31`）：下一步动作编排（定位事项、追问事实、给路径、列材料清单、降级转人工），不是对一份提交的判定。
- `MATERIALS` 分支（`runtime.py:908` 及 `:416`）只是把事项的必备材料清单原样返回 `data.required`，**不与任何提交集合比对**。

实测（`probe-output.txt`）：用 EVAL-001 的必备材料构造最小已发布快照，CONFIRMED 调用 `evaluate_snapshot`，`facts={}`（什么都没交）、`facts=全部材料为 true`、`facts=一份材料为 false` 三种输入，输出逐字相同：`MATERIALS` + 必备清单。即引擎对「交没交、交了什么」完全无感，无法区分 pass 与 hard_missing，更无 manual_review。

### 2. CEL 规则求值器存在，但判定结果被运行时丢弃

`evaluate_cel(expr, facts)`（`app/services/workbench/cel_evaluator.py:48`，基于 cel-python）是真确定性离线求值：`PASS / FAIL / BORDERLINE（缺变量）/ ERROR`。但运行时 `_evaluate_active_rules`（`runtime.py:581`）只用它做完整性检查：缺事实→`SUPPLEMENT` 追问，`ERROR`→`DEGRADE`，**`FAIL` 与 `PASS` 一样继续放行**（`runtime.py:637` 只判 ERROR；`gate_outcomes.py` 模块 docstring 明言 "A false CEL result is not a refusal"）。实测：挂一条 FULL/已单测/hash 匹配的规则 `fact_x == true`，`fact_x=false` 仍返回 `MATERIALS`。

其余相邻模块也都不是预审：`guidance.derive_missing_facts`（`guidance.py:76`）推导待追问的核实事实；`gate_outcomes.decide_answered_gates`（`gate_outcomes.py:185`）按 gate 事实答案选下一步动作（FAIL 可转 HUMAN_REVIEW，但对象是资格事实、需快照里预置 policy 元数据，不是材料）；`planning/planner.py` 的材料 `SATISFIED` 指「由前置事项办结产出免交」，`build_plan` 需 DB；`evaluation/runner.py` 是 LLM 语义映射实验（DB + LLM）；`workbench/jurisdiction_clauses.py` 是法规管辖条款台账，与材料引用条款无关。场景层只有 GUIDANCE / QUEUEING 两个 adapter（`app/services/scenes/`），`PRECHECK` 仅在 `app/db/models.py:1144` 的注释枚举里出现，无实现。

### 3. 数据模型撑不起评测语义

- 快照材料来自 `item_sources[].materials_json`，元素形状 `{name, requirement, note}`（`app/services/workbench/doc_parser.py:237` 归一化；种子数据还有 `{name, required: bool}` 变体）。**无条款 ID、无「需人工判断」标记、无情形（situation）维度**——评测的 `material_clauses`、`manual_review_if_present`、同一事项不同情形不同必备集，在真实数据里都没有落点。`requirement` 取值也不统一（实测快照内有 `REQUIRED` / `CONDITIONAL` / `必交` / `原件；必要` 等）。
- `build_snapshot`（`app/services/ontology/snapshot.py:40`）根本不产出顶层 `materials` 集合，运行时读 `snapshot["materials"]` 恒空、靠 `materials_json` 兜底。
- 评测侧 60 条为合成占位：7 个事项、55 种必备材料名、39 个 `CLAUSE-xxx` 占位条款（pass 20 / hard_missing 23 / manual_review 17）。这些事项/情形/条款在真实快照中不存在对应物，无从对齐——这点扩充说明已预警。

### 4. 离线确定性：函数层可以，工程层有代价

- `evaluate_snapshot` 本身是纯函数（docstring：never invokes a model or writes state），给定快照 dict + request 对象即可离线确定性调用，实测成立。LLM 只出现在 `decide_turn` 的 UNCONFIRMED 未知目标兜底（`runtime.py:944` 调 `classify_colloquial_recall`，httpx 打 OpenAI 兼容端点，env 可关）；DB 只用于按版本取快照。走 CONFIRMED + 直传快照可全程无 DB/LLM/外部服务。
- 但 import 链很重：`runtime.py` 顶层 import fastapi、sqlalchemy、networkx（经 path_builder）、celpy、httpx（经 normalizer）、pydantic-settings 配置与 DB models。系统 Python 无 fastapi 直接导入失败；探查靠现成 venv 才跑通。现有评测门禁是零依赖 Node 脚本，接 Python 引擎意味着 CI 要装 backend 依赖（或把判定服务抽成零依赖模块），这是 T-146 必须先决策的工程成本。

## 为什么不做「适配层接入」（防假绿论证）

两种看似可行的接法都是假绿，已明确否决：

1. **适配层比对**：调引擎拿 `MATERIALS.required`，在适配层与 `submitted_materials` 做集合差、查 case 里的 `material_clauses` 拼条款。判定逻辑仍是 `judge()` 本人，只是换了个文件；manual_review 与条款仍来自评测条目自带 `rule`，引擎没判任何东西。
2. **现编 CEL**：把每条 case 的 `rule` 翻译成 CEL 表达式喂 `evaluate_cel`。表达式由期望规则生成、判定必然与期望一致，是同义反复；且 CEL 输出无 missing 清单、无条款、无三态 verdict，指标口径还要在适配层硬凑。

真接入的前提是判定逻辑与数据都活在产品侧、评测条目只剩输入与期望。缺口清单即 T-146 的工作内容：预审判定服务（输入事项/情形/已提交材料，输出 verdict/missing/clauses）、材料模型补 `clause_id` + requirement 枚举 + 人工判断标记 + 情形维度、快照产出 materials、评测 runner 改调引擎并移除条目内 `rule`（或降为独立维护的产品 fixture 且与期望分离人审）、CI Python 依赖方案。指标门槛（误放行 0、召回/引用 ≥95%）与防假绿双向验证（改错期望须报红）在 T-146 中原样保留；真实引擎若不达标，如实报差距、不调数据凑绿。

## 产出清单

- `探查结论-评测判定接真实引擎.md`（本文件）
- `T-146-precheck-engine-eval-wiring.md`（任务卡，格式参照 T-141/T-143/T-144/T-145）
- `probe_engine.py` + `probe-output.txt`（实测证据，可复跑：需含 backend 依赖的 Python 环境，如 `ontology-base-debt-resume/.venv`）

未推送、未改动 evals60 与 backend 快照任何文件。
