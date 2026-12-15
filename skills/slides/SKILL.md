---
name: slides
description: 设计汇报叙事、逐页内容与讲稿，或制作、修改、检查可编辑的 PowerPoint 幻灯片（PPTX）。只需提纲或内容时直接交付文字。
license: Apache-2.0
metadata:
  short-description: "Create and edit PPTX slide decks"
  author: OpenAI
  source: https://github.com/openai/skills/tree/e6afb0d74cc75d220df2faf3dd6c635c2dc6a108/skills/.curated/slides
---

# 汇报设计与 PPTX

设计新汇报或大幅改稿时，按听众需要理解的问题组织论点和证据。时长、模板和已有反馈决定取舍。需要时参考[叙事与证据](references/deck-workflow.md)或[视觉检查](references/visual-design-review.md)。仅做局部改字时保持原有叙事和版式。

## 处理可编辑文件

按用户指定格式和原稿结构选择工具。新建可用 PptxGenJS、python-pptx 或项目已有工具。已有生成源时优先在原流程中修改。仅改几处文字或图表时直接编辑受影响对象，保持原有页面比例、主题、母版、备注、动画和无关页面。先确认工具能保留任务所需的结构，避免为换工具重建整份文稿。

## 制作与交付

- 对照材料核实新增或改动的数字、图表、公式、引文和来源。沿用已有模板与字号层级，新建且无约束时可用 16:9。图片保持比例，裁切保留关键信息。
- 需要编辑的文字、形状和图表尽量使用原生对象。只有截图或 PDF 时按可观察的版面重建，说明无法恢复的结构。使用 SVG 或图片时区分可替换图像与逐项可编辑对象。
- 交付所需的 PPTX。用户要求重建源或项目需要维护生成流程时，一并提供对应源文件和必要素材。临时渲染与检查文件留在工作目录。

## 验收分两条线

**对象与内容。** 打开或解析结果，确认改动、页数和所需对象的可编辑性。保留模板时复核主题、母版和布局关联。渲染图不能证明原生对象仍在。

**视觉。** 渲染并查看受影响页面。新建、重排、全局样式变化或无法界定影响时检查全稿。对照原稿或参考，修复遮挡、越界、字体替换、图片变形、残留占位符和不可读的小字，再复查。自动检测辅助目检。报告实际检查范围和无法验证之处，尤其是目标应用的字体与动画表现。

## 按需选用的检查工具

复用可用环境。下列示例从本技能目录调用，路径替换为实际任务路径。只检查所用工具的依赖，将临时目录和渲染器缓存放在允许位置，注意 LibreOffice 子进程也会写缓存。

```bash
python3 scripts/render_slides.py deck.pptx --output_dir rendered
python3 scripts/create_montage.py --input_dir rendered --output_file montage.png
python3 scripts/slides_test.py deck.pptx
python3 scripts/detect_font.py deck.pptx --json
```
