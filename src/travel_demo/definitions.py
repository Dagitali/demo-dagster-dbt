"""Partitioned raw asset and native dbt model assets with streamed test results."""

import os

from dagster import (
    AssetExecutionContext,
    DailyPartitionsDefinition,
    Definitions,
    MaterializeResult,
    RetryPolicy,
    asset,
    build_schedule_from_partitioned_job,
    define_asset_job,
)
from dagster_dbt import DbtCliResource, dbt_assets

from travel_demo.pipeline import ROOT, ingest, warehouse

PARTITIONS = DailyPartitionsDefinition(start_date='2026-11-28', timezone='UTC')
PROJECT = ROOT / 'dbt'
# Run `travel-demo parse` first; importing definitions never downloads or runs dbt.
MANIFEST = PROJECT / 'target/manifest.json'
os.environ['TRAVEL_WAREHOUSE'] = str(warehouse())


@asset(partitions_def=PARTITIONS, retry_policy=RetryPolicy(max_retries=2, delay=5))
def raw_weather(context: AssetExecutionContext):
    result = ingest(context.partition_key, fixture=os.environ.get('TRAVEL_FIXTURE') == '1')
    return MaterializeResult(metadata=result)


@dbt_assets(
    manifest=MANIFEST, partitions_def=PARTITIONS, retry_policy=RetryPolicy(max_retries=2, delay=5)
)
def weather_models(context: AssetExecutionContext, dbt: DbtCliResource):
    yield from dbt.cli(
        ['build', '--vars', '{"partition_date": "' + context.partition_key + '"}'], context=context
    ).stream()


job = define_asset_job('travel_weather', selection='*', partitions_def=PARTITIONS)
defs = Definitions(
    assets=[raw_weather, weather_models],
    jobs=[job],
    schedules=[build_schedule_from_partitioned_job(job, hour_of_day=6)],
    resources={'dbt': DbtCliResource(project_dir=PROJECT, profiles_dir=PROJECT)},
)
