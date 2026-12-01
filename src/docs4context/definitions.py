"""Preview and refresh catalog-owned section definitions in existing pages."""

import os
from difflib import unified_diff
from pathlib import Path
from tempfile import NamedTemporaryFile

from .omissions import match_role
from .repository import ROLES_BY_PATH
from .validation import is_legacy_definition, is_subheading, parse_page, plain


def definition_edit(heading, definition, body, lines, start, offset):
    """Return a line edit, preserving everything owned by the author."""
    newline = "\r\n" if lines[start - 1].endswith("\r\n") else "\n"
    subheads = [block for block in body if block.type == "heading"]
    if subheads:
        if (not is_subheading(body[0], "Definition") or len(subheads) != 2
                or not is_subheading(subheads[1], "Content")):
            raise ValueError(f"Use ### Definition followed by ### Content under {heading!r} before refreshing.")
        owned = body[1:body.index(subheads[1])]
        if not owned:
            start = offset + body[0].map[1]
            return start, start, newline + definition + newline
        if len(owned) != 1 or owned[0].type != "paragraph" or "\n" in owned[0].children[0].content:
            raise ValueError(f"Move extra material under {heading!r} into Content before refreshing.")
        start, end = (offset + number for number in owned[0].map)
        return start, end, definition + newline

    prefix = newline if lines[start - 1].strip() else ""
    if not lines[start - 1].endswith("\n"):
        prefix += newline
    replacement = prefix + newline.join(("### Definition", "", definition, "", "### Content", ""))
    if start < len(lines) and lines[start].strip():
        replacement += newline
    return start, start, replacement


def refreshed_page(text, role):
    _, tree, offset = parse_page(text)
    lines = text.splitlines(keepends=True)
    blocks = tree.children
    headings = [i for i, block in enumerate(blocks) if block.type == "heading" and block.tag in {"h1", "h2"}]
    if any(is_legacy_definition(block) for block in blocks):
        raise ValueError("Remove hidden definition comments before refreshing the visible definitions.")
    seen = set()
    edits = []
    for index, end in zip(headings, headings[1:] + [len(blocks)]):
        block = blocks[index]
        body = blocks[index + 1:end]
        if block.tag == "h1":
            continue
        heading = plain(block)
        if heading not in role["sections"] or heading in seen:
            raise ValueError(f"Resolve unknown or duplicate heading {heading!r} before refreshing.")
        seen.add(heading)
        edits.append(definition_edit(heading, role["sections"][heading]["definition"], body,
                                     lines, offset + block.map[1], offset))
    for start, end, replacement in reversed(edits):
        lines[start:end] = [replacement]
    return "".join(lines)


def refresh_definitions(snapshot, root, write=False):
    changes = []
    for path in snapshot.files_under(root):
        role = match_role(ROLES_BY_PATH, str(path.relative_to(root)))
        if role is None or role.get("managed"):
            continue
        target = snapshot.repo / path
        if not snapshot.exists(path):
            raise ValueError(f"Missing regular file: {path}")
        original = target.read_bytes()
        try:
            revised = refreshed_page(original.decode("utf-8"), role).encode("utf-8")
        except ValueError as exc:
            raise ValueError(f"{path}: {exc}") from exc
        if original != revised:
            changes.append((path, original, revised))

    for path, original, revised in changes:
        if not write:
            print("".join(unified_diff(original.decode().splitlines(True), revised.decode().splitlines(True),
                                       fromfile=str(path), tofile=str(path))), end="")
            continue
        target = snapshot.repo / path
        temp = NamedTemporaryFile(dir=target.parent, delete=False)
        temporary = Path(temp.name)
        try:
            with temp:
                temp.write(revised)
            if not snapshot.exists(path) or target.read_bytes() != original:
                raise ValueError(f"{path}: changed during refresh. Review the changes and retry.")
            os.chmod(temporary, target.stat().st_mode)
            os.replace(temporary, target)
        finally:
            temporary.unlink(missing_ok=True)
    return len(changes)
