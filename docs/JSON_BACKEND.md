<!--
JSON_BACKEND.md
demo-dagster-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

JSON Backend Security.

Maintainer Notes
- Verify behavior against executable sources; preserve project-specific contracts and evidence.
- Keep reference definitions at the bottom, sorted by destination and then label.
-->

# JSON Backend Security

- [Remediation and Ownership](#remediation-and-ownership)
- [Setup and Environment Compatibility](#setup-and-environment-compatibility)
- [Local and CI Enforcement](#local-and-ci-enforcement)

## Remediation and Ownership

The December 2026 dependency audit found four advisories against upstream `orjson==3.13.0`, required
by `dagster-dbt==0.29.31`.  The review also recorded `dagster-dbt==0.29.33` declaring orjson and no
patched upstream orjson release.  These are December 2026 review observations, not a live
upstream-status check.

Use the documented [Trail of Bits migration]: pin `meteorjson[orjson]==3.13.0`, constrain
`meteorjson-orjson==0.1.0`, and exclude only the original `orjson` distribution through
`[tool.uv]`.  The compatibility extra installs a startup import hook; Dagster's existing orjson
imports resolve to the patched meteorjson module.  No application-specific monkey patch or
third-party wheel modification is used.  The original vulnerable distribution is absent from both
`uv.lock` and the installed environment.

This bridge is maintained by Trail of Bits through **May 31, 2027**. Dagitali
maintainers must review the upstream migration by **May 1, 2027** and remove the
bridge before its maintenance window closes. Prefer a supported Dagster release
that removes or replaces orjson. Review both lock and import behavior before
removing the exclusion, shim constraint and dedicated checks. The fork and shim
retain their own third-party license terms; this repository's license is unchanged.

## Setup and Environment Compatibility

Run `make install`, then `make check-pre-push`. Use uv: plain pip does not apply
the root project's exclusion policy. Never reinstall upstream orjson to satisfy
its name in Dagster's wheel metadata.

The unchanged dagster-dbt wheel still declares `Requires-Dist: orjson`, so raw
`uv pip check` reports that single missing distribution. The environment checker
still runs uv pip check and accepts only that exact Dagster-to-orjson metadata
mismatch after verifying the absent original distribution, exact replacement
versions, and active import alias from the installed meteorjson distribution.
Every other missing package, incompatible version, unexpected diagnostic and
tool failure remains an error. No package metadata is edited to conceal the
substitution. No vulnerability advisory is ignored.

## Local and CI Enforcement

`make json-backend-check` validates canonical pins, the locked graph, installed
backend identity and environment compatibility without installation or network.
It runs in ordinary quality checks, optional local hooks, explicit setup and CI.
CI also verifies metadata before installing dependencies. The existing supply
chain check validates canonical registry origins and SHA-256 artifact hashes;
the audit continues to inventory every locked registry dependency, including
meteorjson and its compatibility shim.

Regression tests cover accidental reintroduction, extra exclusions, pin drift,
inactive aliases, other dependency failures, isolated Python startup and actual
Dagster module imports. Backend tests check colliding keys across documents,
released memoryviews, compact mixed/nested serialization and invalid JSON.
The real Dagster fixture pipeline exercises manifest parsing, event decoding,
dbt builds and model tests. Fresh-clone bootstrap exercises both environment
layouts and ordinary installed Git hooks.

[Trail of Bits migration]: https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/
