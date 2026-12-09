"""
Materialize the real partitioned asset graph including dbt model/test events.
"""

import os

os.environ['TRAVEL_FIXTURE'] = '1'
from travel_demo.definitions import defs

result = defs.resolve_job_def('travel_weather').execute_in_process(
    partition_key='2026-11-29'
)
assert result.success
