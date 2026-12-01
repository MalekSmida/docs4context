---
definition: Documents credential handling and audit records for sensitive operations.
created: 2026-12-01
updated: 2026-12-01
---

# Secrets and Audit

## Credential classes

### Definition

Who owns each credential, and where is its storage location documented?

### Content

| Class | Owner | Storage reference |
| --- | --- | --- |
| GitHub account and PyPI owner account | Project maintainer | Protect both accounts with two-factor authentication and store recovery codes privately. |
| GitHub Actions OIDC identity | Release maintainer | The PyPI trusted publisher matches the repository, `release.yml` and `pypi` environment. Only the publishing job requests an identity token. |
| GitHub workflow token | GitHub Actions | Release preparation and finalization receive repository contents write access for the draft, assets and tag. |

## Rotation and revocation

### Definition

How are credentials replaced or invalidated?

### Content

1. To suspend uploads, disable the release workflow and remove its trusted publisher on PyPI.
2. Review the affected run, PyPI file digests and release assets. Use the [incident response plan](<Incident Response Plan (IRP).md>) for suspected compromise.
3. Restore the binding to the reviewed workflow and main-only environment after securing the maintainer accounts. Each publish job requests a fresh short-lived identity.

## Audited actions

### Definition

Which event records each audited action, and where is the event sent?

### Content

| Action | Event | Destination |
| --- | --- | --- |
| Start a release | Actor, run ID and source SHA | GitHub Actions release run |
| Upload a distribution | Version, files, hashes and publishing provenance | PyPI release files |
| Publish the verified draft | Tag, target commit and asset digests | Immutable GitHub release |

## Audit access and retention

### Definition

Who can read audit data, and how long is it retained?

### Content

| Control | Policy |
| --- | --- |
| Workflow logs | Repository readers can inspect retained runs. GitHub expires logs according to the repository retention settings. |
| Distribution records | Public PyPI files and GitHub releases identify the published version and artifacts after workflow logs expire. Keep credentials and account recovery details out of all release records. |
