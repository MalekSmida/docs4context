"""Read, export and initialize documentation from the packaged example."""

import json
import re
import shlex
from datetime import date
from importlib import metadata
from pathlib import Path
from urllib.parse import urlsplit

from .omissions import check_legacy_inventory, read_inventory
from .repository import EXAMPLES, DOCS_DIR, INVENTORY, PACKAGE, Snapshot, safe_relative, write_new_files


def example_page(name):
    path = EXAMPLES / safe_relative(name)
    if path.suffix != ".md" or not path.is_file() or not path.resolve().is_relative_to(EXAMPLES.resolve()):
        raise ValueError(f"No packaged example document at {name!r}. Use a path relative to the example docs.")
    return path.read_text(encoding="utf-8")


def example_hint(pattern, heading=None):
    for path in sorted(EXAMPLES.glob(pattern)):
        if heading is None or f"## {heading}" in path.read_text(encoding="utf-8").splitlines():
            name = path.relative_to(EXAMPLES).as_posix()
            return f" See the worked example with docs4context example {shlex.quote(name)}."
    return ""


def export_examples(destination):
    target = Path(destination).absolute()
    if target.is_symlink() or (target.exists() and (not target.is_dir() or any(target.iterdir()))):
        raise ValueError(f"Choose an empty output directory: {target}")
    target = target.resolve()
    if target.is_relative_to(EXAMPLES.resolve()):
        raise ValueError("Choose an output directory outside the packaged example docs.")
    # Include new output directories in the rollback if a copy fails.
    base = next(parent for parent in (target, *target.parents) if parent.exists())
    prefix = target.relative_to(base)
    files = {
        prefix / path.relative_to(EXAMPLES): path.read_bytes()
        for path in sorted(EXAMPLES.rglob("*")) if path.is_file()
    }
    write_new_files(base, files)
    return f"Exported the example docs to {target}."


def seed_content(path, today):
    content = path.read_bytes()
    if path.suffix == ".md":
        header, separator, body = content.partition(b"\n---\n")
        header = re.sub(rb"^(created|updated): .+$", rb"\1: " + today, header, flags=re.MULTILINE)
        content = header + separator + body
    return content


def validation_command():
    """Describe the installed generator using its distribution metadata."""
    try:
        dist = metadata.distribution("docs4context")
    except metadata.PackageNotFoundError:
        return "docs4context"
    if dist.locate_file("docs4context").resolve() != PACKAGE.resolve():
        return "docs4context"

    direct_url = dist.read_text("direct_url.json")
    if direct_url is None:
        return f"uvx docs4context@{dist.version}"

    origin = json.loads(direct_url)
    vcs = origin.get("vcs_info", {})
    commit = vcs.get("commit_id", "")
    if vcs.get("vcs") != "git" or not re.fullmatch(r"[0-9a-f]{40}", commit):
        return "docs4context"
    url = urlsplit(origin["url"])
    if (url.hostname != "github.com" or url.scheme not in {"https", "ssh"}
            or not re.fullmatch(r"/[\w.-]+/[\w.-]+", url.path, re.ASCII)):
        return "docs4context"
    host = "ssh://git@github.com" if url.scheme == "ssh" else "https://github.com"
    return f"uvx --from git+{host}{url.path}@{commit} docs4context"


def initialize(parent):
    snapshot = Snapshot(parent, staged=False)
    check_legacy_inventory(snapshot, DOCS_DIR / INVENTORY)
    if snapshot.exists(DOCS_DIR / INVENTORY):
        read_inventory(snapshot, DOCS_DIR / INVENTORY)
        return f"{DOCS_DIR} already initialized. Existing content preserved. Run docs4context check to verify."

    directory = parent / DOCS_DIR
    if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
        raise ValueError(f"Conflicting destination: {DOCS_DIR}")
    conflicts = snapshot.files_under(DOCS_DIR)
    if conflicts:
        raise ValueError("Conflicting destinations:\n" + "\n".join(map(str, conflicts)))

    today = date.today().isoformat().encode("ascii")
    files = {
        DOCS_DIR / path.relative_to(EXAMPLES): seed_content(path, today)
        for path in sorted(EXAMPLES.rglob("*")) if path.is_file() and path != EXAMPLES / INVENTORY
    }
    index = DOCS_DIR / "README.md"
    command = validation_command().encode("utf-8")
    files[index] = files[index].replace(b"`docs4context check`", b"`" + command + b" check`")
    # Publish the initialization marker after the pages it describes.
    files[DOCS_DIR / INVENTORY] = (EXAMPLES / INVENTORY).read_bytes()
    write_new_files(parent, files)
    return f"Initialized {DOCS_DIR} with the fakebnb example docs. Open {DOCS_DIR / 'README.md'} to get started."
