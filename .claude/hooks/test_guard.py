import json
import os
import subprocess
import sys
import unittest

GUARD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "guard.py")


def run(command, tool="Bash"):
    p = subprocess.run([sys.executable, GUARD], input=json.dumps(
        {"tool_name": tool, "tool_input": {"command": command}}), capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    return json.loads(p.stdout)["hookSpecificOutput"]["permissionDecision"] if p.stdout.strip() else None


class T(unittest.TestCase):
    def test_ask(self):
        for c in ["git push origin --delete x", "git push -f origin main", "git reset --hard HEAD~1",
                  "git clean -fd", "git branch -D x", "git rebase main", "rm -rf build",
                  "git restore a.txt", "git restore .", "git checkout .", "git checkout abc -- a.txt",
                  "git stash drop", "git stash clear", "cd x && git reset --hard"]:
            self.assertEqual(run(c), "ask", c)

    def test_pass(self):
        for c in ["git status", "git diff", "git add .", "git commit -m x", "git push origin main",
                  "git restore --staged a.txt", "git checkout main", "git checkout -b n", "git stash",
                  "git stash pop", "ls -la", "rm file.txt", "echo git reset --hard"]:
            self.assertIsNone(run(c), c)
        self.assertIsNone(run("git reset --hard", tool="Read"))


if __name__ == "__main__":
    unittest.main()
