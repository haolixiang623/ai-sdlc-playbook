# 参与贡献

本仓库是 AI 时代软件开发全流程最佳实践：方法论与门禁，通用、不绑定业务场景。
贡献前请先读 [README.md](README.md) 与 [discussions/README.md](discussions/README.md)。

## 基本规矩

1. **discussions 先行**：新结论先以讨论稿进 `discussions/`（按日期命名），
   吵清楚、验证后再沉淀进 `playbook/`。直接改 playbook 模板/门禁的 PR，
   请在描述里链接对应的讨论稿或说明依据。
2. **证据标注**：每条主张标明是**实证**（附来源链接与日期）、**厂商口径**
   还是**推断**。没验证的如实标「未验证」，推断不许写成结论；
   引用数字必须附来源，无来源的数字不进仓库。
3. **自检 CI 必须绿**：PR 的 self-check（断链检查 + 上下文预算检查）不过不合并。
   本地可先跑：

   ```bash
   python3 playbook/tools/link-check.py .
   python3 playbook/tools/context-budget-check.py --self-test
   ```

4. **模板保持通用**：`playbook/` 内不写具体项目名与业务领域词；
   需要举例时标注「填充示例」，骨架与验收标准保持领域无关。
5. **硬门禁不降门槛凑绿**：检查红了改内容，不改检查口径；
   确需调整门禁范围的，单独开 PR 写明理由。

## 流程

开 issue 讨论 → discussions 落稿 → PR（小步、单一主题）→ CI 绿 → 合并。
不确定归哪区的，先开 issue。
