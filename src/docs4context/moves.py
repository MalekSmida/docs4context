"""Move pages to the paths a newer catalog gives them and keep every record of them valid."""

import posixpath
import re
from urllib.parse import unquote

import yaml

from .migration import MIGRATION
from .repository import INVENTORY

# The subject given to a single page whose document type became a family.
SUBJECT = "Main"
# An inline link or image target, in angle brackets or bare.
LINK = re.compile(r"(\]\()(?:<([^>\n]+)>|([^)\s<]+))(\))")


def destination(file, old, new):
    """Return where file goes when catalog path old becomes new, or None when it is not that document."""
    if "*" not in old:
        return new.replace("*", SUBJECT) if file == old else None
    prefix, suffix = old.split("*")
    subject = file[len(prefix):len(file) - len(suffix)]
    if file.startswith(prefix) and file.endswith(suffix) and subject and "/" not in subject:
        return new.replace("*", subject)
    return None


def planned(files, steps):
    """Map each existing page to its final path, following the steps in order."""
    moves = {}
    for step in steps:
        for old, new in step.get("move", {}).items():
            for file in files:
                target = destination(moves.get(file, file), old, new)
                if target:
                    moves[file] = target
    return {old: new for old, new in moves.items() if old != new}


def catalog_paths(steps):
    """Map each earlier catalog path to its latest one."""
    paths = {}
    for step in steps:
        moved = step.get("move", {})
        for old, new in paths.items():
            paths[old] = moved.get(new, new)
        paths.update({old: new for old, new in moved.items() if old not in paths})
    return paths


def relinked(text, page, moved_page, moves):
    """Rewrite relative link targets for a page that moved or that links to a moved page."""
    def replace(match):
        raw = match[2] if match[2] is not None else unquote(match[3])
        target, mark, fragment = raw.partition("#")
        if not target or target.startswith("/") or re.match(r"[a-z][a-z0-9+.-]*:", target, re.IGNORECASE):
            return match[0]
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(page), target))
        final = moves.get(resolved, resolved)
        if final == resolved and page == moved_page:
            return match[0]
        link = posixpath.relpath(final, posixpath.dirname(moved_page) or ".") + mark + fragment
        if match[2] is not None or re.search(r"[\s()<>]", link):
            link = f"<{link}>"
        return f"{match[1]}{link}{match[4]}"
    return LINK.sub(replace, text)


def repathed(text, replace):
    """Replace path scalars in the inventory or the migration ledger, leaving the layout untouched.

    replace receives the group a scalar belongs to and its value, and returns the new value or None.
    """
    from .definitions import scalar
    try:
        document = yaml.compose(text, Loader=yaml.SafeLoader)
        top = {key.value: value for key, value in document.value}
        nodes = []
        if "entries" in top:                                   # migration ledger
            for item in top["entries"].value:
                fields = {key.value: value for key, value in item.value}
                nodes += [("page", node) for node in fields["destinations"].value] if "destinations" in fields else []
        else:                                                  # inventory
            for group, name in (("applicable", "files"), ("not_applicable", "files"), ("not_applicable", "sections")):
                items = {key.value: value for key, value in top[group].value}[name]
                kind = "catalog" if (group, name) == ("not_applicable", "files") else "page"
                nodes += [(kind, {key.value: value for key, value in item.value}["path"]) for item in items.value]
    except (yaml.YAMLError, AttributeError, KeyError, TypeError, ValueError):
        raise ValueError("Unexpected shape. Run docs4context check with the previous kit version and repair it first.") from None
    edits = [(node.start_mark.index, node.end_mark.index, scalar(new))
             for kind, node in nodes if (new := replace(kind, node.value)) is not None]
    for start, end, replacement in sorted(edits, reverse=True):
        text = text[:start] + replacement + text[end:]
    return text


def move_pages(snapshot, root, steps, write):
    """Apply the steps' page moves. Return the number of pages moved."""
    files = [str(path.relative_to(root)) for path in snapshot.files_under(root)]
    moves = planned(files, steps)
    paths = catalog_paths(steps)
    for old, new in sorted(moves.items()):
        if snapshot.exists(root / new):
            raise ValueError(f"{root / new}: this page already exists, so {root / old} cannot move there. "
                             "Merge or rename one of them, then retry.")
        print(f"{'Moved' if write else 'Would move'} {root / old} to {root / new}.")
        if "*" in paths.get(old, ""):
            print(f"  This document type is now one page per subject. Rename “{SUBJECT}” in the file name to the "
                  "subject this page covers, then run docs4context upgrade --write again to update its title.")
    if not write or not moves:
        return len(moves)
    for file in files:
        if not file.endswith(".md"):
            continue
        source = snapshot.repo / root / file
        text = source.read_text(encoding="utf-8")
        target = snapshot.repo / root / moves.get(file, file)
        revised = relinked(text, file, moves.get(file, file), moves)
        if target != source:
            target.parent.mkdir(parents=True, exist_ok=True)
            source.rename(target)
            try:
                source.parent.rmdir()               # only succeeds when the move emptied the directory
            except OSError:
                pass
        if revised != text:
            target.write_text(revised, encoding="utf-8")
    records = {INVENTORY: lambda kind, value: paths.get(value) if kind == "catalog" else moves.get(value),
               MIGRATION: lambda kind, value: moves.get(value)}
    for name, replace in records.items():
        if snapshot.exists(root / name):
            record = snapshot.repo / root / name
            try:
                record.write_text(repathed(record.read_text(encoding="utf-8"), replace), encoding="utf-8")
            except ValueError as exc:
                raise ValueError(f"{root / name}: {exc}") from exc
    return len(moves)
