# discussions 索引

讨论与调研区：结论先在这里吵清楚，验证后再沉淀进 [../playbook/](../playbook/README.md)。
状态口径：**已落地**＝结论已进 playbook 并实跑/合并；**试点中**＝已批准试点、数据积累中；
**待验证**＝已入仓但关键验证未做，标注如实保留。

## 2026-12-15 立项与五洞

- [research-2026-12-15.md](research-2026-12-15.md) — AI 时代软件开发全流程最佳实践调研报告，全部结论的依据源。状态：已落地（依据库）。
- [2026-12-15-full-process.md](2026-12-15-full-process.md) — 全流程六段讨论：每段 AI 改变了什么。状态：已落地（框架定稿）。
- [2026-12-15-landing-and-usage.md](2026-12-15-landing-and-usage.md) — 五洞定义与使用方式（补洞不推倒重来），是 playbook 六洞表前五洞的定义源。状态：已落地。
- [2026-12-15-landing-log.md](2026-12-15-landing-log.md) — 第一天落地日志：各洞实际合并了什么、指标多少。与上一条区别：这篇是「日志」（发生了什么），上一条是「定义」（规矩是什么）。状态：已落地（历史记录）。
- [2026-12-15-eval-engine-probe.md](2026-12-15-eval-engine-probe.md) — 探查评测判定能否接真实引擎，结论为当时不能、后建判定引擎。状态：已结案。
- [2026-12-15-fake-green.md](2026-12-15-fake-green.md) — 假绿识别：全绿不等于测到了真东西，检查清单已沉淀进评测指南。状态：已落地。
- [2026-12-15-semgrep-gate-lesson.md](2026-12-15-semgrep-gate-lesson.md) — 门禁降门槛未遂教训：硬门禁不降门槛凑绿的由来。状态：已落地。

## 2026-12-16 复利与需求五步

- [2026-12-16-compounding.md](2026-12-16-compounding.md) — 复利原则：一次性努力须沉淀成门禁/模板/规矩（constitution C-11）。状态：已落地。
- [2026-12-16-requirement-ontology.md](2026-12-16-requirement-ontology.md) — 需求阶段消歧五步方法论，产出结构化需求单。状态：待验证（逆向试跑部分验证，待真实功能变更前瞻试跑）。
- [2026-12-16-requirement-sheet-trial.md](2026-12-16-requirement-sheet-trial.md) — 需求单模板逆向试跑记录（情形矩阵 vs 评测期望一致率 100%）。状态：待验证（同上）。

## 2026-12-18 第六洞与 AI 评审影子层

- [2026-12-18-context-engineering.md](2026-12-18-context-engineering.md) — 立洞决策：上下文工程为第六洞（常驻一页纸+指针按需检索为默认）。状态：已落地，语义收益待验证（未 A/B）。
- [2026-12-18-context-ab-design.md](2026-12-18-context-ab-design.md) — 上下文供给 A/B 设计稿；试点后默认 B 方式已拍板，正式 A/B 降为可选。状态：待验证（等真实任务顺带分臂）。
- [2026-12-18-ai-review-shadow.md](2026-12-18-ai-review-shadow.md) — AI 代码评审影子层规矩：只建议不裁决、永不作阻断门禁。状态：试点中（20 PR 只记录不展示）。与 [../playbook/ai-review-checklist.md](../playbook/ai-review-checklist.md) 的关系：清单是「审什么」的执行件、本稿是「影子层怎么运行与判定去留」的规矩，清单为试点输入之一。

## 2026-12-20 停滞期整理与挖掘

- [2026-12-20-file-organization-audit.md](2026-12-20-file-organization-audit.md) — 全仓文件整理审计（8 项发现）。状态：已审核批准，执行批落地中。
- [2026-12-20-top-projects-mining.md](2026-12-20-top-projects-mining.md) — 世界顶级项目工程实践挖掘（8 候选，采纳试点 3）。状态：已审核批准，试点规矩落地中（🟡 未验证）。

## 2026-12-21 外部结论留痕

- [2026-12-21-ai-decision-engine.md](2026-12-21-ai-decision-engine.md) — AI 决策引擎方法论（Theo 与外部 agent 沟通结论整份留痕）。状态：待提炼，未入 playbook；文中案例数字未核实。
- [2026-12-23-decision-engine-distilled.md](2026-12-23-decision-engine-distilled.md) — 决策引擎三点提炼：运行时裁决层（候选第七洞）+ 决策单元四要素契约骨架 + 模型升级回归门禁。状态：2026-12-23 Theo 批准三项全按推荐——第七洞观察中、四要素已试填（缺口已记录，暂不进 templates）、模型升级回归门禁已入 playbook 规矩 🟡 未验证。
- [2026-12-23-requirement-sheet-t166-trial.md](2026-12-23-requirement-sheet-t166-trial.md) — 需求单五步前瞻试跑（真实任务卡样本：智能预约适配器）：矩阵空格 9 格、待业务确认判定 9 条。状态：试跑已启动 🟡，判定一致率与返工率未回填，不升级验证。

## 2026-12-27 交付面经验升华评估

