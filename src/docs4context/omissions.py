"""Document states and applicability decisions shared by working-tree and staged checks."""

from dataclasses import dataclass, field
from pathlib import PurePosixPath

import yaml

from .repository import INVENTORY, ROLES_BY_PATH


# A historical page is a dated record kept as written, not a description of current behavior.
STATES = ("example", "current", "historical")
STATE_CHOICES = "example, current or historical"


class InventoryLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep)
        if len(mapping) != len(node.value):
            raise ValueError("Duplicate YAML key. Keep each key only once.")
        return mapping


@dataclass
class DocumentInventory:
    catalog: int = 1
    states: dict[str, str] = field(default_factory=dict)
    omitted_files: dict[str, str] = field(default_factory=dict)
    omitted_sections: dict[str, dict[str, str]] = field(default_factory=dict)


def missing_hint(file, definition, section=None):
    entry = {"path": file}
    group = "files"
    if section is not None:
        group = "sections"
        entry["section"] = section
    entry.update(definition=definition, reason="")
    template = yaml.safe_dump([entry], sort_keys=False, width=1000).rstrip()
    return f"If it does not apply, record why under not_applicable.{group} in {INVENTORY}:\n{template}"


def file_definition(roles, file, where):
    role = roles.get(file)
    if role is None:
        raise ValueError(f"{where}: use an exact catalog path or family pattern.")
    if role.get("required"):
        raise ValueError(f"{where}: mandatory document. Restore the page and remove this entry.")
    return role["definition"]


def match_role(roles, file):
    relative = PurePosixPath(file)
    if file != str(relative) or "*" in file:
        return None
    if file in roles:
        return roles[file]
    for pattern, role in roles.items():
        if "*" not in pattern:
            continue
        family = PurePosixPath(pattern)
        prefix, _, suffix = family.name.partition("*")
        if relative.parent == family.parent and relative.match(family.name):
            subject = relative.name.removeprefix(prefix).removesuffix(suffix)
            if subject.strip():
                return role
    return None


def expected_title(role, file):
    """Return the level-one title: the catalog title, plus the subject of a family instance."""
    family = PurePosixPath(role["path"]).name
    if "*" not in family:
        return role["title"]
    prefix, _, suffix = family.partition("*")
    subject = PurePosixPath(file).name.removeprefix(prefix).removesuffix(suffix)
    return f"{role['title']} - {subject}"


def document_role(roles, file, where):
    role = match_role(roles, file)
    if role is not None:
        return role
    raise ValueError(f"{where}: use the concrete path of a catalog document.")


def section_definition(roles, file, section, where, snapshot, root):
    role = document_role(roles, file, where)
    if not snapshot.exists(root / file):
        raise ValueError(f"{where}: a section omission needs an existing catalog document. "
                         f"Restore {root / file}, or remove its section omission and run check again "
                         "to review the absent document.")
    rule = role["sections"].get(section)
    if not rule or not rule.get("optional"):
        raise ValueError(f"{where}: only an exact, optional catalog heading may be omitted.")
    return rule["definition"]


def entries(group, name, fields, where):
    items = group[name]
    if not isinstance(items, list):
        raise ValueError(f"{where}.{name}: expected a list (use [] when empty).")
    for number, item in enumerate(items, start=1):
        location = f"{where}.{name} entry {number}"
        if not isinstance(item, dict) or set(item) != fields:
            raise ValueError(f"{location}: expected fields {', '.join(sorted(fields))}.")
        for key in sorted(fields):
            if not isinstance(item[key], str) or not item[key].strip():
                raise ValueError(f"{location}: supply a nonempty string for {key}.")
        yield item, f"{location} ({item['path']})"


def require_definition(entry, expected, where):
    if entry["definition"] != expected:
        raise ValueError(f"{where}: use the catalog definition: {expected}")


def read_inventory(snapshot, path):
    if not snapshot.exists(path):
        raise ValueError(f"{path}: missing document inventory.")
    try:
        data = yaml.load(snapshot.read(path), Loader=InventoryLoader)
    except (ValueError, yaml.YAMLError) as exc:
        raise ValueError(f"{path}: {exc}") from exc
    if not isinstance(data, dict) or "format" not in data:
        raise ValueError(f"{path}: expected format field.")
    if type(data["format"]) is not int or data["format"] != 1:
        raise ValueError(f"{path}: unsupported inventory format. Expected format: 1.")
    if set(data) - {"catalog"} != {"format", "applicable", "not_applicable"}:
        raise ValueError(f"{path}: expected format, applicable and not_applicable.")
    # An inventory written before catalog versions existed follows catalog 1.
    if type(data.get("catalog", 1)) is not int or data.get("catalog", 1) < 1:
        raise ValueError(f"{path}: catalog must be a positive whole number.")
    return data


def load_inventory(snapshot, root):
    path = root / INVENTORY
    data = read_inventory(snapshot, path)
    applicable = data["applicable"]
    omitted = data["not_applicable"]
    if not isinstance(applicable, dict) or set(applicable) != {"files"}:
        raise ValueError(f"{path} → applicable: expected only files.")
    if not isinstance(omitted, dict) or set(omitted) != {"files", "sections"}:
        raise ValueError(f"{path} → not_applicable: expected files and sections.")

    inventory = DocumentInventory(catalog=data.get("catalog", 1))
    for item, where in entries(applicable, "files", {"path", "definition", "state"}, f"{path} → applicable"):
        file = item["path"]
        require_definition(item, document_role(ROLES_BY_PATH, file, where)["definition"], where)
        if file in inventory.states:
            raise ValueError(f"{where}: duplicate file entry.")
        if item["state"] not in STATES:
            raise ValueError(f"{where}: state must be {STATE_CHOICES}.")
        inventory.states[file] = item["state"]

    where_omitted = f"{path} → not_applicable"
    fields = {"path", "definition", "reason"}
    for item, where in entries(omitted, "files", fields, where_omitted):
        file = item["path"]
        require_definition(item, file_definition(ROLES_BY_PATH, file, where), where)
        if file in inventory.omitted_files:
            raise ValueError(f"{where}: duplicate file entry.")
        inventory.omitted_files[file] = item["reason"]

    for item, where in entries(omitted, "sections", fields | {"section"}, where_omitted):
        file, section = item["path"], item["section"]
        where = f"{where} → {section}"
        require_definition(item, section_definition(ROLES_BY_PATH, file, section, where, snapshot, root), where)
        headings = inventory.omitted_sections.setdefault(file, {})
        if section in headings:
            raise ValueError(f"{where}: duplicate section entry.")
        headings[section] = item["reason"]
    return inventory
