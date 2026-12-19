# 铸剑行动 · AI-SDLC Playbook

**给 AI 干活立一套规矩：让它写代码又快又不出错，而且越干越省力。**

AI 写代码已经很快了。瓶颈不再是「写不出来」，而是「写出来的对不对、谁来验」。
一句话：**生成便宜，验证稀缺。** 本项目补的就是验证这一环——从需求、规格、编码 Agent
到持续构建交付，一套可直接套用的方法论、模板与门禁。

不绑定任何业务场景。所有规矩先在一个真实项目上跑通、合并、实测，再沉淀进本仓库。

## 六个洞，逐个堵

| # | 洞 | 防什么 | 怎么堵 |
|---|----|--------|--------|
| 1 | 评测门禁 | AI 自说自话「改好了」 | 先出考卷再干活；改完自动跑评测集，答错不许合并 |
| 2 | CI 门禁 | 本地漏检、假绿 | 服务器端复跑测试 + 安全扫描 + 密钥检查，不过不能合并 |
| 3 | 追溯链 | 出问题找不到源头 | 每个改动可查：哪个需求、哪张任务卡、哪个 PR |
| 4 | 部署 ≠ 发布 | 一发布全量翻车 | 上线先关开关，灰度打开，出问题一键关 |
| 5 | 度量三数 | 自我感觉良好 | 每周只看三个数：审查等待、返工率、缺陷逃逸率 |
| 6 | 上下文工程 | 喂太多资料，AI 被带偏还烧 token | 常驻只给一页纸 + 指针，按需检索，不塞整本手册 |

## 两条贯穿原则

- **复利**：每次踩坑必须沉淀成门禁、模板或规矩，下次自动生效；
  不能沉淀的一次性努力降一档优先级。目标是同类错误只犯一次。
- **证据说话**：每条主张标明是实测、厂商口径还是推断；
  没验证的如实标「未验证」，推断不许写成结论。硬门禁不降门槛凑绿——
  扫描告警逐项分诊，真阳性改代码，误报在代码处写明理由。

## 快速开始

1. 复制 `playbook/templates/AGENTS.md` 到你的仓库根目录，填项目信息——
   这是给编码 Agent 的常驻一页纸。
2. 复制 `playbook/templates/constitution.md`，把不可妥协的红线写进去。
3. 复制 `playbook/workflows/ci-gates.yml` 到 `.github/workflows/`，
   按你的技术栈调整命令。
4. 派活给 Agent 前，用 `playbook/templates/task-card.md` 写任务卡：
   限定能改哪些文件、验收命令是什么、上下文怎么供给。
5. 每周用 `playbook/templates/metrics-weekly-report.md` 回填度量三数。

配套小工具（零依赖，Python 标准库）：

- `playbook/tools/context-budget-check.py` — 检查常驻上下文文件是否超预算，
  支持 `--json` 输出与带理由豁免，含红/绿自测。
- `playbook/tools/link-check.py` — 检查 Markdown 相对链接是否断链。

## 仓库结构

```
playbook/       工程化产物，拿去就能用：模板、门禁、工具、检查清单
discussions/    讨论与调研：结论先在这里吵清楚，验证后再沉淀进 playbook
```

- 入口：[playbook/README.md](playbook/README.md)
- 需求阶段五步（收话术 → 抽实体 → 定关系 → 情形矩阵 → 验消歧）：
  [discussions/2026-12-16-requirement-ontology.md](discussions/2026-12-16-requirement-ontology.md)
- 复利原则：[discussions/2026-12-16-compounding.md](discussions/2026-12-16-compounding.md)
- 上下文工程（第六洞）：[discussions/2026-12-18-context-engineering.md](discussions/2026-12-18-context-engineering.md)
- AI 评审影子层（只建议、不裁决，永不作阻断门禁）：
  [discussions/2026-12-18-ai-review-shadow.md](discussions/2026-12-18-ai-review-shadow.md)

## 验证状态（诚实标注）

- 五洞已在真实项目上落地合并并实跑：存量债清零、安全扫描告警逐项分诊、
  评测集与 CI 门禁全绿、度量三数已出真实基线。
- 第六洞上下文工程：轻门禁红/绿自测通过；「指针式按需检索」定为默认供给方式
  （试点预载 525 vs 16,719 字符、两臂任务均一次通过），
  成功率收益**未做正式 A/B 验证**，如实标注。
- AI 评审影子层：草案已立，试点进行中（只记录不展示，攒够样本再决定去留）。

## 维护方式

持续挖掘业界新证据，按日期追加到 `discussions/`；主张与依据一一对应，
区分实证、厂商宣称与推断；成熟结论再升级进 `playbook/`。
欢迎 issue 与 PR 讨论——请附依据，推断请标明是推断。

## 许可证

[MIT](LICENSE)
