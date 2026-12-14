<!--
CONFIGURATION.md
demo-dagster-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Configuration sources, environment settings, and command boundaries.

Maintainer Notes
- Verify defaults and validation against the CLI, locking, scheduler, and Make sources.
- Keep source-specific interpretation separate from reusable execution settings.
-->

# Configuration Reference

This reference describes current source-checkout execution.  Command arguments select operations,
environment variables select runtime overrides, and committed files define tool and adapter
configuration.  Source units and metric interpretation belong in the [source evaluation] and
[scenario walkthrough].

- [Configuration Sources](#configuration-sources)
- [Environment Settings](#environment-settings)
- [Command Boundaries](#command-boundaries)
- [Automation Settings](#automation-settings)
- [Validation Rules](#validation-rules)

## Configuration Sources

| Source | Responsibility |
| --- | --- |
| `pyproject.toml`, `uv.lock` | Python metadata, tool policy and locked dependency selection |
| `Makefile`, `.make/` | Contributor commands and environment selection |
| `src/travel_demo/pipeline.py` | CLI arguments, source acquisition and warehouse path |
| `src/travel_demo/locking.py` | Local writer timeout and coordination |
| `dbt/profiles.yml`, `dbt/packages.yml`, package lock and reviewed pin manifest | Local adapter configuration and immutable shared SQL selection |
| `src/travel_demo/definitions.py` | Scheduler interval, retry and fixture behavior |

Select configuration before starting the process.  CLI flags and environment settings have separate
scopes; an orchestrator-only fixture override is not a substitute for the CLI flag.  Changing
station selection, schema or schedule requires source/contract review rather than adding an
undocumented environment variable.  Use the [shared dbt setup] for SQL dependency ownership.

## Environment Settings

| Setting | Default | Contract |
| --- | --- | --- |
| `TRAVEL_WAREHOUSE` | `data/travel.duckdb` under the source checkout | The CLI resolves the selected path to an absolute path and creates its parent directory; relative overrides resolve from the caller's working directory |
| `TRAVEL_LOCK_TIMEOUT` | 30 seconds | Finite, nonnegative wait for the cooperative warehouse writer lock |
| `NWS_USER_AGENT` | Built-in educational client identifier | HTTP User-Agent used by the live-source client; set an appropriate identifier without embedding credentials |
| `TRAVEL_FIXTURE` | Unset | Dagster extraction uses synthetic fixtures only when this value is exactly `1`; the common CLI uses `--fixture` instead |

Prefer an absolute warehouse override when sharing a path between shell and scheduler processes:

```sh
TRAVEL_WAREHOUSE="$PWD/data/fixture.duckdb" make demo
```

Use separate warehouse paths for synthetic and live comparisons: successful loads replace the
selected date's partition.  The CLI passes its resolved warehouse path to dbt and sets
`DBT_SEND_ANONYMOUS_USAGE_STATS=false` for that subprocess.  Direct dbt invocations must select the
intended profile and path explicitly; do not assume a different working directory has the same
relative-path interpretation.  Query examples using the default path must be adjusted for overrides.

## Command Boundaries

Run `travel-demo --help` in the selected installed environment for current argument names.

| Argument | Scope |
| --- | --- |
| `--date YYYY-MM-DD` | Date-based commands default to the previous complete UTC day when omitted, except replay, which requires explicit selection |
| `--end YYYY-MM-DD` | Inclusive end for `backfill` only; the range must contain 1–31 days |
| `--fixture` | Explicit synthetic input for the supported fixture dates, 2026-11-28 and 2026-11-29 |
| `--manifest PATH` | Replay one portable capture manifest; use either this or `--date`, not both |
| `--raw-only` | Replay raw data without building dbt; valid only for `replay` |

Replay rejects `--fixture` and `--end`; other commands reject `--manifest` and `--raw-only`.
Manifest paths resolve from the invoking process; portable captures retain their relative snapshot
basenames.  The [archive replay] guide owns provenance, transfer and recovery details.

## Automation Settings

Use `make json-backend-check` to verify the [JSON backend security] contract without installation or
network.  The documented backend substitution is the only accepted wheel-metadata mismatch; the
environment checker still rejects other missing or incompatible distributions.

Use the same `VENV_DIR` with `make install` and `make hooks` for an alternate managed environment.
`make show-venv` reports interpreter selection; an active virtual environment can also affect that
selection.  Hook installation captures the selected tools and discovered `uv` directory.  See the
[development setup] and [environment selection] before changing interpreter overrides.

Make accepts `DEMO_DATE`, `BACKFILL_START`, `BACKFILL_END` and `REPLAY_MANIFEST` for its
demonstration and replay targets.  These values do not rewrite the committed synthetic fixtures.
The Dagster entry point declares daily UTC partitions starting 2026-11-28 and a partitioned-job
schedule at 06:00 UTC.  Use the provided `config/dagster.yaml` with its queued-run limit of one
before enabling daemon execution.  Parse the dbt manifest before loading definitions, and repeat
parse when models change.  The [Project overview] shows local instance setup and the asset/partition
UI.

CI and advisory settings are declared in workflow YAML.  Repository protection configuration is a
policy declaration, not evidence of live enforcement.  Use the [workflow map] and
[branch-protection guide] for automation and integration boundaries.

## Validation Rules

Use an absolute warehouse override for Dagster so its lock target and inherited dbt profile refer to
the same path across working directories.  The common CLI passes its resolved path directly to dbt;
the Dagster resource uses its inherited environment/profile.

The CLI validates calendar dates, command-specific flag combinations and bounded backfill ranges.
Lock timeout parsing rejects invalid, negative and non-finite values.  Acquisition and replay also
validate observation and manifest contracts; setting a variable does not bypass them.  Warehouse
mutation, replay trust and recovery limits remain in the operating guides.

Fixture mode is explicit.  Live-source failure does not silently substitute fixtures.  No setting
adds distributed locking, network-filesystem guarantees, new platform support or production
publication.  The [testing guide] distinguishes deterministic local checks from live-source and
hosted validation.

[workflow map]: ../CI-CD-WORKFLOWS.md
[development setup]: ../CONTRIBUTING.md#development-setup
[environment selection]: ../CONTRIBUTING.md#locked-validation-and-alternate-environments
[branch-protection guide]: ../CONTRIBUTING.md#protected-branches-and-pr-routing
[Project overview]: ../README.md
[scenario walkthrough]: ARCHITECTURE.md
[JSON backend security]: JSON_BACKEND.md
[archive replay]: REPLAY.md
[shared dbt setup]: SHARED_DBT.md
[source evaluation]: SOURCES.md
[testing guide]: TESTING.md
