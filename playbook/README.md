# 工程化落地手册（可直接使用）

本目录只放能直接拿去用的东西：模板、流水线定义、门禁清单。讨论与调研在 `../discussions/`。

## 三件套：工件、流水线、门禁

### 工件层（仓库里放什么）

```
repo/
├── AGENTS.md            # 常驻入口：命令、硬边界、非可推断约定与指针（预算内，见第六洞）
├── docs/
│   ├── constitution.md  # 不可违背的原则
│   ├── requirements/    # 结构化需求单：五步产物（功能性变更）
│   ├── specs/           # 每功能一份规格：行为+验收+非目标
│   └── decisions/       # ADR，一条一文件
├── tasks/               # 任务卡：目标、allowed_paths、验收命令
├── evals/               # 评测集，版本化管理
└── .github/workflows/   # CI 门禁
```

原则：规格与评测集进仓库、走 PR 评审，与代码同等地位。它们是给 agent 的合同。

### 流水线层（一个任务怎么走完）

1. **立项**：功能性需求变更先走需求五步（收话术→抽实体→定关系→列情形矩阵→验消歧）产结构化需求单，数据配置类变更不走五步；再写规格（做什么/不做什么/怎么算对），拆任务卡，带 `allowed_paths` 与验收命令。
2. **执行**：agent 在独立 worktree/分支，只改允许路径；先跑评测基线，再改代码。
3. **自检**：跑通任务卡验收命令并贴结果才算交付；验收含「沉淀物」一项（C-11：门禁/模板/规矩链接或明确声明一次性）。测试文件不在 allowed_paths 内，防改测试凑绿。
4. **审查**：AI 一审（边界/规格一致性/安全模式），人终审只看 diff 是否越界、评测结果、风险点。
5. **合并发布**：CI 服务端复跑同一套门禁；合并后 flag 默认关，灰度开，一键回滚。

### 门禁层

- **硬门禁**（不过不能合）：构建、类型、lint、单测、SAST、密钥扫描、依赖白名单、评测核心指标。
- **软门禁**（警告+人判）：覆盖率变化、PR 体积、AI 审查意见。
- **度量三数**（每周）：审查耗时、返工率、缺陷逃逸率。不看生成行数与自报提速。

## 六洞与本手册的对应（补洞清单）

存量项目补六个洞（前五洞定义见 [discussions/2026-12-15-landing-and-usage.md](../discussions/2026-12-15-landing-and-usage.md)，第六洞见 [discussions/2026-12-18-context-engineering.md](../discussions/2026-12-18-context-engineering.md)），每洞在本手册有对应执行件：

| 洞 | 执行件 |
|---|---|
| 1 评测集可执行门禁 | [评测集设计指南](eval-design-guide.md) + CI `evals` job |
| 2 服务端 CI 复跑 | [CI 门禁 workflow 示例](workflows/ci-gates.yml)（SAST/密钥/依赖白名单） |
| 3 追溯链 | 需求单 REQ ID → 规格 → [任务卡模板](templates/task-card.md) → PR，ID 串联 |
| 4 部署≠发布 | 规格模板「风险与回滚」+ AI 一审清单第 6 节（flag 默认关/灰度/回滚） |
| 5 度量审查侧三数 | [度量周报模板](templates/metrics-weekly-report.md)（审查耗时/返工率/缺陷逃逸率） |
| 6 上下文工程 | [上下文工程指南](context-engineering.md) + [轻门禁脚本](tools/context-budget-check.py)（--json 输出、带理由豁免标记）+ CI `context-budget` 警告 job（定标前不阻断）+ constitution C-12 ⬜ 未 A/B |

## 试点规矩（2026-12-20 批准，🟡 试点中/未验证）

来源：[discussions/2026-12-20-top-projects-mining.md](../discussions/2026-12-20-top-projects-mining.md) 候选 #2、#6；试点后用度量三数回填，不达预期即撤。

### Flaky 测试隔离：红灯必须可信（补洞 2 盲区）

防假绿也要防假红——假红训练所有人无视红灯、习惯性重跑，硬门禁名存实亡。规矩（轻量版，先立规矩与登记表，不写自动监测脚本）：

