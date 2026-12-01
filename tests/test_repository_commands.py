import subprocess
import sysconfig
import tempfile
import unittest
from pathlib import Path

from docs4context.hooks import local_hook


class RepositoryCommandTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name).resolve()
        self.git("init", "-q")

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.repo, check=True, capture_output=True)

    def test_installed_cli_uses_the_callers_repository(self):
        cli = Path(sysconfig.get_path("scripts")) / "docs4context"
        parent = self.repo / "Team documentation"
        parent.mkdir()
        result = subprocess.run(
            [cli, "init"],
            cwd=parent, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual({p.name for p in parent.iterdir()}, {"docs4context"})
        self.assertFalse((self.repo / "docs4context").exists())

    def test_nested_hook_rejects_staged_error_after_working_tree_repair(self):
        cli = Path(sysconfig.get_path("scripts")) / "docs4context"
        parent = self.repo / "team's documentation"
        parent.mkdir()
        for args in (["init"], ["hook", "enable"]):
            subprocess.run([cli, *args], cwd=parent, check=True, capture_output=True)
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        page = parent / "docs4context/README.md"
        original = page.read_bytes()
        page.write_text("broken staged page")
        self.git("add", ".")
        page.write_bytes(original)
        subprocess.run([cli, "check"], cwd=parent, check=True, capture_output=True)
        commit = subprocess.run(["git", "commit", "-qm", "Test"], cwd=self.repo, capture_output=True, text=True)
        self.assertNotEqual(commit.returncode, 0)
        self.assertIn("docs4context/README.md", commit.stderr)
        self.git("add", ".")
        self.git("commit", "-qm", "Valid documentation")

    def test_hook_ownership_and_idempotence(self):
        path = self.repo / ".git/hooks/pre-commit"
        self.assertIn("absent", local_hook(self.repo, "status"))
        local_hook(self.repo, "enable")
        local_hook(self.repo, "enable")
        self.assertIn("enabled", local_hook(self.repo, "status"))
        local_hook(self.repo, "disable")
        local_hook(self.repo, "disable")
        self.assertFalse(path.exists())
        local_hook(self.repo, "enable")
        with path.open("ab") as stream:
            stream.write(b"# team check\n")
        original = path.read_bytes()
        for action in ("enable", "disable"):
            with self.assertRaisesRegex(ValueError, "externally managed"):
                local_hook(self.repo, action)
            self.assertEqual(path.read_bytes(), original)
        path.unlink()
        path.symlink_to("missing")
        with self.assertRaisesRegex(ValueError, "symbolic link"):
            local_hook(self.repo, "enable")
        self.assertTrue(path.is_symlink())

    def test_custom_hook_directory_is_reserved_even_when_empty(self):
        self.git("config", "core.hooksPath", "team-hooks")
        status = local_hook(self.repo, "status")
        self.assertIn("core.hooksPath", status)
        self.assertIn("team-hooks/pre-commit", status)
        for action in ("enable", "disable"):
            with self.assertRaisesRegex(ValueError, "core.hooksPath"):
                local_hook(self.repo, action)
        self.assertFalse((self.repo / "team-hooks").exists())
