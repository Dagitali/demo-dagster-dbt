"""Verify the temporary JSON security bridge without installing packages."""

import argparse
import importlib
import importlib.metadata as metadata
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PINS = {'meteorjson': '3.13.0', 'meteorjson-orjson': '0.1.0'}
MISSING_REQUIREMENT = (
    "The package `dagster-dbt` requires `orjson`, but it's not installed"
)


def verify_metadata(root: Path) -> None:
    """Reject original orjson and drift from the reviewed replacement pins.

    Parameters
    ----------
    root : Path
        Checkout containing canonical project metadata and its uv lock.

    Raises
    ------
    ValueError
        If exclusions, replacement versions or the locked graph drift.
    OSError
        If metadata cannot be read.
    """
    project = tomllib.loads((root / 'pyproject.toml').read_text())
    lock = tomllib.loads((root / 'uv.lock').read_text())
    uv = project['tool']['uv']
    constraints = ['meteorjson-orjson==0.1.0']
    if (
        uv.get('exclude-dependencies') != ['orjson']
        or uv.get('constraint-dependencies') != constraints
        or lock.get('manifest', {}).get('excludes') != ['orjson']
    ):
        raise ValueError('Only the reviewed orjson exclusion is permitted')
    dependencies = project['project']['dependencies']
    if 'meteorjson[orjson]==3.13.0' not in dependencies:
        raise ValueError('Declare the pinned meteorjson compatibility extra')
    packages = {package['name']: package for package in lock['package']}
    if 'orjson' in packages:
        raise ValueError('The vulnerable orjson distribution must not be locked')
    for name, version in PINS.items():
        if packages.get(name, {}).get('version') != version:
            raise ValueError(f'Missing or changed replacement pin: {name}')
    extras = packages['meteorjson'].get('optional-dependencies', {})
    if extras.get('orjson') != [{'name': 'meteorjson-orjson'}]:
        raise ValueError('The reviewed startup compatibility shim is missing')


def verify_backend() -> None:
    """Require the patched distribution and its active startup import alias.

    Raises
    ------
    ValueError
        If original orjson is installed or the alias/version/origin differs.
    ImportError, metadata.PackageNotFoundError
        If a required backend or distribution is missing.
    """
    try:
        metadata.distribution('orjson')
    except metadata.PackageNotFoundError:
        pass
    else:
        raise ValueError('Remove the original orjson distribution with make install')
    for name, version in PINS.items():
        if metadata.version(name) != version:
            raise ValueError(f'Unexpected installed JSON dependency: {name}')
    backend = importlib.import_module('meteorjson')
    alias = importlib.import_module('orjson')
    expected = Path(metadata.distribution('meteorjson').locate_file('meteorjson'))
    if alias is not backend or not Path(backend.__file__).resolve().is_relative_to(
        expected.resolve()
    ):
        raise ValueError('orjson imports must resolve to the installed meteorjson')


def verify_compatibility(result: subprocess.CompletedProcess[str]) -> None:
    """Accept only uv's exact documented bridge metadata mismatch.

    Parameters
    ----------
    result : subprocess.CompletedProcess of str
        Output of uv pip check for the selected environment, without color.

    Raises
    ------
    ValueError
        If any other incompatibility or tool error is reported.
    """
    if result.returncode == 0:
        return
    lines = (result.stdout + result.stderr).strip().splitlines()
    permitted = (
        re.compile(r'Checked \d+ packages? in .+'),
        re.compile(r'Using Python .+ environment at: .+'),
    )
    if (
        result.returncode != 1
        or lines.count(MISSING_REQUIREMENT) != 1
        or lines.count('Found 1 incompatibility') != 1
        or any(
            line not in (MISSING_REQUIREMENT, 'Found 1 incompatibility')
            and not any(pattern.fullmatch(line) for pattern in permitted)
            for line in lines
        )
    ):
        raise ValueError('Unapproved environment incompatibility:\n' + '\n'.join(lines))


def main() -> None:
    """Check locked inputs, the active backend and installed compatibility.

    Raises
    ------
    ValueError, OSError, ImportError
        If metadata, the backend or installed dependency compatibility fails.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--metadata-only', action='store_true')
    args = parser.parse_args()
    verify_metadata(ROOT)
    if not args.metadata_only:
        verify_backend()
        result = subprocess.run(
            ['uv', '--color', 'never', 'pip', 'check', '--python', sys.executable],
            text=True,
            capture_output=True,
            check=False,
        )
        verify_compatibility(result)
    print('PASS: patched JSON backend; reviewed Dagster import substitution verified')


if __name__ == '__main__':
    main()