- 测试被判定 flaky（同代码时红时绿）才可隔离：移出阻断路径，但继续运行、继续统计，不许直接删或跳过。
- 隔离必须登记：测试名、判定证据、原因、负责人、隔离日期、**到期日**。无登记的隔离视为降门槛凑绿，禁止。
- 到期回收：到期未修复的，自动恢复阻断或删除该测试并说明覆盖损失；不许无限续期，续期须重新登记理由。
- 隔离清单进[度量周报](templates/metrics-weekly-report.md)可见，隔离数与超期数每周呈现。
- 依据：Google Testing Blog 2016-05《Flaky Tests at Google and How We Mitigate Them》https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html （2016 年数据，量级参考非现值）；迁移判断为推断，🟡 未验证。

### 缺陷反向追溯：逃逸缺陷三必填（强化洞 3+洞 5）

追溯链不止正向（需求→PR），还要反向：每个逃逸缺陷（合并后才发现的问题）登记时必填三项，进周报缺陷逃逸率明细：

1. **引入变更**：哪次 PR/提交引入（查不到写「未定位」+ 已查范围，不许空着）。
2. **漏检门禁**：当时哪道门禁本该拦住、为什么没拦（无此门禁也是一种答案）。
3. **沉淀物**：本次补的门禁/评测条目/规矩链接，或明确声明一次性（C-11）；无沉淀的缺陷登记不算关闭。

依据：Linux kernel 官方文档《Handling regressions》https://docs.kernel.org/6.0/process/handling-regressions.html （流程为 kernel 社区现行制度）；轻量版迁移为推断，🟡 未验证。

## 复利原则

**本次投入应降低下一次同类工作的成本或风险，且自动生效、不依赖任何人记得。** 三层：门禁复利（验证成本随门禁累积下降）、知识复利（踩坑沉淀为模板/清单/规矩）、信任复利（证据越全，授权范围越大，并行越快）。

取舍规则：**不能沉淀成门禁、模板或规矩的一次性努力，优先级自动降一档**；同类问题第二次出现时必须已有或当次补上沉淀；沉淀形态能做成门禁的不停留在规矩；降门槛凑绿是反复利，禁止。例外：救火止损先行，事后 48 小时内补沉淀。复利是否真实发生看度量三数趋势，不看文档数量。

依据与实证：[discussions/2026-12-16-compounding.md](../discussions/2026-12-16-compounding.md)；入宪条目见 constitution 模板 C-11。沉淀进常驻上下文的每一条另须过非可推断测试与预算上限（第六洞，constitution C-12），付不起注意力税的沉淀放即时检索层、只留指针。

## 模板与指南

验证状态标注：✅ 已在 样本项目实跑/合并；🟡 部分验证（本地已验证未合入、真实数据未验证或逆向试跑部分验证）；⬜ 未验证，落地后回填。各文件内有详细口径；未标注者为状态未核、待回填。

### 模板（复制到目标仓库改）

- [AGENTS.md 模板](templates/AGENTS.md) 🟡 与任务卡三件套同批使用、agent 执行零越界为间接证据，模板本身未经单独验证；2026-12-18 按第六洞瘦身（删目录地图、只留指针），瘦身版未 A/B
- [结构化需求单模板](templates/requirement-sheet.md) 🟡 需求阶段本体消歧五步（收话术→抽实体→定关系→列情形矩阵→验消歧），产物四件套+验收引用；逆向试跑部分验证（2026-12-16，样本 T-146，矩阵 vs 60 条评测期望一致率 100%），尚未前瞻验证，依据 [discussions/2026-12-16-requirement-ontology.md](../discussions/2026-12-16-requirement-ontology.md)，试跑记录 [discussions/2026-12-16-requirement-sheet-trial.md](../discussions/2026-12-16-requirement-sheet-trial.md)
- [规格模板](templates/spec.md) ⬜ 未验证（无实跑证据，落地后回填）
- [任务卡模板](templates/task-card.md) ✅ allowed_paths + verify_commands + Acceptance Criteria
- [Constitution 模板](templates/constitution.md) ⬜ 不可违背的原则：原则/为什么/怎么验/例外四件套
- [ADR 模板](templates/adr.md) ⬜ 架构决策记录：备选方案、后果、复审触发
- [度量周报模板](templates/metrics-weekly-report.md) 🟡 三数口径 fixture 验算通过，真实基线已出（W51：审查耗时中位 0.1h、P90 6.3h，n=23，2026-12-20 真跑），趋势待多周积累

