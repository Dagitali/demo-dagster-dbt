# Architecture and Interview Walkthrough

`NWS / synthetic fixture -> immutable content-addressed JSON -> validated raw.weather`
`-> dbt stg_weather -> incremental fct_weather_risk -> mart_airport_day`

Grain: station + UTC observation timestamp; source corrections replace that key.
Each execution downloads one complete day for all three airports before changing data.
All raw replacements and a successful-load audit record commit in one DuckDB transaction.
An append-only audit stores row counts, mode and snapshot SHA256/path. Failed loads
leave the prior partition intact; partial archives can remain for investigation.
Replays replace a partition, never append duplicate facts. dbt removes the selected
partition before incremental insert so disappeared observations do not survive.
First dbt build processes all retained raw dates; later builds process the selected day.
The small daily aggregate is a view over all incremental facts. dbt has its own transaction;
raw + dbt are not one atomic publication. On dbt failure rerun build for the same date.
Pre-hooks execute in the dbt model transaction; integration tests verify correction/deletion.

Quality: unit/range/station/time contracts before load, PK uniqueness, explicit missing
measures, per-date airport coverage, mart grain and metric bounds, full raw/fact reconciliation.
No minimum observation cadence is enforced: coverage is a presence check, not proof of
24-hour completeness. Monitor observation counts and missingness before real decisions.
Raw archive replay loader is not implemented; archives are retained for forensic recovery.

## Operational Boundaries

Local warehouse uses one writer; serialize whole ingest+dbt runs. Airflow max_active_runs=1;
Dagster demo CLI uses one in-process materialization. For concurrent Dagster UI/daemon
runs configure a run queue concurrency limit of one. Neither a multi-user service nor
warehouse locking across arbitrary CLI invocations is provided. Production: separate
object storage, transactional warehouse, source SLAs, secrets management, structured
monitoring, schema evolution and atomic mart publication. Date ranges are bounded
at 31 days by CLI. Future dates and unavailable source history fail coverage.

## Five-Minute Interview Story

1. State the stakeholder question: which Northeast airports had elevated weather exposure?
2. Show `make demo`, the three mart rows and provenance. Explain proxy vs actual delays.
3. Replay the date: stable fact count, additional audit row.
4. Run the two-day fixture backfill and demonstrate late correction tests.
5. Show scheduler dependency graph, retries and partition semantics.
6. Discuss single-writer local tradeoff and moving dbt SQL to an enterprise warehouse.

## Dagitali Reuse Review

Inspected sibling `demo-aws-cdk-data-pipeline`, `.make`, Popo and local ETLPlus at
[Dagitali/ETLPlus](https://github.com/Dagitali/ETLPlus).
Popo inspected revision: 92083b6ba41eb8aaa3aa2a328b39078d523c53f5.
ETLPlus inspected revision: 41a99fc7bf5bbdaccafba0bf8a196bacca524ef7.
Adopted source layout, canonical pyproject metadata, Python 3.13, Ruff single quotes,
pytest and explicit repository policy. No sibling working tree was changed.
ETLPlus exposes EndpointClient pagination/retry and ops transforms; the existing CDK
demo uses `etlplus.ops.transform.transform` for projections. This demo keeps a small
NWS-specific requests adapter because its timestamp normalization, unit contracts,
source snapshots and transactional day replacement remain domain-specific. ETLPlus's
broad format/database dependency set is unnecessary here. No untested optional wrapper
is presented as a working integration. A future adapter can replace `fetch` using
EndpointClient while preserving normalize/ingest contracts and parity tests.
Popo Python-policy config is included; run the sibling CLI explicitly as documented.
Shared Make fragments were reviewed but not copied wholesale: these demos need small,
self-contained install/test commands and reproducible lock files.
