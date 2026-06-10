#!/usr/bin/env python3
"""PostToolUse hook: .py ファイル保存後に python3 -m py_compile で構文チェック。"""
import json
import subprocess
import sys

data = json.load(sys.stdin)
file_path = data.get("tool_input", {}).get("file_path", "")

if not file_path.endswith(".py"):
    sys.exit(0)

result = subprocess.run(
    ["python3", "-m", "py_compile", file_path],
    capture_output=True,
    text=True,
)
if result.returncode != 0:
    print(f"[py_compile] ❌ 構文エラー: {file_path}")
    print(result.stderr.strip())
    sys.exit(1)
else:
    print(f"[py_compile] ✅ OK: {file_path}")
