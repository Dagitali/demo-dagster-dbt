<!--
ARCHITECTURE.md
demo-dagster-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Scenario Architecture and Interview Walkthrough.

Maintainer Notes
- Verify behavior against executable sources; preserve project-specific contracts and evidence.
- Keep reference definitions at the bottom, sorted by destination and then label.
-->

# Scenario Architecture and Interview Walkthrough

See [architecture] for reusable component ownership.

`NWS / synthetic fixture -> immutable content-addressed JSON -> validated raw.weather`
`-> dbt stg_weather -> incremental fct_weather_risk -> mart_airport_day`

Grain: station + UTC observation timestamp; source corrections replace that key.  Each execution
downloads one complete day for all three airports before changing data.  All raw replacements and a
successful-load audit record commit in one DuckDB transaction.  An append-only audit stores row
counts, mode and snapshot SHA256/path.  Failed loads leave the prior partition intact; partial
archives can remain for investigation.  Replays replace a partition, never append duplicate facts.
dbt removes the selected partition before incremental insert so disappeared observations do not
survive.  First dbt build processes all retained raw dates; later builds process the selected day.
The small daily aggregate is a view over all incremental facts. dbt has its own transaction; raw +
dbt are not one atomic publication.  On dbt failure rerun build for the same date.  Pre-hooks
execute in the dbt model transaction; integration tests verify correction/deletion.

Quality: unit/range/station/time contracts before load, PK uniqueness, explicit missing measures,
per-date airport coverage, mart grain and metric bounds, full raw/fact reconciliation.  No minimum
observation cadence is enforced: coverage is a presence check, not proof of 24-hour completeness.
Monitor observation counts and missingness before real decisions.  Use [archive replay] for the
public replay CLI, portable manifests and raw-only recovery.

- [Operational Boundaries](#operational-boundaries)
- [Five-Minute Interview Story](#five-minute-interview-story)
- [Current Dagitali Reuse](#current-dagitali-reuse)
- [Shared Transformations](#shared-transformations)

## Operational Boundaries

POSIX advisory locks serialize complete ingest/build operations across all
cooperating local CLI and orchestrator entry points. The lock is warehouse-scoped,
reentrant in one thread and released by the kernel on process exit. Set
TRAVEL_LOCK_TIMEOUT to a finite nonnegative number of seconds (default 30).
Linux/macOS local filesystems are supported; Windows, distributed workers without
a shared local filesystem, network lock semantics and non-cooperating writers
are outside this demo's contract. Lock files remain in place to preserve inode
identity. Raw and dbt transactions are still separate; dbt failure requires a
retry, not an automatic claim of atomic publication.

Schedulers stage immutable snapshots without opening DuckDB, then hold one lock
across snapshot validation, raw replacement and the complete dbt invocation.
Retries republish the captured input without another network request. Different
warehouses use independent locks; CLI build targets use unique artifact paths.

## Five-Minute Interview Story

1. State the stakeholder question: which Northeast airports had elevated weather exposure?
2. Show `make demo`, the three mart rows and provenance. Explain proxy vs actual delays.
3. Replay the date: stable fact count, additional audit row.
4. Run the two-day fixture backfill and demonstrate late correction tests.
5. Show scheduler dependency graph, retries and partition semantics.
6. Discuss single-writer local tradeoff and moving dbt SQL to an enterprise warehouse.

## Current Dagitali Reuse

Popo is installed from the immutable revision declared in `pyproject.toml`.  Use `make self-check`;
a sibling Popo checkout is not needed.  Shared Make rules are adopted under `.make`, with source
hashes and reviewed adaptations recorded in `.make/upstream.json`.  See the [Make guide].

The shared SQL package owns reusable models and SQL tests; consumers retain profiles, ingestion and
orchestration.  Fixtures and data contracts remain independently verified in each checkout.  ETLPlus
uses its published client and transform APIs in its own demo; Airflow and Dagster retain their
domain-specific requests adapter.  See each project's source and dependency policy for the current
installed baseline.

## Shared Transformations

Models and SQL tests now come from the pinned [shared package][shared dbt setup].  The consumer owns
its profile and orchestration rather than editable SQL copies.

[Make guide]: ../.make/README.md
[architecture]: ../ARCHITECTURE.md
[archive replay]: REPLAY.md
[shared dbt setup]: SHARED_DBT.md
