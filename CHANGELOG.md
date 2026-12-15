<!--
CHANGELOG.md
demo-dagster-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Changelog.

Maintainer Notes
- Verify behavior against executable sources; preserve project-specific contracts and evidence.
- Keep reference definitions at the bottom, sorted by destination and then label.
-->

# Changelog

Use the [reading guide] to interpret reconstructed history, tag dates and preparation narratives.

- [Unreleased](#unreleased)
- [\[0.2.2\] - 2026-12-15](#022---2026-12-15)
- [\[0.2.1\] - 2026-12-15](#021---2026-12-15)
- [\[0.2.0\] - 2026-12-14](#020---2026-12-14)
- [\[0.1.6\] - 2026-12-09](#016---2026-12-09)
- [\[0.1.5\] - 2026-12-09](#015---2026-12-09)
  - [Fixed](#fixed)
  - [Dependency and CI Hardening](#dependency-and-ci-hardening)
  - [Release Preparation](#release-preparation)
- [0.1.4 and Earlier](#014-and-earlier)

## Unreleased

No additional changes recorded.

## [0.2.2] - 2026-12-15

- Update locked Dagster core, webserver, GraphQL, pipes and shared packages from 1.13.32 to 1.13.33,
  and dagster-dbt from 0.29.32 to 0.29.33, following the dependency update in PR #21.
- Align Python metadata, the local lock entry and the dbt consumer wrapper at 0.2.2 without further
  third-party resolution changes; retain the independent shared SQL pin and JSON compatibility
  bridge.
- Add release-specific upgrade, rollback and validation records for the updated dependency graph.

## [0.2.1] - 2026-12-15

- Update locked Dagster core, webserver, GraphQL, pipes and shared packages from 1.13.31 to 1.13.32,
  and dagster-dbt from 0.29.31 to 0.29.32.
- Remove GitPython, gitdb, smmap and sqlglotrs from the resolved dependency graph.
- Align Python metadata, the local lock entry and the dbt consumer wrapper at 0.2.1; retain the
  independently pinned demo-dbt-travel 0.1.5 SQL project and JSON compatibility bridge.
- Add release-specific upgrade, recovery and validation documentation.

## [0.2.0] - 2026-12-14

- Adopt the immutable Popo v0.24.8 release commit for GitHub-compatible heading separators; correct
  Quickstart navigation and verify valid/invalid anchors through the installed checker.
- Generalize Markdown structure, canonical contributor/release procedures and configuration/design
  guidance using Popo's reference names, bottom placement and exact destination ordering.
- Preserve Dagster asset/partition setup, JSON bridge safeguards and historical release evidence;
  add shared Engineering navigation and project-specific workflow/support/test guides.
- Capture the installed uv executable directory in generated Git hooks so GUI commits do not depend
  on shell activation or the caller's uv search path.
- Verify native-PATH Git commits in fresh default/alternate environments and
  cover quoted uv paths and missing-tool setup errors.
- Restore missing historical release records and verified tag provenance; index all version records.
- Replace vulnerable transitive orjson with pinned meteorjson and its startup compatibility extra;
  remove the original distribution from the locked graph.
- Verify backend identity, the exact reviewed metadata substitution and all other installed
  dependency compatibility in setup, hooks and CI.
- Keep the full advisory audit enabled; document the May 2027 bridge exit date.
- Add checksum-verified, source-preserving offline replay and legacy audit export.
- Expose stage/replay CLI commands, raw-only recovery and portable manifests.
- Serialize warehouse operations across CLI and schedulers with bounded waits.
- Stage immutable snapshots and publish raw/dbt under one reentrant writer lock.
- Consume the shared dbt package at a reviewed commit with verified source bytes.
- Source public demo-dbt-travel v0.1.5 through a commit-pinned Git dependency.
- Verify dependency locks and installed SQL hashes offline without mutation.
- Keep setup explicit and CI independent of sibling credentials/clones.
- Move Dagster-specific source mappings into its own integration layer.

## [0.1.6] - 2026-12-09

- Correct stale Make adoption and Popo invocation guidance.
- Distinguish historical integration inspections from current dependency pins.
- Keep all data models, CLI behavior and source semantics unchanged.

## [0.1.5] - 2026-12-09

### Fixed

- Restore DuckDB 2.0.1 compatibility in replay, correction and recovery tests using connection
  execute/fetch instead of the removed relation fetchone API.

### Dependency and CI Hardening

- Adopt the verified Popo v0.24.6 commit and require markdown-it-py >=4.3.0,<5.
- Pin the pre-commit hook revision and CI uv version explicitly.
- Validate dependency origins and artifact hashes before installation and in ordinary quality gates,
  with negative and legitimate-control regressions.
- Audit every locked registry version in an isolated, locked tool environment; retain advisory
  reports and fail on findings or lookup errors.
- Keep shared policy, tests and dependency documentation aligned across demos.

### Release Preparation

- Align Python distribution metadata, the local project lock entry and dbt project metadata at
  0.1.5; previous tagged metadata still reported 0.1.0/1.0.0.
- Add a review-only release record and the GitFlow release integration procedure.
- Preserve CLI commands, warehouse/data contracts, models and risk interpretation.

This entry describes a prepared candidate, not an existing tag or publication.  See
[release preparation].

## 0.1.4 and Earlier

These notes were already present in the v0.1.4 tag.  They are retained as the historical baseline
and are not newly introduced by 0.1.5.

- Reject stale locks and keep validation commands free of environment syncing.
- Serialize checks before smoke, honor alternate hook environments, and parse Markdown headings
  without interpreting link destinations as title text.

- Align Make architecture, target help and per-target PHONY declarations with Popo.

- Validate source shapes, CLI failures, ordinary Git hooks and heading case.
- Separate unit/integration tests and record public-release blockers.

- Standardize Markdown headings on Title Case across repository documentation.

- Add an MIT license and public contributor/security documentation.
- Document GitFlow review routing and source-checkout support boundaries.
- Refresh hosted CI evidence without changing historical local test records.
- Add pinned local guardrails and typed NumPy ingestion contracts.
- Enforce offline CI, dependency updates and shared contract drift checks.

[release notes archive]: docs/releases/README.md
[reading guide]: docs/releases/README.md#reading-the-records
[release preparation]: docs/releases/v0.1.5.md
