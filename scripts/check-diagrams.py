"""Check that termaid can render the documentation’s Mermaid examples."""

import sys
from pathlib import Path

import termaid
from markdown_it import MarkdownIt


MARKDOWN = MarkdownIt("commonmark")
ROOT = Path(__file__).resolve().parents[1]


def diagrams(path):
    if path.suffix == ".mmd":
        yield str(path), path.read_text(encoding="utf-8")
    elif path.suffix == ".md":
        for token in MARKDOWN.parse(path.read_text(encoding="utf-8")):
            if token.type == "fence" and token.info.strip() == "mermaid":
                yield f"{path}:{token.map[0] + 1}", token.content


def main(paths):
    checked = 0
    failed = False
    for path in paths:
        if not path.exists():
            print(f"{path}: input does not exist.", file=sys.stderr)
            failed = True
            continue
        files = sorted(path.rglob("*")) if path.is_dir() else [path]
        for file in files:
            if file.is_dir():
                continue
            for location, source in diagrams(file):
                checked += 1
                try:
                    if not termaid.render(source).strip():
                        raise ValueError(termaid.type_problem(source) or "Diagram produced no output.")
                except ValueError as exc:
                    print(f"{location}: {exc}", file=sys.stderr)
                    failed = True
    if not failed:
        print(f"Rendered {checked} Mermaid diagrams with termaid.")
    return int(failed)


if __name__ == "__main__":
    targets = list(map(Path, sys.argv[1:])) or [ROOT / "src/docs4context/example", ROOT / "docs4context"]
    sys.exit(main(targets))
