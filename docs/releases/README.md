<!--
README.md
demo-dagster-dbt/docs/releases

Copyright © 2026 Dagitali LLC. All rights reserved.

Release-aligned scope, provenance and review guidance.

Maintainer Notes
- Preserve tag provenance and revision-specific evidence limits.
- Keep references at the bottom, sorted by destination and then label.
-->

# Release Notes Archive

Use the [changelog] for concise history, the [release policy] for review/delivery routing, and the
[release notes template] and local [release record requirements] for new version records.  A
versioned document alone does not establish publication or deployment.

- [0.2 Series](#02-series)
- [0.1 Series](#01-series)
- [Initial Scaffold](#initial-scaffold)
- [Reading the Records](#reading-the-records)
  - [Evidence Boundaries](#evidence-boundaries)
  - [Release Operations](#release-operations)
- [Maintaining the Archive](#maintaining-the-archive)

## 0.2 Series

- [v0.2.0] — prepared candidate: shared dbt ownership, serialized writers and archive replay.  This
  record does not establish an existing tag or publication.

## 0.1 Series

- [v0.1.6] — 2026-12-09: Tooling documentation corrections and aligned version metadata.
- [v0.1.5] — 2026-12-09: DuckDB compatibility, dependency provenance and advisory checks.
- [v0.1.4] — 2026-12-09: Immutable validation, hook environments and CommonMark headings.
- [v0.1.3] — 2026-12-09: Pinned checkout action update.
- [v0.1.2] — 2026-12-09: Pinned setup-uv action update.
- [v0.1.1] — 2026-12-09: Make architecture, public readiness and DuckDB 2 adoption.
- [v0.1.0] — 2026-12-02: License, contributor guidance and shared guardrails.

## Initial Scaffold

- [v0.0.0] — 2026-12-02: Initial tagged Dagster travel-weather analytics baseline.

## Reading the Records

### Evidence Boundaries

The missing v0.0.0 through v0.1.4 records were reconstructed from existing annotated tags and scoped
commit diffs.  The v0.1.5/v0.1.6 preparation narratives remain intact, with explicit verified-tag
provenance appended.  Index dates use the America/New_York tag dates recorded in each document.
These dates are not inferred publication dates.  Original metadata mismatches and evidence limits
are retained; current-checkout checks are never assigned to an old tag.

### Release Operations

Use the [release policy] for this project's authorization and routing, and the shared
[release playbook] for general preparation and closeout.  A record does not authorize a release
branch, PR, merge, tag or publication.  Preserve historical tags and record outcomes separately.

## Maintaining the Archive

1. Draft an agreed candidate using the shared [release notes template] and local
   [release record requirements], keeping version/date/status explicit.
2. Reconcile scope, compatibility, upgrades, recovery and actual validation with reviewed changes.
3. Index records newest first; verify tag provenance before describing a tag as existing.
4. Preserve dated historical evidence.  Correct factual mistakes with provenance rather than
   importing later behavior or test results into old records.
5. Run `make docs-check parity` and complete the separate release gates before integration.

Record preparation, integration, annotated tagging and publication as separate operations.

[changelog]: ../../CHANGELOG.md
[release policy]: ../../CONTRIBUTING.md#release-policy
[release record requirements]: TEMPLATE.md
[release playbook]: https://github.com/Dagitali/engineering/blob/main/playbooks/release.md
[release notes template]: https://github.com/Dagitali/engineering/blob/main/templates/releases/python-package.md
[v0.0.0]: v0.0.0.md
[v0.1.0]: v0.1.0.md
[v0.1.1]: v0.1.1.md
[v0.1.2]: v0.1.2.md
[v0.1.3]: v0.1.3.md
[v0.1.4]: v0.1.4.md
[v0.1.5]: v0.1.5.md
[v0.1.6]: v0.1.6.md
[v0.2.0]: v0.2.0.md
