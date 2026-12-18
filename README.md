# 铸剑行动 · AI 时代软件开发全流程最佳实践

从规划需求到功能上线、持续构建：业界最佳实践、工程落地方案与依据溯源。

**核心结论：生成便宜，验证稀缺。** 瓶颈从写代码转移到验证正确——规格、检查、门禁、灰度决定成败。

## 两个区，分开维护

### 📐 playbook/ — 工程化，可直接使用
模板、流水线、门禁、检查清单。拿去就能用，不含讨论。
→ [playbook/README.md](playbook/README.md)

### 💬 discussions/ — 讨论与调研
全流程讨论、深度调研报告、主张—依据对照。结论先在这里吵清楚，验证后再沉淀进 playbook。
→ [discussions/2026-12-15-full-process.md](discussions/2026-12-15-full-process.md)
→ [discussions/research-2026-12-15.md](discussions/research-2026-12-15.md)
→ [discussions/2026-12-16-compounding.md](discussions/2026-12-16-compounding.md)（复利原则）
→ [discussions/2026-12-16-requirement-ontology.md](discussions/2026-12-16-requirement-ontology.md)（需求阶段本体五步）
→ [discussions/2026-12-16-requirement-sheet-trial.md](discussions/2026-12-16-requirement-sheet-trial.md)（需求单逆向试跑）
→ [discussions/2026-12-15-fake-green.md](discussions/2026-12-15-fake-green.md)（防假绿）
→ [discussions/2026-12-15-semgrep-gate-lesson.md](discussions/2026-12-15-semgrep-gate-lesson.md)（门禁降级教训）
→ [discussions/2026-12-15-landing-log.md](discussions/2026-12-15-landing-log.md)（落地日志）
→ [discussions/2026-12-15-eval-engine-probe.md](discussions/2026-12-15-eval-engine-probe.md)（评测判定接真实引擎探查结论）
→ [discussions/2026-12-18-context-engineering.md](discussions/2026-12-18-context-engineering.md)（第六洞立洞决策：上下文工程，未 A/B）

## 维护方式
持续挖掘新证据，按日期追加到 discussions/；主张与依据一一对应，区分实证、厂商宣称与推断；成熟结论再升级进 playbook/。
