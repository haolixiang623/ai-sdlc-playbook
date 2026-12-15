# 落地日志：铸剑行动第一天（2026-12-15）

## 落地了什么

1. **T-141 评测集可执行门禁**（PR #11 合并）：30 条合成评测、run-evals 运行器、verify-task 集成。指标：误放行率 0%、召回 100%、引用 100%。防假绿双向验证（改错期望报红、规则回归报红）。
2. **T-142 CI 服务端门禁**（PR #12 合并）：gates.yml 四 job（评测复跑/Semgrep/gitleaks/依赖白名单）。首跑教训见下。
3. **存量债清理**（PR #13）：backend Ruff 223→0、frontend 2 个测试对齐 UI 改版。CI 本身是红的时，门禁形同虚设——先清债再谈门禁。
4. **后三个洞拆卡**：T-143 追溯链、T-144 部署≠发布（先审计存量 canary 后编码）、T-145 度量三数。

## 教训

- **workflows 权限边界**：GitHub App 无 `.github/workflows/` 写权限（防 CI 篡改），workflow 文件只能仓库所有者本人提交。设计 agent 流水线时把 workflow 变更单独走人工通道。
- **Semgrep 扫自己**：gates.yml 里 Action 用可变 tag 被自家 Semgrep 规则拦下。门禁文件本身也要过门禁：Action 固定完整 SHA。
- **gitleaks 权限**：PR 扫描需要 `pull-requests: read`，缺了不是报密钥而是直接 403 失败。权限声明要一次给全。
- **GitHub 限流**：连接器逐文件拉取大仓库（578 文件）极易 429。串行、间隔、断点续拉、缓存目录列表；并行拉取是自杀。本地副本不完整时明确标注「未见≠不存在」。
- **写审批是硬闸门**：即使所有者口头给「最高权限」，连接器写操作仍逐次弹审批卡，超时即不执行。批量推送（多文件一次审批）是降低摩擦的关键。
- **评测同源问题**：判定逻辑与规则同源时召回率恒高，指标区分度要等接真实引擎。口径先行、实现可换，文档里显式标注。
- **测试文案漂移**：frontend 2 个失败都是 UI 改版后测试没跟上。文案断言用正则、菜单项先展开再点，超时给足。

## 验证过的模板更新

- CI 门禁 workflow 模板已更新：Action 固定 SHA、permissions 含 pull-requests: read。（2026-12-15 晚补正：此条只证明模板按实跑教训修正过，不证明四 job 全绿——semgrep 步从未绿过，70 项 blocking 分诊中，见 `2026-12-15-semgrep-gate-lesson.md`。）
- 任务卡模板验证有效：allowed_paths + verify_commands + Acceptance Criteria 三件套，agent 执行零越界。
