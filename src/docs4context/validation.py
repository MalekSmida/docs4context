"""Validate typed sections using the Markdown block and inline syntax trees."""

import json
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import PurePosixPath
from urllib.parse import urlsplit

import yaml
from markdown_it import MarkdownIt
from markdown_it.tree import SyntaxTreeNode

from .examples import example_hint, example_page, validation_command
from .migration import MIGRATION, check_migration
from .omissions import (STATE_CHOICES, InventoryLoader, expected_title, load_inventory, match_role, read_inventory,
                        missing_hint)
from .repository import CATALOG, INVENTORY, REMOVED_SECTIONS, ROLES_BY_PATH, local_target

MARKDOWN = MarkdownIt("commonmark").enable("table")


def plain(node):
    return "".join(
        part.content for part in node.walk()
        if part.type in {"text", "code_inline"}
    ).strip()


def is_subheading(block, name):
    return block.type == "heading" and block.tag == "h3" and plain(block) == name


def links(blocks, images=False):
    for block in blocks:
        for node in block.walk():
            if node.type == "link":
                yield node.attrs["href"]
            elif images and node.type == "image":
                yield node.attrs["src"]


def check_links(snapshot, path, blocks, errors):
    references = set()
    for href in links(blocks, images=True):
        try:
            target = local_target(path, href)
            if target is None:
                continue
            references.add(target)
            if not snapshot.exists(target):
                errors.append(f"{path} → Reference: Missing file for {href!r}.")
        except ValueError as exc:
            errors.append(f"{path} → Reference: {exc}")
    return references


class FrontMatterLoader(InventoryLoader):
    """Keep date scalars as text so quoted and unquoted dates follow the same rule."""


FrontMatterLoader.add_constructor("tag:yaml.org,2002:timestamp", yaml.SafeLoader.construct_scalar)


def parse_page(text):
    lines = text.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("Expected YAML front matter between --- lines.")
    end = lines.index("---", 1)
    try:
        metadata = yaml.load("\n".join(lines[1:end]), Loader=FrontMatterLoader)
    except yaml.YAMLError as exc:
        raise ValueError(f"Invalid YAML front matter: {exc}") from exc
    if not isinstance(metadata, dict):
        raise ValueError("Expected a mapping in the YAML front matter.")
    body = "\n".join(lines[end + 1:])
    return metadata, SyntaxTreeNode(MARKDOWN.parse(body)), end + 1


def table_fits(node, required):
    if node.type != "table":
        return False
    headers = [plain(cell).casefold() for cell in node.walk() if cell.type == "th"]
    if not all(column.casefold() in headers for column in required):
        return False
    positions = [headers.index(column.casefold()) for column in required]
    rows = [row for body in node.children if body.type == "tbody" for row in body.children]
    return bool(rows) and all(
        all(plain(row.children[index]) for index in positions) for row in rows
    )


def relationship_flowchart_fits(body, view):
    # Ignore captions so that text like "A --> B" inside one node cannot supply the edge.
    connections = re.sub(r'"[^"\n]*"|\[[^\]\n]*\]|\([^()\n]*\)|\{[^{}\n]*\}', "_", body)
    directed = r"(?:-{2,}|={2,}|-?\.+-)>"
    edge = directed
    if view == "actor-goal":
        boundary = re.search(r"^subgraph[ \t]+\S.*?^end[ \t]*;?$", body, re.MULTILINE | re.DOTALL)
        if not boundary:
            return False
        edge = "(?:" + directed + "|-{3,})"
    connection = r"[\w)\]}][ \t]*" + edge + r"[ \t]*(?:\|[^|\n]*\|[ \t]*)?\w"
    return bool(re.search(connection, connections))


def positioning_chart_fits(body):
    if not all(re.search(rf"^{axis}-axis[ \t]+\S", body, re.MULTILINE) for axis in ("x", "y")):
        return False
    coordinate = r"(?:0(?:\.\d+)?|1(?:\.0+)?|\.\d+)"
    point = rf"^(\S[^\n]*?):[ \t]*\[[ \t]*{coordinate}[ \t]*,[ \t]*{coordinate}[ \t]*\]"
    labels = {name.partition(":::")[0].strip() for name in re.findall(point, body, re.MULTILINE)}
    return len(labels) >= 2


