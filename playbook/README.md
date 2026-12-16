# 工程化落地手册（可直接使用）

本目录只放能直接拿去用的东西：模板、流水线定义、门禁清单。讨论与调研在 `../discussions/`。

## 三件套：工件、流水线、门禁

### 工件层（仓库里放什么）

```
repo/
├── AGENTS.md            # 200 行内地图：怎么构建、怎么测、边界在哪
├── docs/
│   ├── constitution.md  # 不可违背的原则
│   ├── specs/           # 每功能一份规格：行为+验收+非目标
│   └── decisions/       # ADR，一条一文件
├── tasks/               # 任务卡：目标、allowed_paths、验收命令
├── evals/               # 评测集，版本化管理
└── .github/workflows/   # CI 门禁
```

原则：规格与评测集进仓库、走 PR 评审，与代码同等地位。它们是给 agent 的合同。

### 流水线层（一个任务怎么走完）

1. **立项**：人写规格（做什么/不做什么/怎么算对），拆任务卡，带 `allowed_paths` 与验收命令。
2. **执行**：agent 在独立 worktree/分支，只改允许路径；先跑评测基线，再改代码。
3. **自检**：跑通任务卡验收命令并贴结果才算交付。测试文件不在 allowed_paths 内，防改测试凑绿。
4. **审查**：AI 一审（边界/规格一致性/安全模式），人终审只看 diff 是否越界、评测结果、风险点。
5. **合并发布**：CI 服务端复跑同一套门禁；合并后 flag 默认关，灰度开，一键回滚。

### 门禁层

- **硬门禁**（不过不能合）：构建、类型、lint、单测、SAST、密钥扫描、依赖白名单、评测核心指标。
- **软门禁**（警告+人判）：覆盖率变化、PR 体积、AI 审查意见。
- **度量三数**（每周）：审查耗时、返工率、缺陷逃逸率。不看生成行数与自报提速。

## 复利原则

**本次投入应降低下一次同类工作的成本或风险，且自动生效、不依赖任何人记得。** 三层：门禁复利（验证成本随门禁累积下降）、知识复利（踩坑沉淀为模板/清单/规矩）、信任复利（证据越全，授权范围越大，并行越快）。

取舍规则：**不能沉淀成门禁、模板或规矩的一次性努力，优先级自动降一档**；沉淀形态能做成门禁的不停留在规矩；降门槛凑绿是反复利，禁止。复利是否真实发生看度量三数趋势，不看文档数量。

依据与实证：[discussions/2026-12-16-compounding.md](../discussions/2026-12-16-compounding.md)；入宪条目见 constitution 模板 C-11。

## 模板与指南

验证状态标注：✅ 已在 ontology-base 实跑/合并；🟡 本地已验证、未合入或真实数据未验证；⬜ 未验证，落地后回填。各文件内有详细口径。

### 模板（复制到目标仓库改）

- [AGENTS.md 模板](templates/AGENTS.md) ✅ 任务卡三件套同批验证，agent 执行零越界
- [结构化需求单模板](templates/requirement-sheet.md) ⬜ 需求阶段本体消歧五步（收话术→抽实体→定关系→情形矩阵→验消歧），产物四件套+验收引用；未验证待试跑，依据 [discussions/2026-12-16-requirement-ontology.md](../discussions/2026-12-16-requirement-ontology.md)
- [规格模板](templates/spec.md)
- [任务卡模板](templates/task-card.md) ✅ allowed_paths + verify_commands + Acceptance Criteria
- [Constitution 模板](templates/constitution.md) ⬜ 不可违背的原则：原则/为什么/怎么验/例外四件套
- [ADR 模板](templates/adr.md) ⬜ 架构决策记录：备选方案、后果、复审触发
- [度量周报模板](templates/metrics-weekly-report.md) 🟡 三数口径 fixture 验算通过，真实基线待导出

### 指南与清单

- [评测集设计指南](eval-design-guide.md) 🟡 情形覆盖、误放行优先、防假绿；30 条已合并，60 条本地实跑
- [AI 一审检查清单](ai-review-checklist.md) ⬜ 越界/规格/测试真伪/安全，含审查 agent 提示词骨架
- [CI 门禁 workflow 示例](workflows/ci-gates.yml) ✅ 已实跑：evals/gitleaks/dependency-allowlist/semgrep 四项均已绿（semgrep 70 项逐项分诊后 PR #23 合并前 6/6 checks 全绿；合并后 main 全绿待核），Action 固定 SHA、gitleaks 权限已实跑修正，见 `discussions/2026-12-15-semgrep-gate-lesson.md`
- [落地节奏与检查清单](rollout-checklist.md)
- [政务/企业强约束护栏](guardrails.md)
