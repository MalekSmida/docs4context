# Git workflow

## Naming

Use Conventional Commits for commit subjects. Docs4Context also uses the commit type in task branch names and the commit subject format for pull request titles. [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/)

| Item | Project convention | Example |
| --- | --- | --- |
| Task branch | `<type>/<short-kebab-case-description>` | `fix/reject-stale-omissions` |
| Commit subject | `<type>(<optional-scope>): <imperative description>`. Omit the parentheses when there is no scope. | `fix(validator): reject stale section omissions` |
| PR title | Use the commit subject format and summarize the whole change. When squash merging, use this title as the commit subject. | `fix(validator): reject stale omissions in documentation checks` |

Choose the type for each commit by what it changes. Use `feat` for new behavior, `fix` for a bug fix, and `docs` for documentation. Other common types include `test`, `refactor`, `perf`, `build`, `ci`, and `chore`. Use the primary change type for the branch and PR. A `fix` PR can include a `test` commit.

Mark a breaking change with `!` before the colon, as in `feat(cli)!: require an explicit documentation root`, or explain the incompatibility in a `BREAKING CHANGE:` commit footer. Keep the breaking-change marker or footer when squash merging.

## Delivery

- **Choose the checkout.** Advice, proposals and reviews can be delivered in the reply. Before editing, inspect `git worktree list` and `git status --short --branch`. Run edits, checks, staging and commits from the checkout selected for the task.
- **Start work.** Run `git pull --ff-only` on local `main` before creating a task branch or starting edits directly on `main`. Use a task branch in a linked worktree under `../docs4context.worktrees/`, relative to the primary Docs4Context checkout. When resuming an existing task, reuse its worktree and pull its tracking branch with `git pull --ff-only` before editing if an upstream is configured. Work directly on local `main` only when the user explicitly asks.
- **Verify the commit.** If unrelated work is already staged, preserve that index and use a clean task worktree. Stage only task files or hunks. Read the full `git diff --staged`, run `git diff --staged --check`, and check the documentation with `docs4context check` as described in the [dogfooding guide](dogfooding.md).
- **Deliver the change.** After verification, commit the task changes. For a task branch, push it and open or update its pull request against `main`.
- **Verify the PR before handoff.** Confirm the PR is open against `main` and its head SHA matches the verified local commit. Include the PR link and check results in your reply, identify any pending checks, and leave the PR open for review.
- **Merge and clean up.** When the user asks to merge, merge the PR and confirm it is merged. In the primary checkout, run `git pull --ff-only` on local `main` to bring in the merged change. From the primary checkout, remove the clean task worktree, then delete its local and remote task branches. If GitHub already deleted the remote branch, only local cleanup is needed. Preserve any uncommitted work and report anything that prevented cleanup.

## Releases

When changes to the CLI, catalog, seeded examples or other package contents are ready for consumers, prepare a release. Maintainer-only changes can go through the usual PR workflow on their own.

1. In the release PR, set `[project].version` in [pyproject.toml](../../pyproject.toml) to the intended unused version and update the [release notes](<../../docs4context/engineering/Release Notes.md>).
2. After merge, verify the exact `main` commit using [Release and Rollback](<../../docs4context/platform/Release and Rollback.md#release-and-verification>). The release workflow creates `v<version>` from that commit’s `pyproject.toml`. Keep published tags fixed.
3. Dispatch the release workflow on merged `main`. It builds and tests the distributions, stages a draft, publishes the files to PyPI, verifies their hashes and a clean installation, then publishes the immutable GitHub release.
