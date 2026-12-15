---
name: experimental-design
description: 在采集或运行前安排处理分配、独立重复、随机化、分块、因子组合及运行布局。适用于设计如何分配实验单位。基准与消融规划、已有数据的统计推断有各自入口。
allowed-tools: Read Write Edit Bash
license: MIT license
metadata:
  compatibility: Python >=3.10 for optional local helpers. randomization.py needs numpy and pandas. DOE generators additionally need pyDOE3.
  version: "1.4"
  skill-author: K-Dense Inc.
---

# 实验设计与分配

按问题选择设计建议、样本量依据或实际分配表。若只判断一种设计是否合适，无需生成完整排程。软件方法比较及预算可用 `experiment-plan`，效应估计、功效计算和模型诊断可用 `statistical-analysis`。

## 设计判断

- 明确要估计的差异或交互、处理条件、可行范围与结局。区分分配单位、独立重复和观察单位，保留嵌套、配对和重复测量关系。随机种子可以复现布局，同一对象的重复测量不能当作新增独立对象。
- 结合批次、位置、顺序、携带效应和难以改变的因素，选择适当的分层、随机化或受限布局。分配算法中的区组和实际实验批次可以不同。随机化在期望上平衡分配，具体样本仍需复核。
- 根据目标精度或有意义的效应、方差或相关性假设、预算与停止规则安排重复，指出仍待估计的量。若有中期查看或自适应修改，说明规则和对后续推断的影响。
- 交付布局时，核对真实单位对应关系、组合覆盖、模型可估性、混杂、可行范围和运行顺序。完整区组的平衡可能因截断而失效。复用现有记录，按需关联计划版本、标识、种子、工具版本和分析假设。实际执行和偏离另行记录。

## 按需查阅

| 问题 | 参考 |
|---|---|
| 简单、分块、分层或整群分配，以及批次和位置限制 | [随机化与分块](references/randomization_and_blocking.md) |
| 全因子与部分因子、筛选、响应面、空间填充及混杂 | [因子与 DOE](references/factorial_and_doe.md) |
| 重复测量、交叉设计、裂区、拉丁方和嵌套 | [设计类型](references/design_types.md) |
| 中期查看与自适应调整 | [序贯与自适应设计](references/sequential_and_adaptive.md) |

[随机化脚本](scripts/randomization.py) 和 [DOE 脚本](scripts/doe_designs.py) 可按需生成布局。先核对适用函数的接口与环境。分层序列保留输入位置，计数字典生成合成编号，须正确映射到真实单位。外接型中心复合设计的轴点可能超出给定上下限，按实际可行范围选择设计，避免直接裁剪。见 [NIST 比较](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3361.htm)。

布局生成不授予实验执行、设备操作或公开数据的权限。沿用已有软件授权。ROS 节点或实物运动优先人工执行，自动运行需明确许可。按适用要求保护标识、分配隐藏、伦理与数据使用边界。保留原始分配与既有文件。

改编自 K-Dense Scientific Agent Skills，提交 `91497e335489dcb544ec8ddc8f6b7ce5fd6d1121`，保留 [MIT 许可](LICENSE)。工具实质参与研究时记录来源和版本。正式引用遵循用户及目标刊物要求，核实书目信息后再采用上游建议的 `arXiv:2609.00065`。
