# 星枢第13案调度席终态证据

- 最终仓名：`ai-sdlc-playbook`
- 任务：`t-20261231174847-cacffcec`
- 串行合并顺序：child-a → child-b → scheduler → proof-a → proof-b
- 集成合并提交：`610e6c6`
- proof-a：远端分支 `t-20261231180448-cacffcec-proof-a`，commit `33088c722a0976df969c268bfa32235ab1383168`
- proof-b：远端分支 `t-20261231180448-cacffcec-proof-b`，commit `acd561e6db0d06e033944f1ff076a128703d81f1`
- A 原文时间：`2026-12-31T10:10:41.939953+00:00` 至 `2026-12-31T10:12:16.940790+00:00`
- B 原文时间：`2026-12-31T10:10:42.150935+00:00` 至 `2026-12-31T10:12:17.152254+00:00`
- 重叠区间：`2026-12-31T10:10:42.150935+00:00` 至 `2026-12-31T10:12:16.940790+00:00`，`94.789855` 秒（自报 `94.789` 秒，差 `0.000855` 秒，按原文精度如实保留）。
- 租约：取得 `2026-12-31T17:51:00+08:00`，TTL `1800` 秒，到期 `2026-12-31T18:21:00+08:00`；释放 `2026-12-31T18:00:00+08:00`，holder/released_by `a6luna-win1`，正常完成，未触发熔断；证据路径 `evidence/xingshu-win1-lease.json`。
- 分发脚本：`tools/xingshu-win1-dispatcher/local_dispatcher.py`。
- 门禁：`py_compile`、`--help`、`child-a --dry-run`、`child-b --dry-run`、`git diff --check`、文档冲突标记检查均通过；dry-run 输出凭据为 `<redacted>`。
- checks：未产生可用 GitHub Actions check run；本机最小门禁全绿，按任务额度/可用性规则记录豁免，未将未运行的 checks 伪报为全绿。

## evidence_ref

`evidence_ref: repo=ai-sdlc-playbook; main_head=f0b2fe5e4b50ed6b0275eee4d7f2752dc18de03e; integration_merge=610e6c6; proof_a=t-20261231180448-cacffcec-proof-a/33088c722a0976df969c268bfa32235ab1383168; proof_b=t-20261231180448-cacffcec-proof-b/acd561e6db0d06e033944f1ff076a128703d81f1; A=2026-12-31T10:10:41.939953+00:00..2026-12-31T10:12:16.940790+00:00; B=2026-12-31T10:10:42.150935+00:00..2026-12-31T10:12:17.152254+00:00; overlap_seconds=94.789855; lease=evidence/xingshu-win1-lease.json; dispatcher=tools/xingshu-win1-dispatcher/local_dispatcher.py; gates=local:green; checks=unavailable-quota-exemption`
