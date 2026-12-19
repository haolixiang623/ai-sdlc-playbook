# 文件整理审计（2026-12-20）

> 状态：**已审核批准 2026-12-20，执行批落地中**（小修 F2/F4/F8 与 discussions 索引先行；自有 CI 走人工通道另批，CONTRIBUTING/SECURITY 待后续批）。
> 审计对象：本地副本全仓 30 个文件（根 README + LICENSE、discussions/ 13 篇、playbook/ 15 个），
> 远端 main 基线 b600ed8（新 README + MIT 已推）。

## 工具实跑结果（2026-12-20 本地）

- `playbook/tools/link-check.py.`：绿，扫描 27 个.md、70 条相对链接，无断链，退出码 0。
- `playbook/tools/context-budget-check.py --self-test`：SELF-TEST PASS（9 组：合规绿/违规红/
带理由豁免绿/空理由红/预算与自动生成不豁免/--json 可解析且退出码正确），退出码 0。
- 预算检查模板：`templates/AGENTS.md` 29 行/1261 字符 PASS，`templates/constitution.md`
113 行/3750 字符 PASS。

## 发现清单

### F1本仓没有自己的 CI —— 卖门禁的仓库自己没门禁
- 问题：根目录无 `.github/`，link-check 与 context-budget-check 只在本地手动跑，
未入 CI 实跑（playbook/README.md:80-81 如实标 🟡）。外部读者第一眼会问：
你们自己的仓库过自己的门禁吗？
- 证据：`ls -a` 仅 LICENSE/README/discussions/playbook；playbook/README.md:77,80,81。
- 建议：加最小 `.github/workflows/self-check.yml`：push/PR 跑 link-check +
context-budget-check 自测与模板预算检查。注意 workflows 路径需人工通道写入，
备好文件由维护者粘贴或授权后推送验证。
- 优先级：P1（信誉项，成本低）。

### F2度量模板状态标注已过期
- 问题：playbook/README.md:71 标「真实基线待导出」，但 W51 度量已真跑出数
（审查耗时中位 0.1h、P90 6.3h、n=23，2026-12-20）。标注滞后于事实，
与「证据说话」招牌相悖。
- 证据：playbook/README.md:71。
- 建议：改为 🟡「真实基线已出（W51，审查耗时中位 0.1h/P90 6.3h，n=23），
趋势待多周积累」；模板文件头如有同类表述一并核。
- 优先级：P1（小改，防过期声称）。

### F3根 README 只链 4 篇 discussions，其余 9 篇无索引入口
- 问题：新 README 结构节只链 requirement-ontology、compounding、
context-engineering、ai-review-shadow；fake-green、semgrep-gate-lesson、
landing-log 等 9 篇只能靠翻目录或 playbook/README 间接到达。
其中 `2026-12-15-full-process.md` 全仓无任何文件链接它（真孤儿）。
- 证据：README.md 结构节 4 条 discussions 链接；全仓 grep 文件名，
full-process 零引用。
- 建议：discussions/ 加 `README.md` 索引（按日期+一句话主题+状态），
根 README 链它；或根 README 补「全部讨论」折叠列表。前者更抗增长。
- 优先级：P2。

### F4playbook 内仍多处直呼样本项目名，与根 README 口径不一致
- 问题：根 README 已去项目名、只说「真实项目」；但 playbook 内
ontology-base 出现于 templates/adr.md:5、constitution.md:5、
metrics-weekly-report.md:3、workflows/ci-gates.yml:1、README.md:61、
eval-design-guide.md:3,9、ai-review-checklist.md:5。
模板是要复制到别人仓库的，带具体项目名与 PR 号显得是内部文档。
- 证据：见上行号（grep 实测）。
- 建议：模板与 workflow 文件头改「样本项目」通用表述，PR 号等证据细节
保留在 discussions/ 与 playbook/README 的验证状态里（证据可溯源不丢）。
eval-design-guide 的示例场景已标注清楚，可保留但同样去项目名。
- 优先级：P2（对外观感；注意别把证据链删没）。

### F5领域词：playbook 基本干净，guardrails 是有意保留的可选层
- 问题：扫描政务/事项/材料：playbook 内命中集中在 guardrails.md
（标题即「政务/企业强约束护栏」，文件头明示可选叠加层、非通用核心，
属有意保留）、eval-design-guide（文件头明示示例场景填充）、
requirement-sheet.md:9（标注「示例填充」）。未发现未标注泄漏。
discussions/ 内领域词多为历史实证记录，属证据本色，不建议清洗。
- 证据：playbook/guardrails.md:1,3；eval-design-guide.md:3；
templates/requirement-sheet.md:9。
- 建议：不动作；仅 F4 去项目名时顺带复核。guardrails 是否继续放 playbook
还是挪 discussions 附录，留维护者定性（它有官方依据表，价值在 playbook）。
- 优先级：无动作（记录在案）。

