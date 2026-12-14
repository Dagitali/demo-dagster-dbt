"""
Partitioned raw asset and native dbt model assets with streamed test results.
"""

import os
from collections.abc import Iterator, Mapping
from pathlib import Path
from typing import Any

from dagster import (
    AssetExecutionContext,
    AssetKey,
    DailyPartitionsDefinition,
    Definitions,
    RetryPolicy,
    asset,
    build_schedule_from_partitioned_job,
    define_asset_job,
)
from dagster_dbt import DagsterDbtTranslator, DbtCliResource, dbt_assets

from travel_demo.locking import writer_lock
from travel_demo.pipeline import ROOT, restore, stage

PARTITIONS = DailyPartitionsDefinition(start_date='2026-11-28', timezone='UTC')
PROJECT = ROOT / 'dbt'
# Run `travel-demo parse` first; importing definitions never downloads or runs dbt.
MANIFEST = PROJECT / 'target/manifest.json'


@asset(partitions_def=PARTITIONS, retry_policy=RetryPolicy(max_retries=2, delay=5))
def weather_snapshot(context: AssetExecutionContext) -> str:
    """Load and validate one daily raw asset partition.

    Parameters
    ----------
    context : AssetExecutionContext
        Execution context containing the ISO UTC partition key.

    Returns
    -------
    str
        Immutable capture manifest; no warehouse relation is changed.

    Raises
    ------
    Exception
        If extraction, validation or transactional loading fails.
    """
    manifest = stage(
        context.partition_key, fixture=os.environ.get('TRAVEL_FIXTURE') == '1'
    )
    context.add_output_metadata({'manifest': str(manifest)})
    return str(manifest)


class TravelTranslator(DagsterDbtTranslator):
    """Map the neutral raw source to the consumer ingestion asset."""

    def get_asset_key(
        self: 'TravelTranslator', dbt_resource_props: Mapping[str, Any]
    ) -> AssetKey:
        """Resolve raw source lineage within the consumer graph.

        Parameters
        ----------
        dbt_resource_props : Mapping[str, Any]
            Parsed dbt resource properties.

        Returns
        -------
        AssetKey
            Consumer ingestion key for sources, or the default model key.
        """
        if dbt_resource_props['resource_type'] == 'source':
            return AssetKey(['weather_snapshot'])
        return super().get_asset_key(dbt_resource_props)


@dbt_assets(
    manifest=MANIFEST,
    dagster_dbt_translator=TravelTranslator(),
    partitions_def=PARTITIONS,
    retry_policy=RetryPolicy(max_retries=2, delay=5),
)
def weather_models(
    context: AssetExecutionContext, dbt: DbtCliResource, weather_snapshot: str
) -> Iterator[Any]:
    """Stream dbt materializations and test events for one partition.

    Parameters
    ----------
    context : AssetExecutionContext
        Selected partition and asset execution context.
    dbt : DbtCliResource
        Configured project and profile resource.
    weather_snapshot : str
        Immutable snapshot returned by the upstream capture asset.

    Yields
    ------
    Dagster event
        Native dbt model materialization or data-test event.

    Raises
    ------
    Exception
        If the dbt invocation or event translation fails.
    """
    selected = Path(
        os.environ.get('TRAVEL_WAREHOUSE', str(ROOT / 'data/travel.duckdb'))
    ).resolve()
    with writer_lock(selected):
        restore(Path(weather_snapshot))
        yield from dbt.cli(
            ['build', '--vars', '{"partition_date": "' + context.partition_key + '"}'],
            context=context,
        ).stream()


job = define_asset_job('travel_weather', selection='*', partitions_def=PARTITIONS)
defs = Definitions(
    assets=[weather_snapshot, weather_models],
    jobs=[job],
    schedules=[build_schedule_from_partitioned_job(job, hour_of_day=6)],
    resources={'dbt': DbtCliResource(project_dir=PROJECT, profiles_dir=PROJECT)},
)