def diagram_fits(source, view):
    lines = [
        line.strip() for line in source.splitlines()
        if line.strip() and not line.lstrip().startswith("%%")
    ]
    if len(lines) < 2:
        return False
    family = lines[0].split()[0]
    body = "\n".join(lines[1:])
    if view == "er":
        # A relationship statement names two entities and their cardinalities.
        return family == "erDiagram" and bool(re.search(
            r'^\s*(?:"[^"]+"|[\w-]+)\s+[|o}{]{2}(?:--|\.\.)[|o}{]{2}\s+(?:"[^"]+"|[\w-]+)\s*:\s*\S',
            body, re.MULTILINE,
        ))
    if family not in CATALOG["diagrams"][view]:
        return False
    if view in {"actor-goal", "package-dependency"}:
        return relationship_flowchart_fits(body, view)
    if family == "quadrantChart":
        return positioning_chart_fits(body)
    if family == "classDiagram":
        association = r'^\s*\w+(?:\s*"[^"]+")?\s*[<|*o]*(?:--|\.\.)[>|*o]*(?:\s*"[^"]+")?\s*\w+'
        return bool(re.search(association, body, re.MULTILINE))
    if family in {"flowchart", "graph"}:
        return bool(re.search(r"(?:-->|---|==>|-\.->|\[[^\]]+\]|\([^)]+\))", body))
    if family == "sequenceDiagram":
        return bool(re.search(r"\S\s*-{1,2}(?:>>?|[x)])\+?-?\s*\S+\s*:", body))
    if family.startswith("stateDiagram"):
        return "-->" in body or "state " in body
    return bool(body)


def is_openapi(text):
    try:
        schema = yaml.safe_load(text)
    except yaml.YAMLError:
        return False
    return isinstance(schema, dict) and ("openapi" in schema or "swagger" in schema)


