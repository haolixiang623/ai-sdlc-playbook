# 任务卡：<标题>

- 追溯：REQ-YYYY-NNN / SPEC-<slug>
- allowed_paths：
  - `src/<...>`
  - `docs/<...>`
- 禁止修改：`tests/`、`evals/`（改动走单独 PR）

## 目标
<一句话，一个可验证的 PR 能装下>

## 验收命令（全部通过才算交付）
```bash
<build command>
<test command>
<eval command>
```

## 交付说明要求
- 改了什么 / 没改什么 / 风险点
- 验收命令输出贴在 PR 描述
- 与规格不一致处显式标注