### 指南与清单

- [评测集设计指南](eval-design-guide.md) ✅ 情形覆盖、误放行优先、防假绿；60 条已合并并接真实判定引擎（T-146，PR #22），误放行 0%、召回/引用 100%；扩到 100 条未验证；含模型升级回归门禁规矩 🟡 未验证（换模型/改 Prompt/改检索参数触发全量回归+Shadow，2026-12-23 入规矩，待首次真实触发实测）
- [AI 一审检查清单](ai-review-checklist.md) ⬜ 越界/规格/测试真伪/安全，含审查 agent 提示词骨架；影子层规矩与试点（只建议不裁决、20 PR 只记录）见 [discussions/2026-12-18-ai-review-shadow.md](../discussions/2026-12-18-ai-review-shadow.md)，本清单为影子层试点输入之一，试点出数后回填两处状态
- [CI 门禁 workflow 示例](workflows/ci-gates.yml) ✅ 已实跑：evals/gitleaks/dependency-allowlist/semgrep 四项均已绿（semgrep 70 项逐项分诊后 PR #23 合并，合并后 main 已核 CI #137 与 Gates #31 全绿，2026-12-16），Action 固定 SHA、gitleaks 权限已实跑修正；注意模板中 dependency-allowlist job 为占位 echo，落地须替换为真实比对脚本，见 [discussions/2026-12-15-semgrep-gate-lesson.md](../discussions/2026-12-15-semgrep-gate-lesson.md)；后加的 `context-budget` 警告 job 🟡 本地自测与 YAML 解析通过；本仓自检 CI（`.github/workflows/self-check.yml`，断链+上下文预算+双向自测）已于 2026-12-20 首跑绿（Actions run success），样本项目侧警告 job 定标前不阻断（continue-on-error），定标验证后才升硬门禁
- [落地节奏与检查清单](rollout-checklist.md) ⬜ 未验证（节奏为推断，落地后回填）
- [政务/企业强约束护栏](guardrails.md) 🟡 可选叠加层，非通用核心；官方依据已逐条核实（2026-12-15），未落地实跑
- [上下文工程指南](context-engineering.md) ⬜ 第六洞：五条规矩+常驻文件骨架+轻门禁说明；脚本 [tools/context-budget-check.py](tools/context-budget-check.py) 🟡 本地自测红/绿双向通过（含 --json 可解析与退出码、带理由豁免降 WARN、空理由不豁免、预算/自动生成标记不豁免），已入本仓自检 CI 实跑绿（2026-12-20），语义收益与预算数值待样本仓 A/B
- [派活效率规矩](dispatch-efficiency.md) 🟡 未验证：单切片以一个 PR 为限超量必拆、能并行不许串行、任务卡必填预计时长/并行组/汇报节点、静默超 20 分钟查状态超 40 分钟改派或拆小、每合并一个 PR 即阶段汇报；源于 2026-12-25 一次实证（[复盘](../discussions/2026-12-25-dispatch-efficiency.md)），20/40 分钟阈值暂定待后续数据校准，非已验证定论
- [Markdown 断链检查工具](tools/link-check.py) 🟡 零依赖，扫 .md 相对链接（忽略外链/纯锚点/代码示例，断链逐条报文件:行号）；本地自测红/绿双向通过、全仓扫描无断链，未入 CI 实跑
- [本体触发评估检查工具](tools/ontology-trigger-check.py) 🟡 零依赖，硬门禁查任务卡「本体触发评估」声明（C-13：走五步附需求单链接/不走写理由/豁免写理由+到期回收，缺声明、占位符未填、豁免过期判红）；本地自测 11 组样本红/绿双向通过，未入 CI 实跑（待补 self-check 一行）
