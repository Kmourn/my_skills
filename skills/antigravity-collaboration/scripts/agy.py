#!/usr/bin/env python3
"""Run one Antigravity turn and return a small JSON result."""

import argparse
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile


def run(args, prompt):
    home = Path.home().resolve(strict=True)
    agy = shutil.which("agy") or home / ".gemini" / "bin" / "agy"
    cmd = [agy, "--no-server", "--model", args.model, "--disable-slash-commands",
           "--input-format", "stream-json", "--output-format", "stream-json"]
    if args.resume:
        cmd.extend(["--conversation", args.resume])
    if args.cwd is None:
        cmd.extend(["--settings", '{"agentMode":"","toolPermission":"strict"}'])

    # Use stdin even for --prompt so the CLI's argv never contains the task.
    message = json.dumps({"event": "user", "message": {"content": prompt}}, ensure_ascii=False)
    with tempfile.TemporaryDirectory(prefix=".agy-", dir=home) as tmp:
        cwd = Path(args.cwd or tmp).expanduser().resolve(strict=True)
        if not cwd.is_relative_to(home):
            raise ValueError("工作目录须在真实主目录内")
        env = dict(os.environ, PWD=str(cwd), TMPDIR=tmp, TEMP=tmp, TMP=tmp)
        with subprocess.Popen(cmd, cwd=cwd, env=env, start_new_session=True,
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, encoding="utf-8") as proc:
            try:
                out, err = proc.communicate(message + "\n", timeout=args.timeout)
            except (subprocess.TimeoutExpired, KeyboardInterrupt):
                os.killpg(proc.pid, signal.SIGKILL)
                proc.communicate()
                raise

    result = {}
    for line in out.split("\n"):
        if line.strip():
            event = json.loads(line)
            if isinstance(event, dict) and event.get("event") == "result":
                result = event.get("result")
                if not isinstance(result, dict):
                    raise ValueError("agy 返回了无效的结果")
    if proc.returncode or result.get("status") != "SUCCESS" or result.get("error"):
        raise RuntimeError(result.get("error") or err.strip() or "agy 未返回成功结果")
    for field in ("conversation_id", "response"):
        if not isinstance(result.get(field), str) or not result[field].strip():
            raise RuntimeError(f"agy 未返回有效的 {field}")
    if args.resume and result["conversation_id"] != args.resume:
        raise RuntimeError("返回的会话 ID 与指定会话不一致")
    if err.strip():
        print(err.strip(), file=sys.stderr)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False, exit_on_error=False)
    parser.add_argument("--prompt", help="Task text (default: stdin)")
    parser.add_argument("--model", default="gemini-4-neon-high")
    parser.add_argument("--cwd", help="Authorized workspace using agy's tool permissions")
    parser.add_argument("--resume", help="Conversation ID")
    parser.add_argument("--timeout", type=int, help="Time limit in seconds")
    session_id = None
    try:
        args, unknown = parser.parse_known_args()
        if unknown:
            raise ValueError("参数无效，请查看 --help")
        for key in ("cwd", "resume", "model"):
            value = getattr(args, key)
            if value is not None and not value.strip():
                raise ValueError(f"--{key} 不能为空")
        session_id = args.resume
        if args.timeout is not None and args.timeout <= 0:
            raise ValueError("超时秒数须为正整数")
        prompt = args.prompt if args.prompt is not None else sys.stdin.read()
        if not prompt.strip():
            raise ValueError("请用 --prompt 或标准输入提供任务")
        result = run(args, prompt)
        data = dict(status="success", session_id=result["conversation_id"],
                    response=result["response"], error=None)
    except (OSError, ValueError, RuntimeError, argparse.ArgumentError, subprocess.TimeoutExpired) as exc:
        data = dict(status="error", session_id=session_id, response="", error=str(exc))
    print(json.dumps(data, ensure_ascii=False))
    return int(data["status"] == "error")


if __name__ == "__main__":
    sys.exit(main())
