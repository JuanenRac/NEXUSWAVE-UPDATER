# =============================================================================
# NEXUSWAVE-UPDATER - Manifest and version text at their edges
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
from __future__ import annotations

import json

import pytest

from nexuswave_updater.project_manifest import ManifestValidationError, parse_manifest
from nexuswave_updater.version_parse import Version, parse_version


def _manifest(**changes: object) -> str:
    data: dict[str, object] = {
        "schema_version": "1.0",
        "ecosystem": "NEXUSWAVE",
        "name": "NEXUSWAVE-EXAMPLE",
        "version": "1.2.3",
        "role": "An example service",
        "stack": "python",
        "technologies": ["Python"],
        "deployment_target": "The central server",
        "maturity": "functional",
        "family": "Example family",
        "parent": None,
        "native_version": "1.2.3",
        "build": "python -m build",
        "notes": "A test-only manifest.",
    }
    data.update(changes)
    return json.dumps(data)


def _refused(**changes: object) -> None:
    with pytest.raises(ManifestValidationError):
        parse_manifest(_manifest(**changes))


class TestTheRootAndTheText:
    @pytest.mark.parametrize("text", ["", "   ", "{", "[]", "null", "7", '"text"', "true"])
    def test_a_text_that_is_not_an_object_is_refused_not_raised(self, text):
        with pytest.raises(ManifestValidationError):
            parse_manifest(text)

    def test_a_byte_order_mark_in_the_text_is_refused_as_json(self):
        with pytest.raises(ManifestValidationError, match="invalid JSON"):
            parse_manifest("\ufeff" + _manifest())

    def test_a_final_new_line_is_fine(self):
        assert parse_manifest(_manifest() + "\n").version == "1.2.3"

    def test_a_field_that_is_not_known_is_refused(self):
        _refused(unknown_field="x")


class TestVersions:
    @pytest.mark.parametrize(
        "bad",
        ["1.2.3\n", " 1.2.3", "1.2.3 ", "1.2", "1", "1.2.3.", ".1.2.3", "1.2.3.4.5", "+1.2.3", "-1.2.3", "1..3", "v1.2.3", "1.2.x", "", "1_0.2.3", "1.2.3-rc1"],
    )
    def test_a_version_that_is_not_numbers_with_dots_is_refused(self, bad):
        _refused(version=bad, native_version=bad)

    @pytest.mark.parametrize("bad", [123, 1.2, True, None, ["1.2.3"], {"a": 1}])
    def test_a_version_that_is_not_a_text_is_refused(self, bad):
        _refused(version=bad)

    def test_a_fourth_number_is_accepted(self):
        assert parse_manifest(_manifest(version="0.8.0.1", native_version="0.8.0.1")).version == "0.8.0.1"

    def test_the_native_version_must_be_the_same_text(self):
        _refused(native_version="1.2.4")
        _refused(native_version="1.2.3.0")

    @pytest.mark.parametrize("good", ["1.2.3", "0.0.0", "10.20.30", "1.2.3.4"])
    def test_min_common_that_is_a_version_is_kept(self, good):
        assert parse_manifest(_manifest(min_common=good)).min_common == good

    @pytest.mark.parametrize("bad", ["1.2", "1.2.3\n", "", None, 5, True, []])
    def test_min_common_that_is_not_a_version_is_ignored_never_refused(self, bad):
        assert parse_manifest(_manifest(min_common=bad)).min_common is None


class TestTexts:
    @pytest.mark.parametrize("field", ["name", "role", "stack", "deployment_target", "maturity", "family", "native_version", "notes"])
    @pytest.mark.parametrize("bad", ["", "   ", "\n", None, 0, False, [], {}])
    def test_a_required_text_that_is_empty_or_not_a_text_is_refused(self, field, bad):
        _refused(**{field: bad})

    @pytest.mark.parametrize("bad", ["Functional", "FUNCTIONAL", "functional ", "mature", "scaffold"])
    def test_a_maturity_is_exactly_one_of_the_words(self, bad):
        _refused(maturity=bad)

    @pytest.mark.parametrize("bad", [None, [], ["a", "a"], [""], ["  "], ["a", 1], "Python", [None], {"a": 1}])
    def test_technologies_is_a_non_empty_list_of_unique_texts(self, bad):
        _refused(technologies=bad)

    @pytest.mark.parametrize("bad", ["", "  ", 0, False, [], {}])
    def test_a_parent_is_a_text_or_null(self, bad):
        _refused(parent=bad)

    def test_a_parent_text_is_kept(self):
        assert parse_manifest(_manifest(parent="NEXUSWAVE-CORE")).parent == "NEXUSWAVE-CORE"

    def test_a_build_that_is_empty_is_a_text_and_is_accepted_but_a_number_is_not(self):
        assert parse_manifest(_manifest(build="")).build == ""
        _refused(build=5)
        _refused(build=None)

    def test_the_name_must_match_the_expected_repository_exactly(self):
        assert parse_manifest(_manifest(), expected_name="NEXUSWAVE-EXAMPLE").name == "NEXUSWAVE-EXAMPLE"
        for other in ("nexuswave-example", "NEXUSWAVE-EXAMPLE ", "NEXUSWAVE-EXAMPLE\n", ""):
            with pytest.raises(ManifestValidationError):
                parse_manifest(_manifest(), expected_name=other)

    def test_the_ecosystem_and_the_schema_are_exact(self):
        _refused(ecosystem="nexuswave")
        _refused(ecosystem="SYNWAVE")
        _refused(schema_version="1")
        _refused(schema_version=1.0)


