"""Preview and refresh catalog-owned text in existing pages and the inventory.

The catalog owns each page's level-one title, its front-matter definition, the question under
every Definition heading, and the definitions repeated in the inventory.
"""

import os
import re
from difflib import unified_diff
from pathlib import Path, PurePosixPath
from tempfile import NamedTemporaryFile

import yaml

from .examples import example_page, validation_command
from .moves import move_pages
from .omissions import expected_title, match_role
from .omissions import read_inventory
from .repository import CATALOG, EXAMPLES, INVENTORY, REMOVED_SECTIONS, ROLES_BY_PATH, write_new_files
from .validation import check_managed_file, is_subheading, parse_page, plain


def scalar(value):
    """Render one YAML scalar on a single line, quoted only when YAML requires it."""
    return yaml.safe_dump({"k": value}, width=float("inf"), allow_unicode=True)[3:].rstrip("\n")


def definition_edit(heading, definition, body, lines, start, offset):
    """Return a line edit, preserving everything owned by the author."""
    newline = "\r\n" if lines[start - 1].endswith("\r\n") else "\n"
    subheads = [block for block in body if block.type == "heading" and block.tag == "h3"]
    if (len(subheads) != 2 or not is_subheading(body[0], "Definition")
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


def front_matter_edit(lines, end, definition):
    """Return a line edit for the definition field, including any folded continuation lines."""
    start = next((i for i in range(1, end) if lines[i].startswith("definition:")), None)
    if start is None:
        raise ValueError("Add the definition field to the front matter before refreshing.")
    stop = start + 1
    while stop < end - 1 and lines[stop][:1] in (" ", "\t"):
        stop += 1
    newline = "\r\n" if lines[start].endswith("\r\n") else "\n"
    return start, stop, f"definition: {scalar(definition)}{newline}"


def refreshed_page(text, role, relative, renamed=None):
    renamed = renamed or {}
    meta, tree, offset = parse_page(text)
    lines = text.splitlines(keepends=True)
    blocks = tree.children
    headings = [i for i, block in enumerate(blocks) if block.type == "heading" and block.tag in {"h1", "h2"}]
    seen = set()
    edits = []
    if meta.get("definition") != role["definition"]:
        edits.append(front_matter_edit(lines, offset, role["definition"]))
    title = expected_title(role, relative)
    for index, end in zip(headings, headings[1:] + [len(blocks)]):
        block = blocks[index]
        body = blocks[index + 1:end]
        if block.tag == "h1":
            start, stop = (offset + number for number in block.map)
            if plain(block) != title:
                if stop - start != 1 or not lines[start].startswith("# "):
                    raise ValueError("Write the level-one title as a single # line before refreshing.")
                newline = "\r\n" if lines[start].endswith("\r\n") else "\n"
                edits.append((start, stop, f"# {title}{newline}"))
            continue
        heading = plain(block)
        if heading not in role["sections"] and heading in renamed:
            start, stop = (offset + number for number in block.map)
            if stop - start != 1 or not lines[start].startswith("## "):
                raise ValueError(f"Write the heading {heading!r} as a single ## line before upgrading.")
            newline = "\r\n" if lines[start].endswith("\r\n") else "\n"
            heading = renamed[heading]
            edits.append((start, stop, f"## {heading}{newline}"))
        if heading in REMOVED_SECTIONS.get(role["path"], {}):
            continue        # check tells the author where this content belongs now
        if heading not in role["sections"] or heading in seen:
            raise ValueError(f"Resolve unknown or duplicate heading {heading!r} before refreshing.")
        seen.add(heading)
        edits.append(definition_edit(heading, role["sections"][heading]["definition"], body,
                                     lines, offset + block.map[1], offset))
    for start, end, replacement in sorted(edits, reverse=True):
        lines[start:end] = [replacement]
    return "".join(lines)


def anchor(heading):
    """Return the link fragment that Markdown renderers derive from a heading."""
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def relinked(text, role, renames):
    """Point links at the anchors of renamed headings, in this page and from other pages."""
    for path, headings in renames.items():
        parts = (re.escape(part).replace("\\ ", "(?:\\ |%20)") for part in PurePosixPath(path).name.split("*"))
        file = "[^\\s)>#]*".join(parts)
        for old, new in headings.items():
            fragment = rf"#{re.escape(anchor(old))}(?![\w-])"
            text = re.sub(rf"({file}){fragment}", lambda match: f"{match[1]}#{anchor(new)}", text)
            if role["path"] == path:
                text = re.sub(rf"\]\({fragment}", f"](#{anchor(new)}", text)
    return text


def expected_definition(group, name, fields, section=None):
    """Return the catalog definition an inventory entry repeats, or None for check to report."""
    path = fields["path"].value
    if name == "sections":
        role = match_role(ROLES_BY_PATH, path)
        rule = role["sections"].get(section) if role else None
        return rule["definition"] if rule else None
    role = match_role(ROLES_BY_PATH, path) if group == "applicable" else ROLES_BY_PATH.get(path)
    return role["definition"] if role else None


def refreshed_inventory(text, renames=None):
    """Replace only catalog-owned scalars, leaving the author's layout and reasons untouched."""
    renames = renames or {}
    try:
        document = yaml.compose(text, Loader=yaml.SafeLoader)
    except yaml.YAMLError as exc:
        raise ValueError(f"Invalid YAML: {exc}") from exc
    edits = []
    try:
        top = {key.value: value for key, value in document.value}
        for group, name in (("applicable", "files"), ("not_applicable", "files"), ("not_applicable", "sections")):
            items = {key.value: value for key, value in top[group].value}[name]
            for item in items.value:
                fields = {key.value: value for key, value in item.value}
                section = fields["section"].value if "section" in fields else None
                role = match_role(ROLES_BY_PATH, fields["path"].value) if name == "sections" else None
                if role and section not in role["sections"] and section in renames.get(role["path"], {}):
                    section = renames[role["path"]][section]
                    node = fields["section"]
                    edits.append((node.start_mark.index, node.end_mark.index, scalar(section)))
                expected = expected_definition(group, name, fields, section)
                node = fields["definition"]
                if expected is not None and node.value != expected:
                    edits.append((node.start_mark.index, node.end_mark.index, scalar(expected)))
    except (AttributeError, KeyError, TypeError, ValueError):
        raise ValueError("Unexpected inventory shape. Run docs4context check and repair it first.") from None
    for start, end, replacement in sorted(edits, reverse=True):
        text = text[:start] + replacement + text[end:]
    return text


def refreshed_managed_file(snapshot, path, text):
    """Restore a kit-managed file from its template, keeping the README's own dates."""
    if not check_managed_file(snapshot, path, []):
        return text
    template = example_page(path.name)
    dates = dict(re.findall(r"(?m)^(created|updated): (.+)$", text))
    template = re.sub(r"(?m)^(created|updated): .+$",
                      lambda field: f"{field[1]}: {dates.get(field[1], field[0].partition(': ')[2])}", template)
    return template.replace("`docs4context check`", f"`{validation_command()} check`")


def refresh_definitions(snapshot, root, write=False, renames=None):
    """Restore catalog-owned text. renames maps a catalog path to its old and new section headings."""
    renames = renames or {}
    changes = []
    pointers = set(CATALOG["agent_pointers"])
    for path in snapshot.files_under(root):
        relative = str(path.relative_to(root))
        role = match_role(ROLES_BY_PATH, relative)
        managed = relative in pointers or (role is not None and role.get("managed"))
        if relative != INVENTORY and role is None and not managed:
            continue
        target = snapshot.repo / path
        if not snapshot.exists(path):
            raise ValueError(f"Missing regular file: {path}")
        original = target.read_bytes()
        try:
            source = original.decode("utf-8")
            if managed:
                revised = refreshed_managed_file(snapshot, path, source)
            elif role is None:
                revised = refreshed_inventory(source, renames)
            else:
                revised = refreshed_page(source, role, relative, renames.get(role["path"]))
                revised = relinked(revised, role, renames)
            revised = revised.encode("utf-8")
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


def upgrade(snapshot, root, write=False):
    """Bring documentation written for an earlier catalog to the installed one.

    Each catalog version lists the changes that cannot be derived from the catalog itself:
    managed files to add, pages to move and section headings to rename. They run once, in order,
    so skipping releases needs no extra work. The refresh restores every catalog-owned title
    and definition.
    """
    path = root / INVENTORY
    current = read_inventory(snapshot, path).get("catalog", 1)
    target = CATALOG["version"]
    if current > target:
        raise ValueError(f"{path}: written for catalog {current}, newer than this kit's catalog {target}. "
                         "Use the kit version recorded in README.md.")
    steps = [step for step in CATALOG["upgrades"] if step["version"] > current]
    added = [root / name for step in steps for name in step.get("add", []) if not snapshot.exists(root / name)]
    renames = {}
    for step in steps:
        for document, headings in step.get("rename_sections", {}).items():
            earlier = renames.setdefault(document, {})
            # A heading renamed in two successive versions goes straight to its latest name.
            for old, new in earlier.items():
                earlier[old] = headings.get(new, new)
            earlier.update({old: new for old, new in headings.items() if old not in earlier})
    for file in added:
        print(f"{'Added' if write else 'Would add'} {file}.")
    if write:
        write_new_files(snapshot.repo, {file: (EXAMPLES / file.name).read_bytes() for file in added})
    moved = move_pages(snapshot, root, steps, write)
    changed = refresh_definitions(snapshot, root, write, renames)
    if current != target:
        print(f"{'Recorded' if write else 'Would record'} catalog {target} in {path}.")
        if write:
            file = snapshot.repo / path
            text = file.read_text(encoding="utf-8")
            stamp = f"catalog: {target}"
            if re.search(r"(?m)^catalog:.*$", text):
                text = re.sub(r"(?m)^catalog:.*$", stamp, text, count=1)
            else:
                text = re.sub(r"(?m)^(format:.*)$", lambda line: f"{line[1]}\n{stamp}", text, count=1)
            file.write_text(text, encoding="utf-8")
    return len(added) + moved + changed + (current != target)