class Document:
    def __init__(self, snapshot, path):
        self.snapshot = snapshot
        self.path = path
        self.meta, self.tree, _ = parse_page(snapshot.read(path))
        self.sections = {}
        self.errors = []
        self.references = set()
        self.titles = []
        heading = None
        for block in self.tree.children:
            if block.type != "heading":
                if heading is None:
                    self.error("Structure", "Put document content under its catalog level-two heading.")
                else:
                    self.sections[heading].append(block)
                continue
            name = plain(block)
            if block.tag == "h1":
                self.titles.append(name)
                heading = None
            elif block.tag == "h2":
                heading = name
                if len(self.titles) != 1:
                    self.error(heading, "Place sections under the document title.")
                if heading in self.sections:
                    self.error(heading, "Duplicate heading.")
                self.sections[heading] = []
            elif heading is not None:
                self.sections[heading].append(block)
            else:
                self.error(name, "Place subsections under a catalog level-two heading.")

    def error(self, heading, message):
        self.errors.append(f"{self.path} → {heading}: {message}")

    def diagram_sources(self, blocks):
        for block in blocks:
            if block.type == "fence" and block.info.strip() == "mermaid":
                yield block.content
        for href in links(blocks):
            path = local_target(self.path, href)
            if path and path.suffix == ".mmd" and self.snapshot.exists(path):
                yield self.snapshot.read(path)

    def has_api_contract(self, blocks):
        for block in blocks:
            if block.type == "fence" and block.info.strip() in {"yaml", "yml", "json"}:
                if is_openapi(block.content):
                    return True
        for href in links(blocks):
            path = local_target(self.path, href)
            suffix = PurePosixPath(urlsplit(href).path).suffix.lower()
            if suffix not in {".json", ".yaml", ".yml", ".graphql", ".graphqls", ".gql", ".proto"}:
                continue
            if path is None:
                return True  # Only the URL form is checked offline.
            if not self.snapshot.exists(path):
                continue
            text = self.snapshot.read(path)
            if suffix == ".proto":
                if re.search(r"\bservice\s+\w+\s*\{", text):
                    return True
            elif suffix in {".graphql", ".graphqls", ".gql"}:
                if re.search(r"\b(?:type|schema)\s+(?:\w+\s*)?\{", text):
                    return True
            elif is_openapi(text):
                return True
        return False

    def has_data_model(self, blocks):
        if any(diagram_fits(src, "er") for src in self.diagram_sources(blocks)):
            return True
        for node in blocks:
            if node.type != "fence" or node.info.strip() != "json":
                continue
            try:
                model = json.loads(node.content)
            except ValueError:
                continue
            if isinstance(model, dict) and model.get("type") == "object":
                properties = model.get("properties")
                if isinstance(properties, dict) and properties:
                    return True
        return False

    def fits(self, rule, blocks):
        if isinstance(rule, dict):
            if "any" in rule:
                return any(self.fits(option, blocks) for option in rule["any"])
            if "all" in rule:
                return all(self.fits(part, blocks) for part in rule["all"])
            if "table" in rule:
                return any(table_fits(node, rule["table"]) for node in blocks)
            if "diagram" in rule:
                return any(diagram_fits(src, rule["diagram"]) for src in self.diagram_sources(blocks))
            if "link" in rule:
                target = self.path.parent / rule["link"]
                return any(local_target(self.path, href) == target for href in links(blocks))
            if "enum" in rule:
                return len(blocks) == 1 and plain(blocks[0]) in rule["enum"]
        if rule == "data-model":
            return self.has_data_model(blocks)
        if rule == "api-contract":
            return self.has_api_contract(blocks)
        if rule == "reference":
            return any(links(blocks))
        if rule == "visual":
            return any(n.type == "image" and n.content.strip() for b in blocks for n in b.walk())
        if rule in ("tree", "example"):
            return any(b.type == "fence" and b.info.strip() and b.info.strip() != "mermaid" and b.content.strip() for b in blocks)
        kind = {"list": "bullet_list", "procedure": "ordered_list", "prose": "paragraph"}[rule]
        return any(b.type == kind and plain(b) for b in blocks)

    def validate(self, role, inventory, relative):
        self.references = check_links(self.snapshot, self.path, self.tree.children, self.errors)
        title = expected_title(role, relative)
        if self.titles != [title]:
            self.error("Title", f"Use exactly one level-one title: {title}.")
        if set(self.meta) != {"definition", "created", "updated"}:
            self.error("Front matter", "Use only definition, created and updated.")
        if self.meta.get("definition") != role["definition"]:
            self.error("Front matter", f"Use the full document definition: {role['definition']}")
        dates = {}
        for field in ("created", "updated"):
            value = self.meta.get(field)
            try:
                parsed = date.fromisoformat(value)
                if parsed.isoformat() != value:
                    raise ValueError
                dates[field] = parsed
            except (TypeError, ValueError):
                self.error("Front matter", f"Set {field} to a calendar date in YYYY-MM-DD form.")
        if len(dates) == 2 and dates["updated"] < dates["created"]:
            self.error("Front matter", "Set updated to the creation date or a later date.")
        omitted = inventory.omitted_sections.get(relative, {})
        for heading, spec in role["sections"].items():
            if heading in omitted:
                if heading in self.sections:
                    self.error(heading, f"Heading exists. Remove its stale entry from {INVENTORY}.")
            elif heading not in self.sections:
                correction = f"Missing level-two heading. Add ## {heading} to this document."
                correction += example_hint(role["path"], heading)
                if spec.get("optional"):
                    correction += " " + missing_hint(relative, spec["definition"], heading)
                self.error(heading, correction)

        for heading, blocks in self.sections.items():
            spec = role["sections"].get(heading)
            if spec is None:
                owner = REMOVED_SECTIONS.get(role["path"], {}).get(heading)
                self.error(heading, f"This section left the catalog. Move its content to {owner}, then delete the heading here."
                           if owner else "Use a level-two heading from the catalog for this document.")
                continue
            if (len(blocks) < 3 or not is_subheading(blocks[0], "Definition")
                    or blocks[1].type != "paragraph"
                    or blocks[1].children[0].content != spec["definition"]
                    or not is_subheading(blocks[2], "Content")):
                self.error(heading, f"Use ### Definition with the catalog question: {spec['definition']} "
                                    "Follow it with ### Content.")
                continue
            blocks = blocks[3:]
            if any(block.type == "heading" and block.tag == "h3" for block in blocks):
                self.error(heading, "Keep exactly one Definition and one Content subsection. "
                                    "Organize a long answer with level-four or deeper headings under Content.")
            rule = spec["content"]
            if not self.fits(rule, blocks):
                self.error(heading, f"Expected {describe(rule)}. {spec['definition']}")


def describe(rule):
    if rule == "data-model":
        return "a Mermaid ER diagram with an entity relationship or a typed JSON object schema"
    if isinstance(rule, str):
        return {"reference": "a Markdown reference", "procedure": "numbered steps",
                "api-contract": "inline OpenAPI or a reference to an OpenAPI, GraphQL or protobuf contract",
                "example": "a nonempty labeled example fence"}.get(rule, rule)
    if "any" in rule:
        return " or ".join(describe(option) for option in rule["any"])
    if "all" in rule:
        return " and ".join(describe(part) for part in rule["all"])
    if "link" in rule:
        return "a link to " + rule["link"]
    if "diagram" in rule:
        return f"a Mermaid {rule['diagram']} diagram under this heading"
    if "enum" in rule:
        return "one of " + ", ".join(rule["enum"])
    return "a populated table with columns " + ", ".join(rule["table"])