class TestRequires:
    @pytest.mark.parametrize("bad", ["NEXUSWAVE-CORE", "A\n", "", " A", "-A", ".A", "A B", "a/b", "\u00e9", [""], ["A", "A"], [1], [None], ["NEXUSWAVE-EXAMPLE"], {"A": 1}])
    def test_a_requirement_that_is_not_a_list_of_other_project_names_is_refused(self, bad):
        _refused(requires=bad)

    def test_names_with_dots_hyphens_and_underscores_are_accepted(self):
        assert parse_manifest(_manifest(requires=["A", "b.c_d-e", "9x"])).requires == ("A", "b.c_d-e", "9x")

    def test_an_empty_list_and_null_mean_nothing_required(self):
        assert parse_manifest(_manifest(requires=[])).requires == ()
        assert parse_manifest(_manifest(requires=None)).requires == ()


class TestParsingAVersionFromText:
    THREE = r"^version = (\d+)\.(\d+)\.(\d+)$"

    def test_no_match_gives_none(self):
        assert parse_version("nothing here", self.THREE) is None
        assert parse_version("", self.THREE) is None

    def test_a_pattern_with_fewer_than_three_groups_gives_none(self):
        assert parse_version("version = 1.2.3", r"version = (\d+\.\d+\.\d+)") is None

    def test_the_line_anchors_work_on_every_line_and_a_final_new_line_is_fine(self):
        assert str(parse_version("a\nversion = 1.2.3\nb\n", self.THREE)) == "1.2.3"
        assert str(parse_version("version = 1.2.3\n", self.THREE)) == "1.2.3"

    def test_the_first_match_wins(self):
        assert str(parse_version("version = 1.2.3\nversion = 9.9.9\n", self.THREE)) == "1.2.3"

    def test_a_fourth_group_that_did_not_take_part_is_a_three_part_version(self):
        pattern = r"(\d+)\.(\d+)\.(\d+)(?:\.(\d+))?"
        assert str(parse_version("1.2.3", pattern)) == "1.2.3"
        assert str(parse_version("1.2.3.0", pattern)) == "1.2.3.0"

    def test_a_dict_with_a_part_that_does_not_match_gives_none(self):
        pattern = {"major": r"M=(\d+)", "minor": r"m=(\d+)", "patch": r"p=(\d+)"}
        assert parse_version("M=1\nm=2\n", pattern) is None
        assert str(parse_version("M=1\nm=2\np=3\n", pattern)) == "1.2.3"

    def test_a_build_that_does_not_match_leaves_three_parts_and_below_the_threshold_is_ignored(self):
        pattern = {"major": r"M=(\d+)", "minor": r"m=(\d+)", "patch": r"p=(\d+)", "build": r"b=(\d+)"}
        assert str(parse_version("M=0\nm=8\np=0\n", pattern)) == "0.8.0"
        assert str(parse_version("M=0\nm=7\np=9\nb=5\n", pattern)) == "0.7.9"
        assert str(parse_version("M=0\nm=8\np=0\nb=5\n", pattern)) == "0.8.0.5"
        assert str(parse_version("M=1\nm=0\np=0\nb=0\n", pattern)) == "1.0.0.0"

    def test_a_number_without_a_limit_does_not_overflow(self):
        assert parse_version("version = 1.2." + "9" * 40, self.THREE).patch == int("9" * 40)

    def test_from_string_with_a_negative_or_empty_part_is_refused_when_it_is_not_numbers(self):
        for bad in ("1..3", "1.2.", ".1.2", "1.2.3.", "1.a.3", "1.2.3.4.5"):
            with pytest.raises(ValueError):
                Version.from_string(bad)

    def test_versions_with_a_zero_fourth_part_compare_equal_and_order_by_build(self):
        assert Version.from_string("1.2.3") == Version.from_string("1.2.3.0")
        assert not Version.from_string("1.2.3") < Version.from_string("1.2.3.0")
        assert Version.from_string("1.2.3.0") <= Version.from_string("1.2.3")
        assert Version.from_string("1.2.10") > Version.from_string("1.2.9")
