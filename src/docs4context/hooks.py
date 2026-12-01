"""Manage the optional local Git hook in the default hooks directory."""

import os
import shlex
import subprocess
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

from .repository import git


def local_hook(parent, action):
    try:
        repo = Path(os.fsdecode(git(parent, "rev-parse", "--show-toplevel").rstrip(b"\n")))
    except subprocess.CalledProcessError:
        raise ValueError("Hook management requires a Git working tree.") from None

    # Git starts pre-commit at the worktree root. Anchor this clone's hook to
    # the selected parent and to the Python installation that enabled it.
    package_root = str(Path(__file__).resolve().parents[1])
    runner = (f"import sys; sys.path.insert(0, {package_root!r}); "
              "from docs4context.cli import staged_check; sys.exit(staged_check())")
    command = shlex.join([sys.executable, "-I", "-c", runner])
    parent_arg = shlex.quote("./" + parent.relative_to(repo).as_posix())
    hook = f"#!/bin/sh\n# Installed by docs4context hook enable.\ncd {parent_arg} || exit 1\nexec {command}\n".encode()
    path = repo / os.fsdecode(git(repo, "rev-parse", "--git-path", "hooks/pre-commit").rstrip(b"\n"))
    custom = subprocess.run(["git", "config", "--get", "core.hooksPath"], cwd=repo, capture_output=True)
    if custom.returncode not in (0, 1):
        custom.check_returncode()

    managed = False
    if custom.returncode == 0:
        state = "externally managed (core.hooksPath is configured)"
    elif path.parent.is_symlink() or path.is_symlink():
        state = "externally managed (symbolic link)"
    elif not path.exists():
        state = "absent"
    elif path.is_file() and path.stat().st_size == len(hook) and path.read_bytes() == hook:
        managed = True
        state = "enabled" if os.access(path, os.X_OK) else "installed but not executable"
    else:
        state = "externally managed (existing or edited hook)"

    if action == "status":
        return f"{path}: {state}"
    if not managed and state != "absent":
        raise ValueError(f"{path}: {state}. Inspect the current hook before changing the setup.")
    if action == "disable":
        if state != "absent":
            path.unlink(missing_ok=True)
        return f"{path}: disabled"
    if state == "absent":
        path.parent.mkdir(exist_ok=True)
        # Publish a complete executable without overwriting a competing installer.
        with NamedTemporaryFile(dir=path.parent) as temp:
            temp.write(hook)
            temp.flush()
            os.chmod(temp.name, 0o755)
            os.link(temp.name, path)
    elif state != "enabled":
        path.chmod(path.stat().st_mode | 0o100)
    return f"{path}: enabled"
