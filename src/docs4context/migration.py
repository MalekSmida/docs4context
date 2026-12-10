"""Account for every legacy source file while documentation moves into the catalog."""

import re
from collections import Counter
from pathlib import PurePosixPath
from urllib.parse import urlsplit

import yaml

from .omissions import InventoryLoader
from .repository import safe_relative

MIGRATION = "migration.yaml"
# Fields each disposition adds to source and disposition.
DISPOSITIONS = {
    "pending": set(),
    "moved": {"destinations"},
    "archived": {"location", "reason"},
    "dropped": {"reason"},
}
COMMIT = re.compile(r"/(?:blob|tree|raw)/[0-9a-f]{40}(?:/|$)")


def text(item, key, where):
    value = item[key]
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{where}: supply a nonempty string for {key}.")
    return value


def archive_location(item, where):
    location = text(item, "location", where)
    url = urlsplit(location)
    if url.scheme not in {"http", "https"} or not url.netloc:
        raise ValueError(f"{where}: location must be an http or https URL of the archived copy.")
    hosted = url.hostname in {"github.com", "gitlab.com"} and re.search(r"/(?:blob|tree|raw)/", url.path)
    if hosted and not COMMIT.search(url.path):
        raise ValueError(f"{where}: pin location to a full commit so the archived copy cannot change.")


def load_migration(snapshot, root, documents):
    """Return the source directories and each recorded source with its disposition."""
    path = root / MIGRATION
    parent = root.parent
    try:
        data = yaml.load(snapshot.read(path), Loader=InventoryLoader)
    except (ValueError, yaml.YAMLError) as exc:
        raise ValueError(f"{path}: {exc}") from exc
    if not isinstance(data, dict) or set(data) != {"format", "sources", "entries"}:
        raise ValueError(f"{path}: expected format, sources and entries.")
    if type(data["format"]) is not int or data["format"] != 1:
        raise ValueError(f"{path}: unsupported migration format. Expected format: 1.")
    if not isinstance(data["sources"], list) or not data["sources"]:
        raise ValueError(f"{path} → sources: list at least one legacy directory.")
    if not isinstance(data["entries"], list):
        raise ValueError(f"{path} → entries: expected a list (use [] when empty).")

    sources = []
    for number, value in enumerate(data["sources"], start=1):
        where = f"{path} → sources entry {number}"
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{where}: supply a directory path.")
        directory = parent / safe_relative(value)
        if directory.is_relative_to(root) or root.is_relative_to(directory):
            raise ValueError(f"{where}: name a legacy directory outside {root}.")
        sources.append(directory)

    entries = {}
    for number, item in enumerate(data["entries"], start=1):
        where = f"{path} → entries entry {number}"
        if not isinstance(item, dict) or not {"source", "disposition"} <= set(item):
            raise ValueError(f"{where}: expected source and disposition.")
        source = parent / safe_relative(text(item, "source", where))
        where = f"{where} ({item['source']})"
        disposition = item["disposition"]
        if disposition not in DISPOSITIONS:
            raise ValueError(f"{where}: disposition must be one of {', '.join(DISPOSITIONS)}.")
        fields = {"source", "disposition"} | DISPOSITIONS[disposition]
        if set(item) != fields:
            raise ValueError(f"{where}: a {disposition} entry uses exactly {', '.join(sorted(fields))}.")
        if not any(source.is_relative_to(directory) for directory in sources):
            raise ValueError(f"{where}: list the directory of this file under sources.")
        if source in entries:
            raise ValueError(f"{where}: duplicate source entry.")
        if "reason" in fields:
            text(item, "reason", where)
        if disposition == "archived":
            archive_location(item, where)
        if disposition == "moved":
            destinations = item["destinations"]
            if not isinstance(destinations, list) or not destinations:
                raise ValueError(f"{where}: list at least one destination page.")
            for destination in destinations:
                if not isinstance(destination, str) or root / PurePosixPath(destination) not in documents:
                    raise ValueError(f"{where}: destination {destination!r} is not an existing catalog page. "
                                     f"Use its path relative to {root}.")
        entries[source] = disposition
    return sources, entries


def check_migration(snapshot, root, documents, links):
    """Report unrecorded sources and pages that still depend on a source due to leave."""
    path = root / MIGRATION
    try:
        sources, entries = load_migration(snapshot, root, documents)
    except ValueError as exc:
        return [str(exc)]
    errors = []
    for directory in sources:
        for source in snapshot.files_under(directory):
            if source not in entries:
                relative = source.relative_to(root.parent)
                errors.append(f"{path} → entries: add {relative} with a disposition "
                              f"({', '.join(DISPOSITIONS)}).")
    for page, targets in sorted(links.items()):
        for target in sorted(targets):
            disposition = entries.get(target, "pending")
            if disposition != "pending":
                errors.append(f"{page} → Reference: {target} is recorded as {disposition} in {path}. "
                              "Carry the content this page needs into the page, then remove the link.")
    return errors


def migration_summary(snapshot, root, documents):
    """Describe progress for a valid ledger, or return None when there is none."""
    if not snapshot.exists(root / MIGRATION):
        return None
    _, entries = load_migration(snapshot, root, documents)
    counts = Counter(entries.values())
    summary = ", ".join(f"{counts[name]} {name}" for name in DISPOSITIONS)
    removable = sum(1 for source, disposition in entries.items()
                    if disposition != "pending" and snapshot.exists(source))
    line = f"Migration: {summary}."
    if removable:
        label = "source is" if removable == 1 else "sources are"
        line += f" {removable} recorded {label} still present and can be deleted."
    return line
