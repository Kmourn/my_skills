---
name: antigravity-collaboration
description: 通过 Antigravity CLI 将 Gemini 等模型作为 Codex 的外部子智能体。用户点名 Antigravity、要求 Gemini 协作或希望跨模型独立判断时使用，也可在已有授权内按需调用。
---

# Antigravity 协作

按任务决定分工、上下文、并行方式和轮次。只传递获准外发的内容，主智能体核实结果并负责交付。

脚本需要 Python 3.9+ 和已登录的 `agy`，从 PATH 或 `~/.gemini/bin/agy` 查找。以下路径相对本技能目录。任务可用 `--prompt` 或标准输入传入，续聊时将上次返回的 `session_id` 作为参数。

```bash
python3 scripts/agy.py --prompt '判断对任意整数 n，n² 是否都大于 n。'
python3 scripts/agy.py --resume "$session_id" --prompt '给出最小反例'
```

- `--model` 默认 `gemini-4-neon-high`。省略 `--resume` 新开会话。需要限时时用 `--timeout 秒数`。
- 默认在空临时目录使用严格工具权限。获准操作工作区后可用 `--cwd 目录` 指定主目录内的工作区，此时沿用 Antigravity 的工具权限，可能自动编辑文件或执行命令。工作目录不提供访问隔离。
- 标准输出为 JSON，包含 `status`、`session_id`、`response` 和 `error`。失败返回非零退出码。涉及文件的续聊沿用原工作目录。
