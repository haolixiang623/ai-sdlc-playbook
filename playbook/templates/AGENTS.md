# AGENTS.md（模板，控制在 200 行内）

## 项目一句话
<这个仓库做什么、给谁用>

## 怎么构建与测试
- 构建：`<command>`
- 单测：`<command>`
- 评测：`<command>`（核心指标门槛见 evals/README）
- Lint/类型：`<command>`

## 目录地图
- `src/`：<说明>
- `docs/specs/`：功能规格，先读再改
- `tasks/`：任务卡，执行前确认 allowed_paths
- `evals/`：评测集，只读，改动走单独 PR 人审
- `docs/constitution.md`：不可违背的原则，与本文件冲突时 constitution 优先
- `docs/requirements/`：结构化需求单；`docs/decisions/`：ADR

## 硬边界（不可违背）
- 只改任务卡 allowed_paths 内的文件
- 不改测试凑绿；测试与评测集改动单独 PR
- 不引入白名单外依赖；新依赖先说明理由等人批
- 不提交密钥、真实数据；示例数据必须合成/脱敏
- 涉及删除、发布、对外发送的动作，先停下等人确认
- 不改 `.github/workflows/`（人工通道）与 constitution（修宪单独 PR）

## 交付标准
- 验收命令全部跑通并贴出结果
- 说明改了什么、没改什么、风险点
- 与规格不一致处显式标注，不自行发挥
