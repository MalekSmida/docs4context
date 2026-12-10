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
- **Verify the commit.** If unrelated work is already staged, preserve that index and use a clean task worktree. Stage only task files or hunks. Read the full `git diff --staged`, run `git diff --staged --check`, and check the documentation with `docs4context check` as described in the [dogfooding guide](dogfooding.md). For a consumer-facing change, confirm the staged diff includes its version and release notes entry as described under [Releases](#version-every-consumer-facing-change).
- **Deliver the change.** After verification, commit the task changes. For a task branch, push it and open or update its pull request against `main`.
- **Verify the PR before handoff.** Confirm the PR is open against `main` and its head SHA matches the verified local commit. Include the PR link and check results in your reply, identify any pending checks, and leave the PR open for review.
- **Merge and clean up.** When the user asks to merge, merge the PR and confirm it is merged. In the primary checkout, run `git pull --ff-only` on local `main` to bring in the merged change. From the primary checkout, remove the clean task worktree, then delete its local and remote task branches. If GitHub already deleted the remote branch, only local cleanup is needed. Preserve any uncommitted work and report anything that prevented cleanup.

## Releases

### Version every consumer-facing change

A change is consumer-facing when it alters what a consumer installs: the CLI, the validator, the catalog, the seeded examples or the package dependencies. These live under `src/docs4context/` and in [pyproject.toml](../../pyproject.toml). Changes limited to tests, CI, `.agents` or this project’s own documentation pages are maintainer-only and need no version.

Version a consumer-facing change in the same pull request, before asking for review:

1. **Find the published version.** Run `git tag --sort=-v:refname | head -1` and compare it with `[project].version` in `pyproject.toml`.
2. **Set the version.** If the two are equal, raise the version. If `main` already carries a higher, unpublished version, keep it. Raise it again only when the change is breaking and the pending version is a patch increase.
3. **Choose the increase.** Before 1.0.0, a breaking change or a new catalog version raises the minor number, and every other change raises the patch number. A breaking change is one marked with `!` or a `BREAKING CHANGE:` footer. From 1.0.0, follow [Semantic Versioning](https://semver.org/).
4. **Version the catalog.** When the change renames or removes a catalog path, a section heading or a managed file that a published release contains, raise `version` in [catalog.json](../../src/docs4context/catalog.json) by one and add an `upgrades` step with that number, so `docs4context upgrade` can carry existing documentation across. A step can add managed files (`add`), move pages (`move`), rename section headings (`rename_sections`) and name the page that receives a removed section (`remove_sections`). Extend the step of a catalog version that is still unpublished. Leave a published step as it is.
5. **Label the release notes.** Start each new entry in the [release notes](<../../docs4context/engineering/Release Notes.md>) with the version, as in `- 0.2.0: …`, and state under Releases that the version is awaiting release.

### Publish a release

Publish only when the user asks. Merging a versioned change does not publish it.

1. Verify the exact `main` commit using [Release and Rollback](<../../docs4context/platform/Release and Rollback.md#release-and-verification>). The release workflow creates `v<version>` from that commit’s `pyproject.toml`. Keep published tags fixed.
2. Dispatch the release workflow on merged `main`. It builds and tests the distributions, stages a draft, publishes the files to PyPI, verifies their hashes and a clean installation, then publishes the immutable GitHub release.
3. Record the release date and a link to the release record under Releases in the release notes, in a maintainer-only pull request.