- [2026-12-27-frontend-delivery-lessons-draft.md](2026-12-27-frontend-delivery-lessons-draft.md) — 单项目通用化改版 7 条经验升华评估：升华 5（菜单按用户任务/流程页真跑验收/部署 smoke 对账/入口真实性含空壳页）、观察 1（黑话黑名单扫描试点）、不升华 1（已有「别大爆炸」覆盖）。状态：已批准落地（2026-12-27，四条入 playbook 交付面节 🟡，未跨项目验证）。

## 2026-12-28 周挖掘借鉴判断

- [2026-12-28-weekly-mining-draft.md](2026-12-28-weekly-mining-draft.md) — 周报三项目冷判断：garak 借探针子集试点（对抗评测外部基线）、reverse-api-engineer 借存量对接方法+合规清单工具观察、agentic-awesome-skills 借目录/检索/计划预览形态不借数量。状态：待 Theo 审核，未入 playbook。

## 2026-12-28 派单验收证据

- [2026-12-28-acceptance-evidence-draft.md](2026-12-28-acceptance-evidence-draft.md) — 派单必填验收证据类型草案：编码认合并 commit/文档认落仓路径/评审认结论回写/部署认现网冒烟/调研认来源链接，口头 done 不认；含模板字段、机检两档、假证据识别与小任务豁免。状态：待 Theo 审核，未入 playbook。

## 2026-12-28 任务分级

- [2026-12-28-task-grading-draft.md](2026-12-28-task-grading-draft.md) — 任务分级草案：L0 批量免费档/L1 日常编码主力档/L2 攻坚强档/L3 裁决评审顶档低频，按能力档与成本档通用化不绑模型名；含每级判定标准与反例、失败升级规则（同级失败 2 次升一级、证据缺失与超时改派的区分）、与验收证据试点字段对齐、按级度量与冷评估风险。状态：待 Theo 审核，未入 playbook。

## 2026-12-29 外部最佳实践对照

- [2026-12-29-claude-code-best-practices-draft.md](2026-12-29-claude-code-best-practices-draft.md) — Claude Code 团队新版最佳实践（官方博客经转述、未核原文）11 条逐条对照：已覆盖 6、真缺口 4（deny 清单化/verify 执行件/交付前强制自检时序/常驻指令存量审计）、不借 1；四缺口各给最小试点与证伪条件。状态：待 Theo 审核，未入 playbook。

## 2026-12-30 旅程逐页核验

- [2026-12-30-journey-verification-draft.md](2026-12-30-journey-verification-draft.md) — 多角色旅程逐页核验草案（参议院第 5 案 D6-A）：假绿反模式（路由 200 但旅程断链）→ L0 存活/L1 语义机审/L2 轻量真机分层漏斗 → 通用矩阵与门禁 Schema（9 字段矩阵、路由反向对账、反 200 假绿断言契约、异常态与偏离备案、证据目录与敏感扫描）→ 防形式主义护栏 → 试点数据槽位空表 → 止损退出与入正文四件准入。状态：待实证，未入 playbook 正文。

## 2027-01-01 共享 Agent 团队对照

- [2027-01-01-multica-orca-draft.md](2027-01-01-multica-orca-draft.md) — Multica + Orca「全员共享 AI 研发团队」（微信文章经转述、未核原文）逐项对照：已覆盖 4（共享池/本地工作台/Squad 队长/需求三级）、真缺口 3（交接限轮补熔断盲区/交接包字段合并现有字段/五指标增补三数）、效率演算数字不作依据；三缺口各给最小试点与证伪条件。状态：待 Theo 审核，未入 playbook。

## 2027-01-02 Harness 效率报告对照

- [2027-01-02-minimax-code-harness-draft.md](2027-01-02-minimax-code-harness-draft.md) — MiniMax Code 技术报告（厂商自述、数字不作依据）逐项对照：已覆盖 3（效率定义/三层框架/注意力税）、真缺口 4（派活模板前缀冻结/目录驻留记账/回写指针化+语义 diff/证伪路线字段）、头条数字不作依据；四缺口各给最小试点与证伪条件。状态：待 Theo 审核，未入 playbook。

## 2027-01-02 pstack 工程套件对照

- [2027-01-02-pstack-draft.md](2027-01-02-pstack-draft.md) — pstack（cursor/plugins 仓一手已核、作者自述非实证）逐项对照：已覆盖 7（主管分工/经验封装形态/斩断滚雪球/模型分工等）、真缺口 7（playbook 路由/arena 竞选嫁接/interrogate 实证过滤/pause-pickup 模板/技能变更盲测/原则按需索引/验收视频载体，后两者弱）、不借 60 技能整库引入；各缺口给最小试点与证伪条件。状态：待 Theo 审核，未入 playbook。

## 2027-01-02 试点开测前置件

- [2027-01-02-pilot-kickoff-draft.md](2027-01-02-pilot-kickoff-draft.md) — 20 单试点开测前置件：playbook 路由表 v0（代码修复/功能开发/评审裁决/调研判断四类固定步骤逐字销账）、派活模板前缀冻结拆分规范（冻结段字节稳定+尾部可变段、缓存数据源待核标缺）、逐单记账表头（承接各并入缺口指标）、开测判定（前 5 单看记账完整率与回写复述率，省 token 只认实测）。状态：待 Theo 审核，未入 playbook。