def check_managed_file(snapshot, path, errors):
    """Compare a kit-managed file with its template and return whether it differs."""
    template = example_page(path.name)
    actual = snapshot.read(path).replace("\r\n", "\n")
    if path.name == "README.md":
        # init stamps the front matter; Document validates the calendar dates.
        date_field = r"""(?m)^(created|updated): ["']?[0-9]{4}-[0-9]{2}-[0-9]{2}["']?$"""
        actual = re.sub(date_field, r"\1: <date>", actual)
        template = re.sub(date_field, r"\1: <date>", template)
        pinned = template.replace("`docs4context check`", f"`{validation_command()} check`")
        if actual == pinned:
            return False
    if actual != template:
        errors.append(f"{path}: Docs4Context manages this file. Restore it with "
                      "docs4context upgrade --write using the same kit installation.")
        return True
    return False


def check(snapshot, root, inventory=None):
    errors = []
    counts = Counter()
    documents = set()
    # Read the catalog version first: an inventory written for another catalog may name paths this one lacks.
    followed = inventory.catalog if inventory else read_inventory(snapshot, root / INVENTORY).get("catalog", 1)
    if followed != CATALOG["version"]:
        action = ("Run docs4context upgrade to preview the changes, then docs4context upgrade --write."
                  if followed < CATALOG["version"] else "Use the kit version recorded in README.md.")
        return [f"{root / INVENTORY}: this documentation follows catalog {followed} and the "
                f"installed kit provides catalog {CATALOG['version']}. {action}"], counts
    if inventory is None:
        inventory = load_inventory(snapshot, root)
    by_role = defaultdict(list)
    evidence = set()
    referenced = set()
    families = {PurePosixPath(name).parent: name for name in ROLES_BY_PATH if "*" in name}
    for path in snapshot.files_under(root):
        relative = path.relative_to(root)
        if path == root / CATALOG["license_file"] and snapshot.exists(path):
            continue
        if path == root / INVENTORY:
            continue
        if path == root / MIGRATION and snapshot.exists(path):
            continue
        if path in {root / name for name in CATALOG["agent_pointers"]}:
            try:
                check_managed_file(snapshot, path, errors)
                pointer = SyntaxTreeNode(MARKDOWN.parse(snapshot.read(path)))
                check_links(snapshot, path, pointer.children, errors)
            except (OSError, ValueError) as exc:
                errors.append(f"{path}: {exc}")
            continue
        role = match_role(ROLES_BY_PATH, str(relative))
        if role:
            by_role[role["path"]].append(path)
        elif path.suffix.lower() in CATALOG["evidence_extensions"] and snapshot.exists(path):
            evidence.add(path)
        elif relative.parent in families and path.suffix == ".md":
            expected = PurePosixPath(families[relative.parent]).name.replace("*", "<custom>")
            errors.append(f"{path}: rename this family document using {expected}.")
        else:
            errors.append(f"{path}: outside the catalog. Move this file outside {root}.")
    for name, role in ROLES_BY_PATH.items():
        pattern = root / name
        paths = by_role[name]
        present = bool(paths)
        if name in inventory.omitted_files:
            if present:
                errors.append(f"{pattern}: document exists. Remove its stale entry from {root / INVENTORY}.")
            continue
        if not present:
            if "*" in name:
                action = "Add a document here with a subject in place of *."
            else:
                action = "Add the document at this path."
            label = "missing mandatory document" if role.get("required") else "missing document"
            message = f"{pattern}: {label}. {action}{example_hint(name)}"
            if not role.get("required"):
                message += " " + missing_hint(name, role["definition"])
            errors.append(message)
            continue
        for path in paths:
            documents.add(path)
            try:
                if role.get("managed"):
                    check_managed_file(snapshot, path, errors)
                doc = Document(snapshot, path)
                relative = str(path.relative_to(root))
                doc.validate(role, inventory, relative)
                referenced.update(doc.references)
                errors.extend(doc.errors)
                if relative in inventory.states:
                    counts[inventory.states[relative]] += 1
                else:
                    errors.append(f"{root / INVENTORY} → applicable.files: add {relative} with its "
                                  f"definition ({role['definition']}) and state ({STATE_CHOICES}).")
            except (ValueError, OSError) as exc:
                errors.append(f"{path}: {exc}")
    for path in sorted(evidence - referenced):
        errors.append(f"{path}: link this supporting artifact from its owning page or move it outside {root}.")
    for relative in sorted(set(inventory.states) - {str(p.relative_to(root)) for p in documents}):
        errors.append(f"{root / INVENTORY} → applicable.files → {relative}: remove the stale entry or restore the catalog document.")
    if snapshot.exists(root / MIGRATION):
        errors.extend(check_migration(snapshot, root, documents))
    counts["omitted files/families"] = len(inventory.omitted_files)
    counts["omitted sections"] = sum(map(len, inventory.omitted_sections.values()))
    return errors, counts
