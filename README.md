<!--
README.md
demo-dagster-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Project overview, local execution, and documentation entry points.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Demo Dagster dbt

Models and SQL tests come from public `demo-dbt-travel` through a commit-pinned Git package.
`make install` downloads it explicitly; no sibling clone or GitHub token is required.  See
[shared dbt setup].

Interview-ready local Northeast airport weather exposure analytics: Boston (KBOS), JFK (KJFK),
Newark (KEWR).  Python ingestion, DuckDB, dbt and Dagster.  Shared SQL and comparable data
contracts, fixtures and common tests across the orchestration demos.  No corporate travel records or
actual delay claims.  No cloud account or API key required.

- [Requirements](#requirements)
- [Installation](#installation)
- [Quickstart](#quickstart)
- [Configuration](#configuration)
- [Orchestrator](#orchestrator)
- [Incremental Processing and Recovery](#incremental-processing-and-recovery)
- [Architecture](#architecture)
- [Development](#development)
- [License](#license)
- [Contributing](#contributing)
- [Documentation](#documentation)
  - [User Documentation](#user-documentation)
  - [Community Health](#community-health)
  - [Maintainer Docs](#maintainer-docs)

## Requirements

See [JSON backend security] for the temporary native JSON compatibility bridge, its maintenance
deadlines and the verified setup/check contract.

Prerequisite: [uv] and Python 3.13 (uv can provision it).  Run commands from this repository root.
Source checkout is the supported execution layout: dbt models and fixtures are repository assets,
not wheel package resources.

## Installation

```sh
make install
make hooks
```

Hook installation is optional.  Run it from a shell with `uv` on PATH to capture the selected Python
environment and `uv` directory for GUI Git commands.  After pulling dependency changes, rerun
`make install` before validation; Git does not install ignored generated dependencies.

## Quickstart

```sh
make demo
make test
make lint
make backfill
# Live previous complete UTC day; requires internet:
make live
```

`make demo` uses clearly labeled synthetic weather dated 2026-11-29, including normal, elevated and
unknown observations.  `make live` always calls NWS and fails on an unavailable API; it never
silently substitutes fixtures.  `TRAVEL_WAREHOUSE` can set an absolute alternative DuckDB path.
Default: `data/travel.duckdb`.

Query results with Python:

```sh
uv run --no-sync python -c "import duckdb; print(duckdb.connect('data/travel.duckdb').sql('select * from analytics.mart_airport_day order by observation_date, station'))"
```

## Configuration

Use the [Configuration reference] for environment settings, command-specific flags and path rules.
Select a warehouse explicitly when comparing fixture and live data, and use the same path for
queries and scheduler operations.  Source-specific units remain in the [source evaluation].

## Orchestrator

```sh
uv run --no-sync travel-demo parse
uv run --no-sync python scripts/smoke_orchestrator.py
# Interactive asset lineage and partition/backfill UI (Ctrl-C to stop):
mkdir -p .dagster
cp config/dagster.yaml .dagster/dagster.yaml
export DAGSTER_HOME="$PWD/.dagster"
uv run --no-sync dagster dev -m travel_demo.definitions
```

Native `dagster-dbt` assets stream dbt model materializations and test results.  The consumer
translator maps `raw.weather` to `weather_snapshot`.  That asset stages immutable input; the dbt
asset restores it and builds under one lock.  Daily UTC partitions begin 2026-11-28.  Materialize a
selected day or request a partition range in the UI; only dates in provider retention are
live-backfillable.  Use the common sequential CLI for the simplest safe backfill.  The 06:00 UTC
schedule should target the previous complete day; launch daemon only after setting Dagster run queue
max_concurrent_runs=1.  Warehouse locking also protects publication against cooperating CLI writers.
`TRAVEL_FIXTURE=1` explicitly opts into synthetic smoke inputs.  Definitions require a parsed
manifest; rerun parse after changing dbt models.

## Incremental Processing and Recovery

```sh
uv run --no-sync travel-demo run --date 2026-11-29 --fixture
uv run --no-sync travel-demo run --date 2026-11-29 --fixture  # idempotent replay
uv run --no-sync travel-demo backfill --date 2026-11-28 --end 2026-11-29 --fixture
uv run --no-sync travel-demo build --date 2026-11-29         # recover failed dbt step
```

Cooperating CLI and scheduler writers use a warehouse-scoped lock.  Fixtures replace live data for
the same date: use separate `TRAVEL_WAREHOUSE` paths when comparing them.  Audits append on
successful replays; fact counts remain stable.  Tests use temporary warehouses and include actual
dbt builds, corrections, deletion reconciliation, failures and multi-day preservation.

## Architecture

```mermaid
flowchart LR
    A[NWS or Synthetic Fixture] --> B[Validated UTC Partition]
    B --> C[DuckDB Raw Weather]
    C --> D[dbt Observation Risk]
    D --> E[Airport-Day Mart]
```

The fixture produces 4 observations per airport/day: 2 elevated, 1 unknown and 1 normal.  The
elevated observation percentage is 50%; it is not a flight-delay rate.  `make demo` demonstrates one
day and `make backfill` demonstrates two.

See [Architecture] for reusable component ownership and the [scenario walkthrough] for data grain,
units and interpretation.  The [shared dbt setup] owns the external SQL integration contract.

## Development

Review [Python support] before selecting a runtime, and use the [automation settings reference] for
environment and tool-selection controls.

Run `make check-pre-push` for the complete offline gate and fixture pipeline.  Use the
[contributing guide] for style and environment selection, the [Workflow map] for automation
ownership and the [release policy] for candidate validation.  The [test layout] describes test
discovery.  Fixture success does not verify live-source access.

## License

This project uses the [MIT License].

## Contributing

Use [Branch protection] for integration routing and the [Release checklist] before preparing a
candidate.  Follow the [contributing guide] for development and review, [support guide] for
reproducible reports and [security policy] for sensitive findings.  Automated contributors follow
the [agent instructions].

## Documentation

### User Documentation

- [Documentation index]: Maintained guides, scope and documentation validation.
- [Configuration reference]: Environment settings, command flags and path rules.
- [Architecture] and [Design]: Component ownership, interfaces and compatibility tradeoffs.
- [scenario walkthrough]: Data grain, units and interpretation.
- [source evaluation]: Provider access, retention and source limitations.
- [shared dbt setup]: External SQL ownership, installation and verification.
- [archive replay]: Recovery from retained inputs.
- [References]: Shared background and canonical tooling sources.

### Community Health

- [Contributing guide]: Development workflow, quality gates and review expectations.
- [Security policy]: Sensitive reporting and validation limits.
- [Support guide]: Supported surfaces, maintenance boundaries and reproducible reports.

Keep credentials, private records and vulnerability details out of public reports.  This project's
support and security policies define the applicable reporting channels.

### Maintainer Docs

Shared engineering procedures and blank templates live in Dagitali Engineering; see the
[engineering guidance] for shared sources and retained local authority.

- [Developer onboarding]: Shared orientation; apply this project's setup in the
  [contributing guide].
- [Test layout]: Test discovery, fixtures and artifact boundaries.
- [Testing guide]: Reusable testing procedures; use the [project testing guide] for local commands.
- [Agent instructions]: Repository rules for automated contributors.
- [Workflow map]: CI responsibilities, triggers and publication boundaries.
- [Learnings]: Shared tooling diagnosis and recovery guidance.
- [Branch protection]: Integration routing and hosted-setting boundaries.
- [Changelog]: Version-specific change history.
- [Release archive]: Scope, upgrades and evidence for each recorded version.
- [Release policy]: Candidate validation and GitFlow routing.
- [Release checklist]: Preparation and separately authorized delivery operations.
- [Release playbook]: Reusable release evidence and closeout guidance.

Current package pins belong in committed metadata rather than copied setup policy.

[Python support]: #requirements
[agent instructions]: AGENTS.md
[Architecture]: ARCHITECTURE.md
[changelog]: CHANGELOG.md
[Workflow map]: CI-CD-WORKFLOWS.md
[contributing guide]: CONTRIBUTING.md
[Branch protection]: CONTRIBUTING.md#protected-branches-and-pr-routing
[release policy]: CONTRIBUTING.md#release-policy
[Release checklist]: CONTRIBUTING.md#release-preparation
[Design]: DESIGN.md
[MIT License]: LICENSE
[security policy]: SECURITY.md
[support guide]: SUPPORT.md
[scenario walkthrough]: docs/ARCHITECTURE.md
[Configuration reference]: docs/CONFIGURATION.md
[automation settings reference]: docs/CONFIGURATION.md#automation-settings
[JSON backend security]: docs/JSON_BACKEND.md
[Documentation index]: docs/README.md
[archive replay]: docs/REPLAY.md
[shared dbt setup]: docs/SHARED_DBT.md
[source evaluation]: docs/SOURCES.md
[project testing guide]: docs/TESTING.md
[engineering guidance]: docs/engineering.md
[release archive]: docs/releases/README.md
[uv]: https://docs.astral.sh/uv/
[References]: https://github.com/Dagitali/engineering/blob/main/REFERENCES.md
[Developer onboarding]: https://github.com/Dagitali/engineering/blob/main/development/onboarding.md
[Learnings]: https://github.com/Dagitali/engineering/blob/main/learnings/python-and-repository-tooling.md
[Release playbook]: https://github.com/Dagitali/engineering/blob/main/playbooks/release.md
[Testing guide]: https://github.com/Dagitali/engineering/blob/main/testing/python.md
[test layout]: tests/README.md
