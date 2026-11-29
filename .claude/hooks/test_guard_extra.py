import unittest
from guard_extra import extra_ask_reason as r


class T(unittest.TestCase):
    def test_ask(self):
        for c in [
            "git restore file.txt",
            "git restore .",
            "git restore --staged --worktree a",
            "git checkout .",
            "git checkout abc123 -- a.txt",
            "git checkout -- a.txt",
            "git checkout -f main",
            "git stash drop",
            "git stash clear",
            "git stash drop stash@{1}",
            "cd x && git restore a",
            "git -C repo checkout .",
        ]:
            self.assertIsNotNone(r(c), c)

    def test_pass(self):
        for c in [
            "git restore --staged a.txt",
            "git restore -S a.txt",
            "git checkout main",
            "git checkout -b new",
            "git stash",
            "git stash pop",
            "git stash list",
            "git status",
            "echo git restore a",
            "ls",
        ]:
            self.assertIsNone(r(c), c)


if __name__ == "__main__":
    unittest.main()
