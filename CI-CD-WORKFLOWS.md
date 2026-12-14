<!--
CI-CD-WORKFLOWS.md
demo-dagster-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Workflow roles, triggers, validation layers, and publication boundaries.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# CI/CD Workflow Map

The workflow YAML and Make recipes are authoritative for automation.  This map explains their roles;
it does not establish hosted branch protections or authorize publication.

- [Workflow Overview](#workflow-overview)
- [CI](#ci)
- [Security Checks](#security-checks)
- [Disposable Installation Test](#disposable-installation-test)
- [How the Workflows Interact](#how-the-workflows-interact)
- [Required Checks and Local Validation](#required-checks-and-local-validation)
- [Release Boundary](#release-boundary)

## Workflow Overview

| Workflow | Trigger | Responsibility |
| --- | --- | --- |
| [CI] | Push and pull request | Locked setup, policy/quality checks, real fixture pipeline and fresh-clone hook bootstrap |
| [Dependency Audit] | Dependency-related PRs, integration pushes, weekly schedule and manual dispatch | Audit locked registry versions in an isolated tool environment and retain reports |

## CI

The `local-pipeline` job runs on Ubuntu with Python 3.13.  It validates dependency origins and JSON
backend metadata before locked installation, verifies the installed backend and explicitly installs
the pinned dbt package.  Repository guardrails run before the remaining quality, contract and test
checks, followed by the real Dagster fixture smoke pipeline.

Both CI jobs use a checkout with persisted credentials disabled.  Remote actions are pinned to full
commit SHAs, and the workflow grants read access to repository contents.  Setup downloads
dependencies; the fixture tests and smoke require no live travel/weather API.

## Security Checks

[Dependency Audit] exports locked registry requirements after source validation, installs its
auditor in an isolated locked environment and queries public advisories without automatic fixes.
Advisory queries require network access and disclose package names and versions to the advisory
service.  The workflow attempts to retain its JSON report even after failure, with a 14-day
retention period.  An audit that fails before producing a report may have no artifact.

See [dependency policy] for exclusions and failure behavior.  Inspect workflow YAML for exact path
filters and permissions; this audit is not triggered for every documentation-only pull request.

## Disposable Installation Test

The `bootstrap` job invokes `scripts/check_bootstrap.py` independently of `local-pipeline`.  It
exercises fresh-clone setup with default and alternate environments, all-file hooks and ordinary Git
commits, and checks that metadata and lockfiles remain unchanged.  It validates source-checkout
installation and hook behavior; it does not establish a wheel or published-package contract.

## How the Workflows Interact

The two CI jobs report independently; one passing job does not replace the other.  Dependency Audit
has its own path filters, integration-branch triggers, weekly schedule and manual dispatch, so its
absence from a particular PR does not establish an advisory pass.  Offline fixture validation and
network-dependent advisory checks provide different evidence for the selected revision.

Consult the [workflow YAML][CI] for job ordering and the [branch-protection guide] for hosted
requirements.  Workflow definitions alone do not establish that GitHub enforces their results.

## Required Checks and Local Validation

Dagster CI verifies backend metadata before installation and checks the installed replacement
identity/environment afterward.  The [JSON backend security] guide explains this exact exception;
other dependency failures still fail validation.

The [contributing guide] provides the common entry points.  `make check-pre-push` orders the
complete offline gate before the fixture materialization, including with parallel Make.  CI
separates policy from the remaining checks to avoid repeating the full profile.  Consult the
[testing guide] when selecting a focused local check or recording evidence.  A successful workflow
is evidence for its revision; review the candidate's current results.  The
[branch-protection guide] describes routing and the need to inspect actual hosted rules before
integration.

## Release Boundary

These workflows validate source checkouts.  They do not publish distributions, deploy services,
create tags or change repository visibility.  The [release policy] owns GitFlow routing and the
maintainer checklist.  Hosted required checks and security-reporting settings must be verified
separately before each release.

[CI]: .github/workflows/ci.yml
[Dependency Audit]: .github/workflows/dependencies.yml
[contributing guide]: CONTRIBUTING.md
[branch-protection guide]: CONTRIBUTING.md#protected-branches-and-pr-routing
[release policy]: CONTRIBUTING.md#release-policy
[dependency policy]: docs/DEPENDENCIES.md
[JSON backend security]: docs/JSON_BACKEND.md
[testing guide]: docs/TESTING.md
