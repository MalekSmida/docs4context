---
definition: Documents capacity limits, scaling decisions, and operating costs.
created: 2026-12-01
updated: 2026-12-01
---

# Capacity and Cost

## Drivers

### Definition

Which measurable factors drive the cost of each workload?

### Content

The optional hook checks the full staged documentation on every commit, including code-only commits. The cost a consumer experiences is time waiting for the process on their machine or CI runner. Docs4Context provisions no compute. [Hook entry point](../../src/docs4context/hooks.py)

| Workload | Unit | Cost driver |
| --- | --- | --- |
| Working-tree validation | One complete check | Markdown pages and their section rules, inventory entries, local reference lookups. |
| Staged validation | One complete proposed commit | The same validation work plus enumeration of Git index entries and reads of staged blobs. |

## Bottlenecks

### Definition

What resource ceilings apply, and how would reaching them affect customers?

### Content

| Limit | Effect |
| --- | --- |
| More repeatable pages, links and inventory entries | Adds parsing and validation work even when a commit touches only code. |
| Staged blob reads | Each requested text blob uses a Git subprocess. Runner process-start and filesystem costs can change the difference between the two modes. |

## Scaling

### Definition

What triggers scaling, which actions follow, and what limits apply?

### Content

| Trigger | Action | Ceiling |
| --- | --- | --- |
| Contributors report slow commits as a documentation set grows | Time both modes against the same staged tree. Record runner, page count and elapsed time, then locate the dominant reads or parsing work. | The measured range below ends at 170 pages. Beyond it, measure a representative repository. |
| Staged checks become disproportionately slow | Profile Git calls before considering batched blob reads. Preserve the complete index and staged reference semantics in any optimization. | Checking only changed files misses incoming references and deletions. |

## Capacity evidence

### Definition

Which measurements support the capacity assumptions?

### Content

On 1 December 2026, tested revision 3443810 in a disposable local Git repository on Linux x86_64 with Python 3.14.4 and Git 2.53.0. The first fixture was the initialized 85-page example. The second added 85 byte-identical copies of the seeded Defect Report with distinct family filenames and corresponding inventory entries. Stage the full tree for each fixture. Warm each command once, then time three separate CLI processes from launch to exit. All checks passed.

| Pages | Mode | Three wall-clock observations (seconds) | Median (seconds) |
| ---: | --- | --- | ---: |
| 85 | Working tree | 0.254, 0.249, 0.255 | 0.254 |
| 85 | Git index | 0.358, 0.364, 0.359 | 0.359 |
| 170 | Working tree | 0.362, 0.355, 0.366 | 0.362 |
| 170 | Git index | 0.583, 0.606, 0.596 | 0.596 |

The extra pages are short, repeatable records. These timings do not estimate the cost of large binary artifacts, a repository with a much larger Git index, networked storage, or another team's CI minutes. They establish a local comparison a maintainer can repeat before changing validation. [Fixture source](<../../src/docs4context/example/engineering/defects/Defect Report - Receipt status after refresh.md>) · [Snapshot reads](../../src/docs4context/repository.py)
