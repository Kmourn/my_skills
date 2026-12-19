# Codex 协作与专业技能

[全局约定](codex/AGENTS.md) · [跨机器部署](codex/PORTABILITY.md) · [来源与许可](SOURCES.md)

保留 19 个入口，17 个按需匹配，2 个点名调用。直接说明目标即可。需要特定协作方式时可指定成长、穷举或爆破，无需补齐场景与模式。

## 按需使用

| 任务 | 入口 |
|---|---|
| 约定协作方式 | [scene-mode-collaboration](skills/scene-mode-collaboration/SKILL.md) 解释模式、分工与交接 |
| 调用外部子智能体 | [antigravity-collaboration](skills/antigravity-collaboration/SKILL.md) 通过 Antigravity CLI 委派任务并续聊，默认使用 Gemini Neon (High) |
| 推进课题 | [research-cycle](skills/research-cycle/SKILL.md) 分配探索预算，验收长时实验，管理版本证据和跨会话交接 |
| 判断方法是否值得继续 | [research-iteration](skills/research-iteration/SKILL.md) 从失败样本、竞争假说和反例推导新方案 |
| 设计评测 | [experiment-plan](skills/experiment-plan/SKILL.md) 选择基准、横向对比、纵向消融、分组、随机化和预算 |
| 检索与综述 | [paper-lookup](skills/paper-lookup/SKILL.md) 核实论文及发表状态。[literature-review](skills/literature-review/SKILL.md) 综合多篇文献 |
| 分析数据 | [statistical-analysis](skills/statistical-analysis/SKILL.md) 检查数据质量、描述分布、估计效应与不确定性 |
| 审稿与写作 | [peer-review](skills/peer-review/SKILL.md) 评价证据、开展预审与审稿。[scientific-writing](skills/scientific-writing/SKILL.md) 处理科研写作、学术语气和 IEEE 专项修稿 |
| 科研绘图 | [academic-diagram](skills/academic-diagram/SKILL.md) 绘制架构和概念图。[scientific-visualization](skills/scientific-visualization/SKILL.md) 呈现实测数据 |
| 参照样稿创作 | [reference-style-alignment](skills/reference-style-alignment/SKILL.md) 提取参考特征，核对文本与视觉风格 |
| 编码与架构 | [research-code-style](skills/research-code-style/SKILL.md) 处理研究代码和数值语义。[reviewing-code-modularity-skill](skills/reviewing-code-modularity-skill/SKILL.md) 审查模块和接口 |
| 文档与汇报 | [pdf](skills/pdf/SKILL.md) 提取、制作和检查 PDF。[slides](skills/slides/SKILL.md) 设计汇报内容，制作并验收可编辑 PPTX |

## 点名使用

- [`$datalad`](skills/datalad/SKILL.md) 管理 DataLad 数据内容、计算来源与版本。
- [`$slidev`](skills/slidev/SKILL.md) 制作 Markdown 和 Vue 网页演示。
