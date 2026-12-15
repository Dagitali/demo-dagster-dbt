<!--
VERIFICATION.md
demo-dagster-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Verification History.

Maintainer Notes
- Verify behavior against executable sources; preserve project-specific contracts and evidence.
- Keep reference definitions at the bottom, sorted by destination and then label.
-->

# Verification History

These dated documentation and execution snapshots do not establish the current checkout's test
counts, dependency baseline or hosted settings.  Use [testing guide] for maintained validation
procedures.

- [Release 0.2.2 Validation — 2026-12-15](#release-022-validation--2026-12-15)
- [Release 0.2.1 Validation — 2026-12-15](#release-021-validation--2026-12-15)
- [Release 0.2.0 Validation — 2026-12-14](#release-020-validation--2026-12-14)
- [Dependency Policy Snapshot — 2026-12-14](#dependency-policy-snapshot--2026-12-14)
- [Shared dbt Git Package Verification](#shared-dbt-git-package-verification)
- [Hosted Dependency Audit History](#hosted-dependency-audit-history)
- [Historical Execution Snapshots](#historical-execution-snapshots)
- [Resolved Versions](#resolved-versions)
- [Limits of This Verification](#limits-of-this-verification)
- [Subsequent Hosted Verification](#subsequent-hosted-verification)
- [Public-Readiness PR Validation — 2026-12-02](#public-readiness-pr-validation--2026-12-02)
- [Popo Make Architecture Validation — 2026-12-02](#popo-make-architecture-validation--2026-12-02)
- [Validation Consistency Pass — 2026-12-03](#validation-consistency-pass--2026-12-03)
- [CI and Dependency Repair — 2026-12-09](#ci-and-dependency-repair--2026-12-09)
- [Shared dbt, Locking and Replay — 2026-12-09](#shared-dbt-locking-and-replay--2026-12-09)

## Release 0.2.2 Validation — 2026-12-15

This patch starts from the merged PR #21 dependency update in develop.  Python metadata, the local
project lock entry and the dbt consumer wrapper report 0.2.2.  Shared SQL remains independently
pinned at 0.1.5; release preparation preserves the integrated third-party graph.

Local validation on December 15, 2026 used project metadata 0.2.2 with Dagster 1.13.33 and
dagster-dbt 0.29.33.  The shared SQL pin and temporary meteorjson compatibility bridge retained
their reviewed versions.

- `make install` installed the locked environment and verified the shared SQL package and JSON
  backend.  The version-only release lock change preserved all third-party versions, dependency
  edges, sources and artifact hashes from the merged PR #21 baseline.
- `make check-pre-push` passed offline lock, supply-chain/package, style, strict typing, repository
  policy, Markdown, parity and all 124 Python tests.  The native Dagster fixture run succeeded,
  building three dbt models and passing all 13 SQL tests.
- The dated v0.2.2 changelog check and all pre-commit-stage hooks passed.  The documentation audit
  covered all 39 Markdown files, including the new release record, with Title Case, sorted bottom
  references, preserved anchors and unchanged older release records.
- Fresh-clone setup passed in default and alternate environments, including full quality gates,
  all-file hooks, ordinary Git commits with a minimal native PATH and metadata/lock immutability.  A
  disposable Git snapshot carried the uncommitted candidate's metadata, lock and documentation;
  temporary commits remained outside the project repository.  Final evidence prose was checked
  separately after these executions.
- The isolated locked pip-audit query covered 149 registry entries and reported no known
  vulnerabilities.  Git-sourced Popo and the editable local project remain outside registry advisory
  lookup under the documented policy; no advisory was ignored.

These observations describe the tested local 0.2.2 snapshot.  They do not verify hosted CI, live
weather access, reporting or repository protections.  Advisory results are time-bound, and the
existing JSON bridge retains its May 2027 migration review and exit requirements.

## Release 0.2.1 Validation — 2026-12-15

This patch starts from the merged Dagster dependency update in develop.  Release preparation aligns
Python metadata, the local project lock entry and the dbt wrapper at 0.2.1 without changing the
resolved third-party versions further.  Shared SQL remains independently pinned at 0.1.5.

Local validation on December 15, 2026 used the installed 0.2.1 project with Dagster 1.13.32 and
dagster-dbt 0.29.32.  The selected JSON replacement remained meteorjson 3.13.0 with
meteorjson-orjson 0.1.0.

- `make install` synchronized the reviewed graph and installed/verified the immutable shared SQL.
  The release version update preserved every integrated third-party version, source, hash and
  dependency edge from develop.
- `make check-pre-push` passed offline lock, source/package, lint, strict typing, policy,
  documentation and parity checks, all 124 Python tests and the native Dagster fixture pipeline.
  The pipeline built three dbt models and passed all 13 SQL tests; Dagster reported run success.
- The dated 0.2.1 release-changelog check and all pre-commit-stage hooks passed.  A separate audit
  checked Title Case, sorted bottom reference definitions and preserved anchors in all 38 Markdown
  files, including the new untracked release record.
- Fresh-clone setup passed in default and alternate environments, including complete gates, all-file
  hooks, ordinary Git commits with a minimal native PATH and metadata/lock immutability.  A
  disposable Git snapshot included the uncommitted candidate's metadata, dependency graph and
  documents; temporary commits stayed outside the project repository.  Final evidence prose was
  added afterward and checked separately.
- The isolated locked pip-audit query covered all 149 registry entries and reported no known
  vulnerabilities.  The local editable project and Git-sourced Popo remain outside registry lookup
  under the documented policy; no advisory was ignored.

These results apply to the tested 0.2.1 source-checkout snapshot.  Earlier release results remain
historical observations.  Hosted CI, live weather access, reporting and protection settings were not
verified by these local checks.  Advisory results are time-bound, and the temporary JSON bridge
retains its May 2027 exit requirements.

## Release 0.2.0 Validation — 2026-12-14

The December 14 preparation starts from the reviewed develop baseline.  Python metadata, its local
lock entry and the dbt wrapper already report 0.2.0; the SQL dependency remains independently
versioned at 0.1.5.  Candidate finalization changes release documentation, not dependencies or
runtime behavior.  The prior December 9 changelog date recorded preparation, not a published 0.2.0
tag.

- The baseline `make check-pre-push` passed lock/source/package checks, lint, strict typing,
  repository policy, Markdown, parity, all 124 unit/integration tests and the native Dagster smoke.
  The smoke built three dbt models and passed all 13 SQL tests with explicit synthetic input.
- The isolated locked pip-audit query passed for all 153 registry entries with zero known
  vulnerabilities reported.  No advisory was ignored; Git Popo and the local editable project remain
  outside registry lookup under the documented policy.
- Fresh-clone setup passed in both default and alternate environments, including full gates,
  all-file hooks, real native-PATH Git commits and metadata/lock immutability checks.  The temporary
  clones validate the committed develop baseline, not uncommitted candidate documents.

After applying the final-form candidate documents, `make check-pre-push` passed again with all 124
Python tests, three dbt models, 13 SQL tests and a successful Dagster run.  The v0.2.0
release-changelog check and every pre-commit-stage hook passed.  A separate audit verified all 37
tracked Markdown files, sorted bottom references, preserved anchors and unchanged older release
records.  These results cover the local uncommitted candidate documents on `release/0.2.0`.

Final candidate documentation checks and hosted release checks remain distinct.  This preparation
creates no tag or publication and changes no hosted settings.  The JSON bridge still requires its
May 2027 migration review and exit plan.  Local evidence does not verify live APIs or hosted CI.

## Dependency Policy Snapshot — 2026-12-14

Documentation snapshot from baseline `d35988fc899a2871c19acf6b86010964721e1cf0`, recorded on
December 14, 2026.  The prior maintained guide contained the selection below.  This preserves
historical policy text, not a new test run, advisory result or upstream release-status lookup.  Use
[dependency policy] and committed metadata for current procedures and selected versions.

Popo uses the verified v0.24.6 commit `969c013ec74effc3313a8e5bb08cb29e24bfc653`, rather than an
unreleased review revision. markdown-it-py requires >=4.3.0,<5.  Runtime and development packages,
including the isolated pip-audit 2.10.1 tool group, resolve through uv.lock.  Registry artifacts
carry SHA-256 hashes.  The pre-commit-hooks v6.0.0 revision is pinned to its full commit; CI pins
remote actions and uv 0.13.13 explicitly.

## Shared dbt Git Package Verification

On 2026-12-11, all three consumers passed their offline quality gates and actual
fixture smoke pipelines against public demo-dbt-travel v0.1.5 at commit
`e8aaaa1b13e1b6f54c65e890a96c2577401cd3a2`.

| Feature Stage | Airflow Tests | Dagster Tests | ETLPlus Tests |
| --- | --- | --- | --- |
| Shared Package Integration | 84 | 84 | 90 |
| Writer Locking | 88 | 88 | 94 |
| Archive Replay | 106 | 106 | 112 |

Anonymous Git installation succeeded with credentials disabled.  The extraction stage also passed
default and alternate clean-clone environments, full gates, all-file hooks, ordinary commits and
metadata/lock immutability checks.  All consumers use identical package declarations, locks and
reviewed source hashes.  Regressions cover pin/lock drift, altered source, symlinks, unexpected
macros, ignore files, incremental corrections/deletions, writer locking and replay.

These are local execution results.  Hosted CI and dependency audit results belong to each feature PR
and must be reviewed separately before integration or release.  Earlier snapshots below describe
their execution date, including the old bundle transport; current setup and ownership are in
[shared dbt setup].

## Hosted Dependency Audit History

On 2026-12-11, hosted audit run [48913613123] reported four advisories against transitive
`orjson==3.13.0`, required by `dagster-dbt==0.29.31`: PYSEC-2026-4403, PYSEC-2026-4404,
PYSEC-2026-4405 and PYSEC-2026-4406.  The retained JSON report lists no fixed versions.
[The public disclosure] also reports no patched upstream release.  This historical failure is
addressed by [security remediation PR #23] and the same fix on this feature branch: the original
distribution is replaced with pinned meteorjson and its compatibility shim.  No advisory is ignored.
See [JSON backend security] for the exact metadata compatibility exception, validation and the May
2027 exit plan.  Review current hosted checks before merging; this historical audit failure does not
describe the updated lock.

## Historical Execution Snapshots

This file contains dated execution snapshots.  Earlier test counts and branch references are
historical; use [publication policy][release policy] for current commands and review routing.

Executed on macOS Apple Silicon with Python 3.13.15.  Each project has its own virtual environment
and `uv.lock`; `uv sync --frozen` passed.

| Check | Result |
| --- | --- |
| Ruff | All checks passed |
| pytest | 5 passed, including real dbt builds |
| dbt live build | 3 models + 13 data tests passed (16 total nodes) |
| Real orchestrator fixture smoke | Passed |
| Documented `make backfill` | Both 2026-11-28 and 2026-11-29 passed, 16 nodes each |
| Popo Python policy | PASS using sibling Popo in Python 3.13 |
| Common source and dbt parity | Identical ingestion, tests and SQL in both repos |
| Live and fixture output parity | Both warehouse results match across projects |

Live NWS partition 2026-11-30: **268 observations**, three airport-day mart rows.  Two-day synthetic
weather fixture: **24 observations**, six airport-day rows.  Fixtures include null measurements,
high wind and low visibility.  No employee or expense data is fabricated.  `source_mode`
distinguishes synthetic from live data.  Integration tests prove repeated processing, preservation
of another date, late corrections and deleted-observation reconciliation.  Failed station data
preserves the previous raw partition and does not append a successful audit.

Raw JSON snapshots and audit hashes are in `data/raw/` and `raw.ingestion_runs`.
Live warehouse: `data/live.duckdb`. Fixture warehouse: `data/travel.duckdb`.
Ignored local logs: `data-test.log`, `lint-check.log`, `popo-check.log`,
`orchestrator-smoke.log`, `live-smoke.log`, `backfill-smoke.log`.

## Resolved Versions

- dbt-core: 1.12.7
- dbt-duckdb: 1.11.1
- duckdb: 1.5.6
- dagster: 1.13.31
- dagster-dbt: 0.29.31

Native dagster-dbt materializations and asset check events streamed successfully.
QueuedRunCoordinator config was loaded with max_concurrent_runs=1.  Schedule evaluation at
2026-12-01 06:00 UTC selected partition 2026-11-30.  A Dagster asset selection BetaWarning was
emitted; the actual run completed successfully.

## Limits of This Verification

The original verification preceded hosted CI; subsequent results are below.  Interactive web servers
and persistent scheduler daemons were not exercised.  Live HTTP access can change; NWS retention
limits historical replay and missing values remain explicit.  No BTS actual-delay ingestion or
FAA/OpenSky integration is implemented.  The model is a weather exposure screening proxy, not a
measured flight delay, prediction, or corporate cost metric.  Single-machine, serialized writers
only.  See SOURCES.md and ARCHITECTURE.md for access probes, source semantics and recovery.

## Subsequent Hosted Verification

The initial GitHub Actions run passed after private repository publication.  Historical local test
evidence above describes the original implementation.  See the repository Actions tab for current
branch results.

## Public-Readiness PR Validation — 2026-12-02

The three stacked review passes add MIT/public docs, local guardrails/contracts, and CI/parity
enforcement.  Final local `uv run make check-pre-push` passed: 8 pytest tests, strict typing of
ingestion and parity modules, Ruff lint and format checks, the configured Popo profile and actual
fixture pipeline smoke.  The smoke passed three dbt models and 13 data tests.  All-file pre-commit
hooks and explicit comparisons against both sibling checkouts passed before push.  These results do
not claim that hosted branch-protection rules were configured.  Review the PR Actions checks for
hosted results; repositories remain private.

## Popo Make Architecture Validation — 2026-12-02

The root now follows Popo's variables/include/project-target layout.  Reusable rules live in
`.make/common.mk`, `.make/python.mk` and `.make/policy.mk`.  Each phony target has its own adjacent
PHONY declaration and help description.  Common/policy files are unchanged copies; Python exposes
three root-configurable commands for frozen uv setup, dependency checking and PATH-safe hook
installation.  Pinned source/adopted hashes and the adaptation are in `.make/upstream.json`.

A fresh clone passed `make install`, the quality gate with 36 tests, and an ordinary commit through
installed hooks.  The actual fixture pipeline passed; Dagster was explicitly checked without uv run
after aligning subprocess PATH with the managed environment.  Focused Make tests cover help
discovery, default read-only checks, date overrides, setup lock usage, rejected unsafe environments,
adjacent PHONY declarations and failure propagation.  Shared Make includes and manifests match
across all three demos.  Local upstream checks also verified the source bytes against Popo's
recorded Git revision.  CI validates local provenance offline.

## Validation Consistency Pass — 2026-12-03

The candidate passed 53 tests and its real fixture/dbt smoke pipeline.  Fresh-clone bootstrap passed
the full gate in both default and alternate virtual environments, all-file hooks and ordinary
hook-protected commits.  It asserted that uv.lock and pyproject.toml remained unchanged.  Anonymous
Git access verified the exact declared Popo commit rather than assuming a release tag.

Regressions prove stale locks fail without rewrites, parallel Make waits for checks and suppresses
smoke after failure, and hook paths follow the installing environment.  CommonMark tests cover
linked/reference/Setext headings, emphasis, fences, metadata and genuinely lowercase text.
Installed Popo checks accept the valid linked-heading anchor and still reject a nonexistent one.

The Title Case defect was in the demos.  A separate linked-heading anchor defect was also reproduced
and fixed in Popo PR #16.  This candidate pins its exact unreleased commit; approve that upstream
fix before integrating the dependent consumer PRs.  Popo source quality (3,386 tests), distribution
checks (2 tests), focused wheel/sdist console/module checks (20 tests) and lowest-dependency
Markdown checks (126 tests) passed locally.  The unrelated full platform E2E suite was not
completed; no such result is claimed.  See current PR checks for hosted evidence.

Shared SQL/fixtures/Make includes and the corrected validation tooling match across all three
candidates.  No application data source, visibility, repository rules, package publication or PR
integration was changed by this pass.

## CI and Dependency Repair — 2026-12-09

The develop CI failure was reproduced with DuckDB 2.0.1: relation fetchone raises AttributeError,
while connection execute/fetch returns the expected row.  Updated all affected replay/recovery
assertions and the ETLPlus smoke queries to use the connection API, preserving the same assertions
and the current DuckDB lock.

`make check-pre-push` passed 65 tests, lint/format, strict core typing, Popo v0.24.6 policy,
Markdown checks, parity and the actual fixture pipeline smoke.  The source/hash policy rejects
unapproved registries, unexpected local/Git sources, mutable Popo revisions and missing artifact
hashes.  Its regression suite includes legitimate hashed artifacts and alternate tampering cases.
Two additional setup cases prove preflight permits legitimate installation and rejects an unapproved
source before invoking the installer.

pip-audit 2.10.1 found no known vulnerabilities in the before or after registry inventories.  The
final inventory contains 152 unique locked registry versions, including tools and platform variants.
This is an advisory-service snapshot, not proof of absence of vulnerabilities.  Git Popo is checked
as an immutable source separately; no registry advisory clearance is claimed for it.

Fresh-clone/bootstrap and hosted results belong to the associated feature PR; this local record
alone does not establish those results.  The dedicated audit workflow fails on advisory findings or
lookup errors and retains JSON evidence.  No visibility, rule, tag, deployment or release
publication was changed.

## Shared dbt, Locking and Replay — 2026-12-09

The feature sequence follows the pending 0.1.6 documentation PR.  Local `make check-pre-push` passed
95 tests, strict core types, NumPy source policy, lint/format, headings, package integrity, parity
and the actual fixture pipeline.  The fact relation is explicitly verified to remain an incremental
table after package extraction.  Synthetic outputs retain 24 facts and six airport-day rows across
two dates; correction/deletion tests retain their existing assertions.

New regressions cover package commit/digest/path/link tampering, process/thread/ fork exclusion,
timeout and crash release, complete CLI operation ordering, portable replay, missing/corrupt
archives, legacy audits and raw-only recovery.  Real dbt replay preserves another date and completes
the same 13 SQL tests.  No source HTTP client is used during replay.  Locking supports cooperating
local Linux/macOS processes, not distributed or non-cooperating writers.  Checksums verify bytes,
not external authorship of a supplied manifest.

Fresh-clone and hosted results are recorded in the feature PRs.  All changes remain candidates for
review into develop; no merge, tag or publication follows from these local results.  The shared
bundle pins its exact review commit; review the upstream shared-package PR before its consumers.

[release policy]: ../CONTRIBUTING.md#release-policy
[dependency policy]: DEPENDENCIES.md
[JSON backend security]: JSON_BACKEND.md
[shared dbt setup]: SHARED_DBT.md
[testing guide]: TESTING.md
[48913613123]: https://github.com/Dagitali/demo-dagster-dbt/actions/runs/48913613123
[security remediation PR #23]: https://github.com/Dagitali/demo-dagster-dbt/pull/23
[The public disclosure]: https://www.openwall.com/lists/oss-security/2026/12/11/1
