"""PreToolUse フック（Bash）。破壊的な操作の前に、確認を出す。

標準入力のJSONから tool_input.command を読み、危険なコマンドなら
permissionDecision "ask" を返す。問題なければ何も出さずに終了する。
"""
import json
import os
import re
import shlex
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guard_extra import extra_ask_reason  # noqa: E402

_SPLIT = re.compile(r"&&|\|\||;|\||\n")


def _git_sub(segment):
    try:
        tokens = shlex.split(segment, posix=True)
    except ValueError:
        tokens = segment.split()
    if not tokens or tokens[0] != "git":
        return None, []
    rest = tokens[1:]
    while rest and rest[0] in ("-C", "-c") and len(rest) > 1:
        rest = rest[2:]
    return (rest[0], rest[1:]) if rest else (None, [])


def base_ask_reason(command):
    for segment in _SPLIT.split(command):
        segment = segment.strip()
        sub, rest = _git_sub(segment)
        if sub == "push" and any(a in ("--delete", "-d") or a.startswith(":") for a in rest):
            return "リモートのブランチを削除する git push"
        if sub == "push" and any(a in ("-f", "--force", "--force-with-lease") for a in rest):
            return "強制 push（履歴を書き換える）"
        if sub == "reset" and "--hard" in rest:
            return "git reset --hard は未コミットの変更を失う"
        if sub == "clean" and any(a.startswith("-") and "f" in a for a in rest):
            return "git clean -f は未追跡のファイルを消す"
        if sub == "branch" and any(a in ("-D", "--delete") for a in rest):
            return "git branch -D はブランチを消す"
        if sub == "rebase":
            return "git rebase は履歴を書き換える"
        try:
            tokens = shlex.split(segment, posix=True)
        except ValueError:
            tokens = segment.split()
        if tokens and tokens[0] == "rm" and any(
            a.startswith("-") and "r" in a.lower() and "-" == a[0] and not a.startswith("--") for a in tokens[1:]
        ):
            return "rm -r は複数のファイルを消す"
    return None


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    if data.get("tool_name") != "Bash":
        return 0
    command = (data.get("tool_input") or {}).get("command") or ""
    reason = base_ask_reason(command) or extra_ask_reason(command)
    if reason:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": reason}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
