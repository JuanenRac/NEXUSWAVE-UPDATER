# =============================================================================
# NEXUSWAVE-UPDATER - A version written with digits of another script
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
from __future__ import annotations

import json

import pytest

from nexuswave_updater.project_manifest import VERSION_RE, ManifestValidationError, parse_manifest

FULL_WIDTH = "\uff11.\uff12.\uff13"
ARABIC_INDIC = "\u0661.\u0662.\u0663"


def _manifest(**changes: object) -> str:
    data: dict[str, object] = {
        "schema_version": "1.0", "ecosystem": "NEXUSWAVE", "name": "NEXUSWAVE-EXAMPLE", "version": "1.2.3",
        "role": "r", "stack": "python", "technologies": ["Python"], "deployment_target": "t", "maturity": "functional",
        "family": "f", "parent": None, "native_version": "1.2.3", "build": "b", "notes": "n",
    }
    data.update(changes)
    return json.dumps(data)


@pytest.mark.parametrize("bad", [FULL_WIDTH, ARABIC_INDIC])
def test_digits_of_other_scripts_are_not_a_version(bad):
    assert not VERSION_RE.fullmatch(bad)
    with pytest.raises(ManifestValidationError):
        parse_manifest(_manifest(version=bad, native_version=bad))


@pytest.mark.parametrize("bad", [FULL_WIDTH, ARABIC_INDIC])
def test_a_minimum_of_the_shared_contracts_in_other_digits_is_ignored(bad):
    assert parse_manifest(_manifest(min_common=bad)).min_common is None
