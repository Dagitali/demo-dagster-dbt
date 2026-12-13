<!--
TEMPLATE.md
demo-dagster-dbt/docs/releases

Copyright © 2026 Dagitali LLC. All rights reserved.

Release-aligned scope, provenance and review guidance.

Maintainer Notes
- Preserve tag provenance and revision-specific evidence limits.
- Keep references at the bottom, sorted by destination and then label.
-->

# Release Record Template

Copy this structure to an agreed version record.  Replace all placeholders, include an explicit
version/date/status and preserve evidence limits.  Final-form wording does not create a tag or
publication.  Follow the [release policy] for separately authorized delivery operations.

- [Highlights](#highlights)
- [Change Scope](#change-scope)
- [Compatibility and Configuration](#compatibility-and-configuration)
  - [Breaking Changes](#breaking-changes)
  - [Deprecations](#deprecations)
- [Support Boundary](#support-boundary)
- [Validation](#validation)
- [Deployment and Rollback](#deployment-and-rollback)
- [Known Limitations and Follow-Up](#known-limitations-and-follow-up)

## Highlights

Describe the user-visible result and agreed release status.

## Change Scope

Summarize the reviewed diff and link to the changelog and relevant operating guides.

## Compatibility and Configuration

Record interpreter, dependency, shared SQL, schema and configuration effects.

### Breaking Changes

State confirmed breaks and migration steps; distinguish absence of recorded change from tested
compatibility.

### Deprecations

List deprecations and replacements, or explicitly state none after reviewing scope.

## Support Boundary

State the supported source-checkout and platform boundaries without inheriting upstream promises.

## Validation

Record revision, date, commands, actual local/hosted results and pending checks.  Link evidence and
never transfer current-checkout results to a historical tag.  Advisory results are time-specific.

## Deployment and Rollback

Describe explicit setup and recovery.  Preserve consistent warehouse/raw-archive backups and the
matching code/locks.  Assess schema compatibility before downgrading; raw and dbt transactions are
separate.  Merging, tagging and publication remain separately authorized operations.

## Known Limitations and Follow-Up

Document material limits and planned migration/exit work without promising unimplemented features.

[release policy]: ../PUBLICATION.md
