# Codex 协作与专业技能

[全局约定](codex/AGENTS.md) · [跨机器部署](codex/PORTABILITY.md) · [来源与许可](SOURCES.md)

**目标明确就直接工作。** 新会话无需预读固定技能或补选场景与模式。用户可以只指定一种协作方式，也可以直接描述任务。按需要查阅相应能力，范围清楚的小任务无需展开完整工作流。

本仓库保留 32 个名称。下列 25 项可由任务按需匹配，另有 7 项只在点名时调用。其中 2 项为兼容入口。无需按表格顺序加载。未找到有用的技能时直接使用已有工具与专业判断。

## 按任务选取

| 当前需要 | 入口与职责 |
|---|---|
| 多阶段工作 | [steady-progress](skills/steady-progress/SKILL.md) 处理恢复、版本核对和交接。需要磁盘计划、并行任务记录或绑定时用 [planning-with-files](skills/planning-with-files/SKILL.md) |
| 调整协作 | [scene-mode-collaboration](skills/scene-mode-collaboration/SKILL.md) 适用于用户指定成长、穷举、爆破或希望设计协作方式时 |
| 工程与研究代码 | [reviewing-code-modularity-skill](skills/reviewing-code-modularity-skill/SKILL.md) 审查架构与模块边界。[research-code-style](skills/research-code-style/SKILL.md) 处理研究脚本、数值变换和可复现性 |
| 多阶段科研与方法演化 | [research-cycle](skills/research-cycle/SKILL.md) 协调科研全程、限时探索和长时实验验收。[research-iteration](skills/research-iteration/SKILL.md) 从已有结果判断方法边界，推演下一版 |
| 研究问题与文献 | [hypothesis-generation](skills/hypothesis-generation/SKILL.md) 提出可区分的假说。[paper-lookup](skills/paper-lookup/SKILL.md) 找论文和核对记录。[literature-review](skills/literature-review/SKILL.md) 做跨来源综合 |
| 实验与数据 | [experiment-plan](skills/experiment-plan/SKILL.md) 规划比较、消融和预算。[experimental-design](skills/experimental-design/SKILL.md) 设计随机分配、分块和独立重复。[datalad](skills/datalad/SKILL.md) 管理 DataLad 数据内容与运行来源 |
| 分析和推断 | [exploratory-data-analysis](skills/exploratory-data-analysis/SKILL.md) 查数据质量与描述性分布。[statistical-analysis](skills/statistical-analysis/SKILL.md) 估计效应、不确定性及检验 |
| 科学评价 | [scientific-critical-thinking](skills/scientific-critical-thinking/SKILL.md) 质疑具体主张或方法。[peer-review](skills/peer-review/SKILL.md) 负责正式审稿和内部预审 |
| 科研写作 | [scientific-writing](skills/scientific-writing/SKILL.md) 是论文和科研报告的通用写作入口。短句修改可直接给出改文，复杂修稿按需参考专业材料 |
| 研究图与参考风格 | [scientific-visualization](skills/scientific-visualization/SKILL.md) 处理数值图表。[academic-diagram](skills/academic-diagram/SKILL.md) 处理方法与概念示意。[reference-style-alignment](skills/reference-style-alignment/SKILL.md) 对照用户指定的样稿、图片、数据图或幻灯片 |
| 文档与汇报 | [pdf](skills/pdf/SKILL.md) 提取、生成与检查 PDF。[presentation-making](skills/presentation-making/SKILL.md) 设计叙事和内容。[slides](skills/slides/SKILL.md) 制作或修改可编辑 PPTX。[slidev](skills/slidev/SKILL.md) 处理明确需要网页幻灯片或交互代码演示的任务 |

## 点名调用

这些名称保留在原位置，使用 `$技能名` 明确指定。相关专业参考也可由相应工作流按具体问题查阅。

| 用途 | 专项入口 | 兼容入口 |
|---|---|---|
| 访谈式追问 | [grilling](skills/grilling/SKILL.md) | [grill-me](skills/grill-me/SKILL.md) 沿用同一套规则 |
| 代码架构专项 | 通用入口为上表中的模块审查 | [improve-codebase-architecture](skills/improve-codebase-architecture/SKILL.md) 复用模块审查 |
| 检查工程实现中的多余复杂度 | [stop-that-shit](skills/stop-that-shit/SKILL.md) | — |
| 精简决策文稿 | [stss](skills/stss/SKILL.md) | — |
| 深入调整学术语气 | [academic-voice](skills/academic-voice/SKILL.md) | — |
| 专项 IEEE 润色 | [ieee-polishing](skills/ieee-polishing/SKILL.md) | — |

显式调用约束由各包的 `agents/openai.yaml` 声明。技能清单是能力索引，执行范围仍由当前任务、项目约定及实际权限决定。
