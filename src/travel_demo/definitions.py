"""
Partitioned raw asset and native dbt model assets with streamed test results.
"""

import os
from collections.abc import Iterator, Mapping
from typing import Any

from dagster import (
    AssetExecutionContext,
    AssetKey,
    DailyPartitionsDefinition,
    Definitions,
    MaterializeResult,
    RetryPolicy,
    asset,
    build_schedule_from_partitioned_job,
    define_asset_job,
)
from dagster_dbt import DagsterDbtTranslator, DbtCliResource, dbt_assets

from travel_demo.pipeline import ROOT, ingest, warehouse

PARTITIONS = DailyPartitionsDefinition(start_date='2026-11-28', timezone='UTC')
PROJECT = ROOT / 'dbt'
# Run `travel-demo parse` first; importing definitions never downloads or runs dbt.
MANIFEST = PROJECT / 'target/manifest.json'
os.environ['TRAVEL_WAREHOUSE'] = str(warehouse())


@asset(partitions_def=PARTITIONS, retry_policy=RetryPolicy(max_retries=2, delay=5))
def raw_weather(context: AssetExecutionContext) -> MaterializeResult:
    """Load and validate one daily raw asset partition.

    Parameters
    ----------
    context : AssetExecutionContext
        Execution context containing the ISO UTC partition key.

    Returns
    -------
    MaterializeResult
        Successful load metadata including row count and source mode.

    Raises
    ------
    Exception
        If extraction, validation or transactional loading fails.
    """
    result = ingest(
        context.partition_key, fixture=os.environ.get('TRAVEL_FIXTURE') == '1'
    )
    return MaterializeResult(metadata=result)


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
            return AssetKey(['raw_weather'])
        return super().get_asset_key(dbt_resource_props)


@dbt_assets(
    manifest=MANIFEST,
    dagster_dbt_translator=TravelTranslator(),
    partitions_def=PARTITIONS,
    retry_policy=RetryPolicy(max_retries=2, delay=5),
)
def weather_models(
    context: AssetExecutionContext, dbt: DbtCliResource
) -> Iterator[Any]:
    """Stream dbt materializations and test events for one partition.

    Parameters
    ----------
    context : AssetExecutionContext
        Selected partition and asset execution context.
    dbt : DbtCliResource
        Configured project and profile resource.

    Yields
    ------
    Dagster event
        Native dbt model materialization or data-test event.

    Raises
    ------
    Exception
        If the dbt invocation or event translation fails.
    """
    yield from dbt.cli(
        ['build', '--vars', '{"partition_date": "' + context.partition_key + '"}'],
        context=context,
    ).stream()


job = define_asset_job('travel_weather', selection='*', partitions_def=PARTITIONS)
defs = Definitions(
    assets=[raw_weather, weather_models],
    jobs=[job],
    schedules=[build_schedule_from_partitioned_job(job, hour_of_day=6)],
    resources={'dbt': DbtCliResource(project_dir=PROJECT, profiles_dir=PROJECT)},
)
