"""Prove the bridge removes vulnerable code and preserves Dagster decoding."""

import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    'json_backend_check', ROOT / 'scripts/check_json_backend.py'
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_locked_and_installed_bridge():
    MODULE.verify_metadata(ROOT)
    MODULE.verify_backend()


@pytest.mark.parametrize('attack', ['exclusion', 'extra', 'version', 'original'])
def test_metadata_drift_fails(tmp_path, attack):
    for name in ('pyproject.toml', 'uv.lock'):
        shutil.copyfile(ROOT / name, tmp_path / name)
    path = tmp_path / (
        'pyproject.toml' if attack in ('exclusion', 'extra') else 'uv.lock'
    )
    text = path.read_text()
    if attack == 'exclusion':
        text = text.replace(
            'exclude-dependencies = ["orjson"]',
            'exclude-dependencies = ["orjson", "requests"]',
        )
    elif attack == 'extra':
        text = text.replace('meteorjson[orjson]', 'meteorjson')
    elif attack == 'version':
        text = text.replace(
            'name = "meteorjson"\nversion = "3.13.0"',
            'name = "meteorjson"\nversion = "0.0.0"',
        )
    else:
        text += '\n[[package]]\nname = "orjson"\nversion = "3.13.0"\n'
    path.write_text(text)
    with pytest.raises(ValueError):
        MODULE.verify_metadata(tmp_path)


def test_original_distribution_and_inactive_alias_fail(monkeypatch):
    monkeypatch.setattr(MODULE.metadata, 'distribution', lambda name: object())
    with pytest.raises(ValueError, match='original orjson'):
        MODULE.verify_backend()


def test_inactive_startup_alias_fails(monkeypatch):
    real = MODULE.importlib.import_module
    monkeypatch.setattr(
        MODULE.importlib,
        'import_module',
        lambda name: object() if name == 'orjson' else real(name),
    )
    with pytest.raises(ValueError, match='imports must resolve'):
        MODULE.verify_backend()


def diagnostic(message=MODULE.MISSING_REQUIREMENT, count=1, code=1):
    return subprocess.CompletedProcess(
        [],
        code,
        '',
        f'Checked 138 packages in 10ms\nFound {count} incompatibility\n{message}\n',
    )


def test_only_reviewed_metadata_substitution_is_accepted():
    MODULE.verify_compatibility(diagnostic())
    MODULE.verify_compatibility(subprocess.CompletedProcess([], 0, '', ''))


@pytest.mark.parametrize('attack', ['other', 'additional', 'tool', 'duplicate'])
def test_all_other_incompatibilities_fail(attack):
    result = diagnostic()
    if attack == 'other':
        result = diagnostic(
            'The package `dagster` requires `requests`, but it is missing'
        )
    elif attack == 'additional':
        result = diagnostic(MODULE.MISSING_REQUIREMENT + '\nAnother incompatibility', 2)
    elif attack == 'tool':
        result.returncode = 2
    else:
        result = diagnostic(
            MODULE.MISSING_REQUIREMENT + '\n' + MODULE.MISSING_REQUIREMENT
        )
    with pytest.raises(ValueError, match='Unapproved environment'):
        MODULE.verify_compatibility(result)


def test_clean_interpreter_and_dagster_use_patched_backend():
    result = subprocess.run(
        [
            sys.executable,
            '-I',
            '-c',
            """
import importlib.metadata as metadata
import meteorjson
import orjson
from dagster_dbt import dbt_manifest, utils
from dagster_dbt.core import dbt_cli_invocation
assert orjson is meteorjson
assert all(module.orjson is meteorjson for module in
           (dbt_manifest, utils, dbt_cli_invocation))
try:
    metadata.distribution('orjson')
except metadata.PackageNotFoundError:
    pass
else:
    raise AssertionError('Original orjson is installed')
""",
        ],
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_patched_key_cache_and_released_memoryview():
    MODULE.verify_backend()
    import orjson

    payload = b'{"admin":false,"group:tkim2bobgfja6gmln7n":true}'
    assert orjson.loads(payload) == json.loads(payload)
    assert orjson.loads(b'{"admin":false}') == {'admin': False}
    assert orjson.loads(b'{"group:tkim2bobgfja6gmln7n":true}') == {
        'group:tkim2bobgfja6gmln7n': True
    }
    view = memoryview(b'{}')
    view.release()
    with pytest.raises(orjson.JSONDecodeError):
        orjson.loads(view)


def test_compact_serialization_and_invalid_json_contract():
    MODULE.verify_backend()
    import orjson

    payload = ['x' * 4096, 12345, -67890, [[], [1, 2, 3]], {'station': 'KBOS'}]
    serialized = orjson.dumps(payload)
    assert isinstance(serialized, bytes)
    assert json.loads(serialized) == payload
    with pytest.raises(orjson.JSONDecodeError):
        orjson.loads(b'{invalid')
