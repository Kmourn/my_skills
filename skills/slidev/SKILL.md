---
name: slidev
description: 用户点名 Slidev、明确要求网页幻灯片或在演示中运行交互代码时，制作或修改 Markdown 与 Vue 演示。普通 PPTX、静态代码示例、公式或讲稿无需启用。
metadata:
  short-description: "Build developer slide decks with Slidev"
  author: Anthony Fu
  source: https://github.com/antfu/skills/tree/main/skills/slidev
---

# Slidev 网页演示

先核对项目入口、已有主题、依赖版本、包管理器与可用命令。保留 Markdown、Vue 组件和素材的可编辑性，核对技术内容与来源。按目标选择预览、构建或导出，网页演示不默认对外发布。

## 按当前工作选用参考

- 新建或调整页面可查 [Markdown 语法](references/core-syntax.md)、[全稿配置](references/core-headmatter.md)、[页面配置](references/core-frontmatter.md)、[布局](references/core-layouts.md)和[组件](references/core-components.md)。
- 分步讲解可查[动画](references/core-animations.md)、[代码高亮](references/code-line-highlighting.md)、[代码变化](references/code-magic-move.md)。交互代码见[编辑器](references/editor-monaco.md)和[运行示例](references/editor-monaco-run.md)，执行前确认代码来源与授权范围。
- 按需查[命令](references/core-cli.md)、[导出](references/core-exporting.md)或[托管](references/core-hosting.md)。其他专题按文件名从 `references/` 中选择，如 `diagram-*`、`style-*`、`presenter-*`、`build-*`。

在配置了相应脚本的 pnpm 项目中，可用 `pnpm run dev` 预览、`pnpm run build` 构建或 `pnpm run export` 导出。按当前环境确认浏览器依赖，使用实际服务地址和输出路径。

预览时检查受影响页面的布局、分步顺序、代码可读性与所需交互。新建或全局变更检查全稿。若交付静态导出，打开导出文件检查页数、字体、裁切及交互内容的静态呈现。需要可编辑 PPTX 时另外核对原生对象。明确哪些运行或导出效果尚未验证。
