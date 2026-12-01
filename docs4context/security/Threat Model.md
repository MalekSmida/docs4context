---
definition: Identifies assets, trust boundaries, threats, and mitigations.
created: 2026-11-30
updated: 2026-12-01
---

# Threat Model

## Assets and assumptions

### Definition

Which assets need protection, and what assumptions govern their use?

### Content

| Asset | Assumption |
| --- | --- |
| Existing working files | A maintainer authorizes creating the scaffold only inside the repository. |
| Commit contents | A reviewer expects checks to use staged documents and referenced files. |

## Data flow diagram (DFD) and trust boundaries

### Definition

What data crosses each trust boundary, who sends and receives it, and where are access or integrity checks performed?

### Content

```mermaid
flowchart LR
    config[Consumer paths and links] --> reader[Repository reader]
    reader --> files[Local regular files]
    reader --> blobs[Staged Git blobs]
```

## Threats and mitigations

### Definition

Which assets does each threat affect, and which controls mitigate it?

### Content

| Threat | Asset | Control |
| --- | --- | --- |
| Path leads outside the repository | Existing files | Repository-relative path checks and symlink checks on initialization targets. |
| Working-tree fix hides invalid staged content | Reviewed commit | Staged reads use recorded blob IDs. |

## Residual risks

### Definition

Who owns the remaining risks, and how has each been addressed?

### Content

| Risk | Owner | Status |
| --- | --- | --- |
| An author records an inaccurate reason or claim | Consumer reviewer | Requires review against project evidence. |

## Verification

### Definition

What evidence demonstrates that the controls work?

### Content

[Initialization and staged-file regression tests](../../tests/test_validation.py)
