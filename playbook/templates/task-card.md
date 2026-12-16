# 任务卡：<标题>

> 用法：复制到目标仓库 `tasks/T-<编号>-<slug>.md`，删掉本说明。

- 追溯：REQ-YYYY-NNN / SPEC-<slug>
- 执行 agent：<名称/模型>；终审人：<实名>；PR：<#编号，合并后回填>
- allowed_paths：
  - `src/<...>`
  - `docs/<...>`
- 禁止修改：`tests/`、`evals/`（改动走单独 PR）、`.github/workflows/`（人工通道）、`docs/constitution.md`（修宪单独 PR）

## 目标
<一句话，一个可验证的 PR 能装下>

## Acceptance Criteria（验收标准）
- [ ] <可观察结果，逐条可判定；与规格/需求单条目对应>
- [ ] 沉淀物（C-11）：<门禁/模板/规矩链接，或明确声明一次性及理由；救火例外写补沉淀期限（48 小时内）>
- [ ] 涉及评测判定接入时：附假绿检查清单第 1、3、5 项结果（见 eval-design-guide）

## 验收命令 verify_commands（全部通过才算交付）
```bash
<build command>
<test command>
<eval command>
```

## 交付说明要求
- 改了什么 / 没改什么 / 风险点
- 验收命令输出与评测结果贴在 PR 描述（追溯链 REQ → 任务卡 → PR）
- 与规格不一致处显式标注
