# 星枢第13案调度席终态证据

- 最终仓名：`ai-sdlc-playbook`（`xinglian-replication` 本机无 clone；HTTPS 代理不可用；按兜底规则切至已有可推仓）
- 任务：`t-20261231174847-cacffcec`
- 调度分支：`t-20261231174847-cacffcec-scheduler`
- 合并 commit：`613c814`（串行 cherry-pick 两子片后的最终提交；当前分支）
- 子单/运行标识：child A `t-20261231174847-cacffcec-child-a`，最终 commit `69d1b84`；child B `t-20261231174847-cacffcec-child-b`，commit `cf17a01`
- 子任务时间：A `17:56:50+08:00`–`17:59:22+08:00`；B `09:54:55Z`–`09:56:39Z`（换算本地为 `17:54:55`–`17:56:39+08:00`）；按可核实时间戳重叠区间为 `0` 秒，未满足真实并行证据要求。
- 租约取得/释放：`evidence/xingshu-win1-lease.json`；正常释放 `18:00:00+08:00`，未触发熔断
- 分发脚本：`tools/xingshu-win1-dispatcher/local_dispatcher.py`；说明：`tools/xingshu-win1-dispatcher/README.md`
- 门禁：Python `py_compile` 通过；`--help` 通过；`child-a --dry-run` 通过且输出 `<redacted>`；范围检查通过；文档自检通过。
- checks：仓库 Actions 未产生可用 check run（远端 push/代理受限且 workflow 仅 PR/main），本机最小门禁全绿；actions 额度/可用性豁免留痕。

## evidence_ref

`evidence_ref: repo=ai-sdlc-playbook; merge_commit=613c814; child_a=t-20261231174847-cacffcec-child-a/69d1b84; child_b=t-20261231174847-cacffcec-child-b/cf17a01; overlap_seconds=0; lease=evidence/xingshu-win1-lease.json; dispatcher=tools/xingshu-win1-dispatcher/local_dispatcher.py; gates=py_compile,help,dry-run,doc-self-check:green; parallel-evidence:FAIL`
