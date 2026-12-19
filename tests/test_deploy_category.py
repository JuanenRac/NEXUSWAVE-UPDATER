# =============================================================================
# NEXUSWAVE-UPDATER - tests/test_deploy_category.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""Real regression coverage for deploy_category.py, keyed on the actual
`deployment_target` text every real NEXUSWAVE repository ships today -
not synthetic examples. Before this module existed, the desktop GUI
compared these same strings against HYDRA-UMC's own closed enum
(cm5/user-pc/mobile/wearable/dev-server) with `==`; none of them ever
matched, so every filter button except "all" silently showed zero
projects, and the Deploy column tried to translate the raw free text
itself as an i18n key."""

from nexuswave_updater.deploy_category import DEPLOY_CATEGORIES, categorize_deployment_target
from nexuswave_updater.project_manifest import parse_manifest
from nexuswave_updater.registry import entry_from_manifest


# name -> (real deployment_target text, expected category)
REAL_VALUES = {
    'Android 8.0 or newer': 'mobile',
    'Wear OS 3 or newer': 'mobile',
    'Web browsers, served by nginx': 'browser',
    'Linux computer with Node.js 22+': 'server',
    'Candidate: ESP32-P4 board (not decided)': 'field-node',
    'Platform not chosen': 'field-node',
    'Development or service computer': 'workstation',
    'No board designed yet': 'shared',
    'Development computer and CI': 'workstation',
}


def test_every_real_nexuswave_manifest_value_is_categorized_as_expected():
    for raw, expected in REAL_VALUES.items():
        assert categorize_deployment_target(raw) == expected, raw


def test_every_category_used_above_is_a_real_declared_category():
    used = set(REAL_VALUES.values())
    assert used <= set(DEPLOY_CATEGORIES)
    assert "all" in DEPLOY_CATEGORIES  # the GUI's own "no filter" option


def test_an_unrecognized_value_falls_back_to_shared_not_silence():
    # A real, visible bucket - never a project that matches no rule and
    # therefore never appears under any specific filter at all.
    assert categorize_deployment_target("Something nobody wrote yet") == "shared"


def test_matching_is_case_insensitive():
    assert categorize_deployment_target("ANDROID 8.0 OR NEWER") == "mobile"
    assert categorize_deployment_target("linux on the COMPUTE module") == "server"


def test_project_entry_exposes_the_category_computed_from_deploy():
    manifest = parse_manifest(
        r'''{
          "schema_version": "1.0", "ecosystem": "NEXUSWAVE",
          "name": "NEXUSWAVE-EXAMPLE", "version": "1.2.3",
          "role": "An example service", "stack": "python", "technologies": ["Python"],
          "deployment_target": "Android 10+", "maturity": "functional",
          "family": "Examples", "parent": null,
          "native_version": "1.2.3",
          "build": "python -m example", "notes": "Example."
        }''',
        expected_name="NEXUSWAVE-EXAMPLE",
    )
    entry = entry_from_manifest(manifest)

    assert entry.deploy == "Android 10+"  # unchanged: the project's own real text
    assert entry.deploy_category == "mobile"  # what the GUI filter actually uses