### F6命名不一致一处
- 问题：discussions/ 12 篇为 `YYYY-MM-DD-主题.md`，唯
`research-2026-12-15.md` 前缀倒置，且被多处链接引用
（constitution.md:5、ai-review-checklist.md:5 等）。
- 证据：discussions/ 目录清单。
- 建议：改名 `2026-12-15-research.md` 并同步修链接（link-check 兜底）；
或接受现状。改名收益小、动链接面中等，倾向顺手改、单独一批。
- 优先级：P3。

### F7两篇 12-15 落地文档主题相近，易混
- 问题：`2026-12-15-landing-log.md`（第一天落地日志）与
`2026-12-15-landing-and-usage.md`（五洞定义+使用方式）标题相近、
都被引用（后者是五洞定义源，playbook/README.md:43 链它）。
不是重复，是「日志 vs 定义」分工，但新读者易混。
- 证据：两文件头 8 行；playbook/README.md:43。
- 建议：不合并（历史记录保真）；在 F3 的 discussions 索引里用一句话
区分两者即可。
- 优先级：P3（随 F3 一并解决）。

### F8AI 评审两件套关系未在索引层说清
- 问题：playbook/ai-review-checklist.md（⬜ 未验证）与
discussions/2026-12-18-ai-review-shadow.md（影子层草案、试点已批准）
是同一主题的「清单 vs 影子层规矩」，但 playbook/README.md:76 只标
前者未验证，未指向影子层试点；根 README 只链后者。
- 证据：playbook/README.md:76；README.md 验证状态节。
- 建议：playbook/README 该行补「影子层试点见 discussions/…-ai-review-shadow.md，
清单为试点输入之一」；试点出数后回填两处状态。
- 优先级：P2（小改，防读者以为 AI 评审没下文）。

## 顶级开源项目文件惯例对照（冷评估）

| 惯例文件 | 现状 | 评估 |
|---|---|---|
| README / LICENSE | ✅ 刚补齐（MIT） | 门面齐了 |
| 自有 CI（.github/workflows） | ❌ 无 | **值得加**（F1）：本项目卖点就是门禁，自证成本最低、收益最高 |
| CONTRIBUTING.md | ❌ 无 | **值得加**，但写短版：一页纸讲清分区规矩（结论先进 discussions、验证后进 playbook）、主张须附依据/标推断、PR 要求。README 已有「欢迎 issue 与 PR」，没规矩会收到无依据的 PR |
| CHANGELOG.md | ❌ 无 | **暂缓**：目前无版本发布概念，discussions 按日期即是变更史；等出现「模板包 v1.0」式发布再加，现在加是维护负担 |
| Issue/PR 模板 | ❌ 无 | **暂缓**：外部贡献者尚为零，先加 CONTRIBUTING；真有外部 PR 再上模板，过早是过度工程 |
| CODE_OF_CONDUCT.md | ❌ 无 | **暂缓**：单人维护期收益低；社区规模起来再补（GitHub 一键生成） |
| SECURITY.md | ❌ 无 | **可加短版**：本仓含 CI 门禁示例与脚本，报告漏洞渠道一行话即可；与 CONTRIBUTING 同批成本低 |
| 英文 README | ❌ 无 | **值得考虑**：目标若是顶级开源，英文版是传播门槛；但双语维护会漂移，建议先中文定稿稳定、英文版标「以中文为准」或等内容冻结一版再译。维护者拍板 |

冷结论：现在真正值得加的只有三件——自有 CI、短版 CONTRIBUTING、短版 SECURITY；
CHANGELOG/模板/CoC 此刻都是过度工程，等外部贡献真实出现再补不迟。
英文 README 是战略选择，不是文件整理，单独拍板。

## 建议执行批次（待批准）

1. 批一（小改+信誉）：F2 过期标注、F8 交叉链接、F4 模板去项目名。
2. 批二（新文件）：F1 自有 CI（workflows 人工通道）、CONTRIBUTING 短版、SECURITY 短版。
3. 批三（结构）：F3 discussions 索引（含 F7 区分说明）、F6 改名。
