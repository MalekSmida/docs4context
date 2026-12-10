"""File access for working-tree and staged views of the same repository."""

import json
import os
import posixpath
import subprocess
from pathlib import Path, PurePosixPath, PureWindowsPath
from urllib.parse import unquote, urlsplit


PACKAGE = Path(__file__).parent
EXAMPLES = PACKAGE / "example"
CATALOG = json.loads((PACKAGE / "catalog.json").read_text(encoding="utf-8"))
ROLES_BY_PATH = {role["path"]: role for role in CATALOG["documents"]}
# Sections that left the catalog, by document path, with the page that now owns their content.
REMOVED_SECTIONS = {}
for _step in CATALOG["upgrades"]:
    for _path, _sections in _step.get("remove_sections", {}).items():
        REMOVED_SECTIONS.setdefault(_path, {}).update(_sections)
DOCS_DIR = PurePosixPath("docs4context")
INVENTORY = "inventory.yaml"


def git(directory, *args):
    return subprocess.run(
        ["git", *args], cwd=directory, capture_output=True, check=True
    ).stdout


def repository_root(staged=False):
    try:
        return Path(os.fsdecode(git(Path.cwd(), "rev-parse", "--show-toplevel").rstrip(b"\n")))
    except (FileNotFoundError, subprocess.CalledProcessError):
        if staged:
            raise ValueError("The staged check requires a Git working tree.")
        return Path.cwd()


def safe_relative(value):
    path = PurePosixPath(value)
    if "\\" in value or PureWindowsPath(value).drive or path.is_absolute() or not path.parts or any(
        part == ".." or part.casefold() == ".git" for part in path.parts
    ):
        raise ValueError(f"Expected a path inside the repository: {value!r}")
    return path


def local_target(document, href):
    url = urlsplit(href)
    if url.scheme in {"http", "https"} and url.netloc:
        return None
    if url.scheme or url.netloc:
        raise ValueError(f"Unsupported reference: {href}")
    if not url.path:
        if url.fragment:
            return document
        raise ValueError("Empty reference")
    path = posixpath.normpath(posixpath.join(str(document.parent), unquote(url.path)))
    return safe_relative(path)


class Snapshot:
    def __init__(self, repo, staged):
        self.repo = repo
        self.index = None
        if staged:
            self.index = {}
            for record in git(repo, "ls-files", "--stage", "-z").split(b"\0"):
                if not record:
                    continue
                header, name = record.split(b"\t", 1)
                mode, oid, stage = header.split()
                if stage != b"0":
                    raise ValueError(f"Unresolved Git index entry: {os.fsdecode(name)}")
                regular = mode in (b"100644", b"100755")
                self.index[PurePosixPath(os.fsdecode(name))] = oid.decode("ascii") if regular else None

    def exists(self, path):
        if self.index is not None:
            return self.index.get(path) is not None
        target = self.repo / path
        return target.resolve() == target and target.is_file()

    def read(self, path):
        if not self.exists(path):
            raise ValueError(f"Missing regular file: {path}")
        if self.index is not None:
            return git(self.repo, "cat-file", "blob", self.index[path]).decode("utf-8")
        return (self.repo / path).read_text(encoding="utf-8")

    def files_under(self, root):
        if self.index is not None:
            return sorted(p for p in self.index if p.is_relative_to(root))
        directory = self.repo / root
        if directory.resolve() != directory:
            raise ValueError(f"Expected a regular documentation directory: {root}")
        return sorted(
            PurePosixPath(p.relative_to(self.repo)) for p in directory.rglob("*")
            if p.is_symlink() or not p.is_dir()
        )


def write_new_files(base, files):
    """Create relative files exclusively and roll back this invocation on failure."""
    created_files = []
    created_dirs = []
    try:
        for relative, content in files.items():
            target = base / relative
            for directory in reversed(target.parents):
                if directory.is_relative_to(base) and not directory.exists():
                    try:
                        directory.mkdir()
                    except FileExistsError:
                        if not directory.is_dir():
                            raise
                    else:
                        created_dirs.append(directory)
            with target.open("xb") as stream:
                created_files.append(target)
                stream.write(content)
    except BaseException:
        for path in reversed(created_files):
            path.unlink(missing_ok=True)
        for directory in reversed(created_dirs):
            try:
                directory.rmdir()
            except OSError:
                pass  # Another writer may now own files here.
        raise
