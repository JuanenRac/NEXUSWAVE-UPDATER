# =============================================================================
# NEXUSWAVE-UPDATER - tests/test_ascii_versions_and_asset_lists.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""A version text is three or four numbers of ASCII digits separated by dots and nothing else (int() alone takes a sign, spaces, a final line break, underscores and digits of other scripts), and an answer about the newest release lists its files as a list of objects."""
from __future__ import annotations

import json

import pytest

from nexuswave_updater import android_apk, signature, toolchain
from nexuswave_updater.version_parse import Version

FULL_WIDTH = "\uff11.\uff12.\uff13"
ARABIC_INDIC = "\u0661.\u0662.\u0663"


@pytest.mark.parametrize("text", ["-1.2.3", "+1.2.3", " 1.2.3", "1.2.3 ", "1.2.3\n", "1_0.2.3", "1.2.3.", ".1.2.3", "1..3", "1.2.-3", "\u0663.0.0", FULL_WIDTH, "1.2.\u0663", None, 123, True, b"1.2.3"])
def test_a_text_that_is_not_plain_numbers_is_not_a_version(text):
    with pytest.raises(ValueError):
        Version.from_string(text)                                         # type: ignore[arg-type]


def test_plain_numbers_still_read_and_leading_zeros_are_numbers():
    assert Version.from_string("01.002.0003") == Version(1, 2, 3)
    assert str(Version.from_string("10.20.30.40")) == "10.20.30.40"
    assert Version.from_string("0.0.0").build == 0


@pytest.mark.parametrize("name", ["v" + FULL_WIDTH, "v" + ARABIC_INDIC, "v1.2.\u0663"])
def test_a_release_tag_with_digits_of_other_scripts_is_not_a_release(name):
    assert not signature._RELEASE_TAG.fullmatch(name)


def test_a_release_tag_with_ascii_digits_still_is():
    assert signature._RELEASE_TAG.fullmatch("v1.2.3.4")
    assert signature._RELEASE_TAG.fullmatch("v10.20.30").groups() == ("10", "20", "30", None)


def test_the_version_of_a_tool_is_read_from_ascii_digits_only():
    assert toolchain.parse_version("\u0662\u0661") is None
    assert toolchain.parse_version("openjdk 21.0.1") == (21, 0)
    assert toolchain.parse_version("java 1.8.0_292") == (8, 0)   # Java's old 1.8 means 8


@pytest.mark.parametrize("assets", ["a.apk", {"name": "a.apk"}, 7, None, True])
def test_a_list_of_files_that_is_not_a_list_is_refused(assets):
    answer = json.dumps({"tag_name": "v1", "assets": assets}).encode()
    with pytest.raises(ValueError, match="does not list its files"):
        android_apk.release_assets("NEXUSWAVE-ANDROID", opener=lambda address: answer)


def test_entries_that_are_not_objects_are_skipped():
    answer = json.dumps({"tag_name": "v1", "assets": ["name", 5, None, [], {"name": "a.apk", "browser_download_url": "https://github.com/x/a.apk"}]}).encode()
    tag, found = android_apk.release_assets("NEXUSWAVE-ANDROID", opener=lambda address: answer)
    assert (tag, found) == ("v1", {"a.apk": "https://github.com/x/a.apk"})


def test_an_answer_without_files_lists_none():
    answer = json.dumps({"tag_name": "v1"}).encode()
    assert android_apk.release_assets("NEXUSWAVE-ANDROID", opener=lambda address: answer) == ("v1", {})
