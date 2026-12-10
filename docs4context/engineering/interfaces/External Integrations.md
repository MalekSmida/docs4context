---
definition: Documents external dependencies, exchanged data, and failure behavior.
created: 2026-11-30
updated: 2026-12-10
---

# External Integrations

## Dependencies

### Definition

Which external providers are used, for what purpose, and who owns each relationship?

### Content

```mermaid
flowchart LR
    author[Documentation author] -->|runs init, check or upgrade| kit[Docs4Context CLI]
    hook[Consumer pre-commit hook] -->|runs check --staged| kit
    kit -->|rev-parse, ls-files and cat-file| git[Git executable in the consumer environment]
    git -->|repository root, staged blob IDs and contents| kit
```

The CLI calls no network service. Git is the only external program it runs.

| Provider | Purpose | Owner |
| --- | --- | --- |
| Git executable | Resolve the repository root and read staged blob IDs and contents. | Consumer environment |

## Data exchanged

### Definition

What information is exchanged in each direction?

### Content

| Data | Direction |
| --- | --- |
| Git index entries and blob contents | Local Git process to checker |
| Exit status and diagnostics | Checker to hook runner |

## Authentication

### Definition

How does each integration authenticate, and where are its credentials referenced?

### Content

| Mechanism | Reference |
| --- | --- |
| Local operating-system access to the repository | [Repository reader](../../../src/docs4context/repository.py) |

## Degraded behavior

### Definition

How does each dependency failure affect customers?

### Content

| Dependency | Customer impact |
| --- | --- |
| Git unavailable | Staged checks fail. Ordinary commands use the current directory. |
| Hook absent | Users can run the CLI directly. |

## Contracts

### Definition

Which interfaces and terms govern the integration?

### Content

[Local Git hook](../../../src/docs4context/hooks.py) · [Package dependencies](../../../pyproject.toml)
