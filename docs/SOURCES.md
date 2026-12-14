<!--
SOURCES.md
demo-dagster-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Source Selection and Contracts.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Source Selection and Contracts

Evaluated 2026-12-01.  The orchestration demos use the same NWS airport weather contract.  No
employee, expense, itinerary or synthetic corporate records are included.  The committed test
weather is deliberately synthetic and marked `synthetic_fixture`.  Live rows are marked `nws_live`;
replaying a date replaces its provenance along with its rows.

| Source | Suitability | Decision |
| --- | --- | --- |
| [BTS reporting carrier on-time] | Real flight delays, monthly ZIP/CSV releases; not employee travel; delayed publication and larger downloads | Best future actual-delay enrichment, excluded from daily live demo |
| [FAA airport status] | Operational disruption context; official site does not by itself establish a supported historical REST contract | Do not scrape or treat as stable historical API |
| [OpenSky] | Aircraft states, not tickets/delay causes; OAuth client credentials recommended; anonymous live state probe succeeded, but credits/history vary | Excluded |
| [NWS API] | Public REST GeoJSON, no API key; ASOS airport stations | Selected: KBOS, KJFK, KEWR |
| [Aviation Weather Center] | Documented METAR REST alternative; limited history, rate/row limits | Future adapter, not implemented |

NWS endpoint: `/stations/{station}/observations?start=...&end=...&limit=500`.  UTC daily partitions
are half-open [00:00, next 00:00); follow `pagination.next`, cap at 20 pages, validate host and
detect cycles.  Recent observations only: an arbitrary historical backfill may fail; use retained
raw snapshots or fixtures for interview replay.  Empty station/day fails before replacing any
warehouse rows.  NWS readings can be missing, delayed or corrected.  Nulls remain null; no zero
imputation.  Wind is validated as `wmoUnit:km_h-1`, visibility as `wmoUnit:m`.  Retries cover
transient HTTP failures with Retry-After and bounded connect/read timeouts.  Set `NWS_USER_AGENT` to
your application and contact information for sustained use.

Risk heuristic: wind >=40 km/h OR visibility <1600 m => elevated; otherwise any missing metric =>
unknown; otherwise normal.  These are transparent demo screening thresholds, not flight operating
minimums, a causal estimate, or a delay forecast.  Observation percentages are not time-weighted:
ASOS special reports can bias them.  UTC day is deliberate; local airport business dates would
require timezone modeling.

- [Direct Access Probes on 2026-12-01](#direct-access-probes-on-2026-12-01)

## Direct Access Probes on 2026-12-01

- NWS KBOS observations: HTTP 200, valid GeoJSON.  Full live daily runs fetched KBOS/KJFK/KEWR for
  2026-11-30: 268 validated rows in each demo.
- AWC `/api/data/metar?ids=KBOS&format=json`: HTTP 200, valid METAR JSON.  The documentation
  currently also mentions `/api/site`; only `/api/data` was probed.
- OpenSky `/api/states/all` with Northeast bounding box: HTTP 200 anonymously, valid states
  response.  This does not verify historical flights or guarantee ongoing access.
- BTS September 2026 reporting-carrier ZIP: HTTP HEAD 200, Content-Length 28,110,802.  File contents
  were not downloaded or validated; no BTS ingestion is implemented.
- FAA status website was evaluated as a source option; its API was not live-tested.

[Aviation Weather Center]: https://aviationweather.gov/data/api/
[FAA airport status]: https://nasstatus.faa.gov/
[OpenSky]: https://openskynetwork.github.io/opensky-api/rest.html
[BTS reporting carrier on-time]: https://www.transtats.bts.gov/DL_SelectFields.aspx?QO_fu146_anzr=b0-gvzr&gnoyr_VQ=FGJ
[NWS API]: https://www.weather.gov/documentation/services-web-api
