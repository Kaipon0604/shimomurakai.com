"""guard.py に足す判定の下書き（未コミット変更を失う git 操作を「確認」にする）。

実物の guard.py は未確認のため、単体で動く関数にしてある。
guard.py の中から  reason = extra_ask_reason(command)  を呼び、
reason があれば「ask」を返す形で組み込む。
"""
import re
import shlex

_SPLIT = re.compile(r"&&|\|\||;|\||\n")


def _git_args(segment):
    try:
        tokens = shlex.split(segment, posix=True)
    except ValueError:
        tokens = segment.split()
    if not tokens or tokens[0] != "git":
        return None
    rest = tokens[1:]
    # git -C dir ... / git -c k=v ... を飛ばす
    while rest and rest[0] in ("-C", "-c") and len(rest) > 1:
        rest = rest[2:]
    return rest


def _segment_reason(segment):
    args = _git_args(segment)
    if not args:
        return None
    sub, rest = args[0], args[1:]

    if sub == "restore":
        staged = any(a in ("--staged", "-S") for a in rest)
        worktree = any(a in ("--worktree", "-W") for a in rest)
        if staged and not worktree:
            return None  # インデックスだけ戻す操作は変更を失わない
        return "git restore は未コミットの変更を失う"

    if sub == "checkout":
        if any(a in ("-f", "--force") for a in rest):
            return "git checkout -f は未コミットの変更を失う"
        if "--" in rest:
            return "git checkout -- <パス> は未コミットの変更を上書きする"
        paths = [a for a in rest if not a.startswith("-")]
        if paths == ["."]:
            return "git checkout . は未コミットの変更を失う"
        return None

    if sub == "stash" and rest and rest[0] in ("drop", "clear"):
        return "git stash %s は退避した内容を失う" % rest[0]

    return None


def extra_ask_reason(command):
    for segment in _SPLIT.split(command):
        reason = _segment_reason(segment.strip())
        if reason:
            return reason
    return None
