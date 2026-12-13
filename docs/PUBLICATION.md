# Publication and CI Policy

## Quality Gates

`make check` runs lint/format validation, strict core typing, repository policy,
Markdown heading/link checks, shared-contract parity and unit/integration tests.
`make check-pre-push` then runs the actual fixture pipeline. Its recipe serializes
smoke after successful checks under both ordinary and parallel Make.

CI validates the lockfile with `uv sync --locked` during explicit setup. Later
quality commands use installed tools directly. Its dedicated Popo step is followed
by the remaining quality components; it does not repeat the full policy profile.
Bootstrap CI installs fresh default and alternate environments, verifies all-file
hooks and ordinary Git commits, and asserts metadata/lock bytes stay unchanged.
Dependency downloads and public Git access belong to setup/bootstrap; application
tests and fixture smoke require no live travel/weather API.

## Shared Contracts

Each clone verifies SQL, fixtures, shared validation tooling and Make includes against its committed manifest.
Independent manifests alone cannot prove synchronization across repositories.
Compare actual sibling clones before integrating shared changes:

```sh
.venv/bin/python -m travel_demo.parity --reference ../demo-airflow-dbt --reference ../demo-dagster-dbt --reference ../demo-etlplus-dbt
```

Intentional shared changes must update all implementations and manifests through
reviewed PRs. Do not regenerate hashes to suppress unexplained drift.

## Environments and Hooks

Default setup uses .venv. `make install VENV_DIR=/absolute/path/to/env` selects an
alternate managed environment; `make hooks` must use that same VENV_DIR. Hooks
record the installing interpreter's environment, export its VIRTUAL_ENV and put
its bin directory first on PATH. Moving the environment requires reinstallation.
Checks honor an active VIRTUAL_ENV. If overriding PYTHON with another command,
also set PYTHON_TOOL_BIN for native subprocesses such as dbt. This is explicit
because PYTHON can be a command prefix, not merely an executable pathname.

## Maintainer Checklist

- Review feature PRs into develop, then review release integration into main.
- Confirm license, current default-branch docs and relevant hosted CI results.
- Verify supported branch protections, required checks and review rules.
- Verify private vulnerability reporting and a monitored reporting contact.
- Review tracked content and history for unintended private material.
- Change visibility only after explicit approval; no Make target publishes.

The 2026-12-02 hosted audit recorded private-plan protection/reporting restrictions.
Recheck those settings at publication. Proposed settings remain reviewable in
`config/branch-protection.json`; the file does not establish hosted enforcement.
See SECURITY.md for the reporting boundary and VERIFICATION.md for dated evidence.

This is a source-checkout demo. Distribution publishing and automated deployment
are intentionally outside its quality/release contract.

## GitFlow Release Preparation

Prepare `release/MAJOR.MINOR.PATCH` from the reviewed develop baseline and open a release PR into
main for scope and validation review. Limit preparation to approved fixes, consistent metadata,
final changelog/release notes and evidence. The [release archive] indexes version-specific records;
[release 0.2.0] describes this minor release.

Final-form wording uses an explicit release date and delivered behavior without claiming that a
tag or publication already exists. Review successful checks on the exact release head before
finishing it. No document or passing CI authorizes an automatic merge, tag or publication.

The maintainer's VS Code GitFlow extension workflow may finish an explicitly approved release
locally: merge into main, create the annotated tag and merge back into develop, then push the
completed branches/tag using the usual workflow. A release PR can be the review record for that
local integration; do not finish the same release a second time through a competing merge path.
Local hooks and post-push CI remain enabled. Hosted protections must be compatible with the chosen
maintainer workflow; do not impose administrator-enforced PR-only delivery without authorization.
This preparation does not finish GitFlow, push main/develop, create a tag or publish a release.

[release archive]: releases/README.md
[release 0.2.0]: releases/v0.2.0.md
