# =============================================================================
# NEXUSWAVE-UPDATER - Signed package check and rollback model
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
from __future__ import annotations

import hashlib
import json
from dataclasses import replace

import pytest

from nexuswave_updater import package_model as pm

PAYLOAD = b"firmware image"
SIGNER = "aa11"


def _check(signer: str, message: bytes, signature: str) -> bool:
    """A stand-in for the real check: the 'signature' of this fake is the signer plus the first 8 hex digits of the message digest."""
    return signature == signer + hashlib.sha256(message).hexdigest()[:8]


def _package(**changes) -> pm.Package:
    base = pm.Package("0.0.2", 2, hashlib.sha256(PAYLOAD).hexdigest(), len(PAYLOAD), SIGNER, "")
    base = replace(base, signature=SIGNER + hashlib.sha256(base.signed_message()).hexdigest()[:8])
    return replace(base, **changes)


POLICY = pm.PackagePolicy(max_boot_attempts=2, trusted_signers=(SIGNER,))


def test_good_package_is_accepted():
    assert pm.verify_package(_package(), PAYLOAD, POLICY, 1, _check) is None


def test_default_policy_trusts_nobody():
    assert pm.verify_package(_package(), PAYLOAD, pm.load_policy(), 1, _check) == pm.UNTRUSTED_SIGNER


@pytest.mark.parametrize(
    "changes, payload, installed, expected",
    [
        ({"version": ""}, PAYLOAD, 1, pm.MALFORMED),
        ({"sha256": "abc"}, PAYLOAD, 1, pm.MALFORMED),
        ({"counter": -1}, PAYLOAD, 1, pm.MALFORMED),
        ({}, PAYLOAD + b"!", 1, pm.BAD_DIGEST),
        ({"sha256": "0" * 64}, PAYLOAD, 1, pm.BAD_DIGEST),
        ({"signer": "bb22"}, PAYLOAD, 1, pm.UNTRUSTED_SIGNER),
        ({"signature": "forged"}, PAYLOAD, 1, pm.BAD_SIGNATURE),
        ({}, PAYLOAD, 2, pm.COUNTER_ROLLBACK),
        ({}, PAYLOAD, 5, pm.COUNTER_ROLLBACK),
    ],
)
def test_refusals(changes, payload, installed, expected):
    assert pm.verify_package(_package(**changes), payload, POLICY, installed, _check) == expected


def test_a_signed_field_changed_after_signing_is_refused():
    assert pm.verify_package(replace(_package(), counter=9), PAYLOAD, POLICY, 1, _check) == pm.BAD_SIGNATURE


def test_size_limit_and_counter_switch():
    small = replace(POLICY, max_package_bytes=len(PAYLOAD) - 1)
    assert pm.verify_package(_package(), PAYLOAD, small, 1, _check) == pm.TOO_LARGE
    relaxed = replace(POLICY, require_counter_increase=False)
    assert pm.verify_package(_package(), PAYLOAD, relaxed, 7, _check) is None


def test_policy_file_is_validated(tmp_path):
    path = tmp_path / "p.json"
    path.write_text(json.dumps({"max_boot_attempts": 5, "trusted_signers": ["x"]}), encoding="utf-8")
    policy = pm.load_policy(path)
    assert policy.max_boot_attempts == 5 and policy.trusted_signers == ("x",)
    path.write_text(json.dumps({"max_boots": 5}), encoding="utf-8")
    with pytest.raises(ValueError):
        pm.load_policy(path)
    path.write_text(json.dumps({"max_boot_attempts": 0}), encoding="utf-8")
    with pytest.raises(ValueError):
        pm.load_policy(path)


def test_shipped_policy_matches_the_defaults():
    assert pm.load_policy() == pm.PackagePolicy()


def test_confirmed_update_becomes_the_baseline():
    slots = pm.SlotModel(POLICY, "0.0.1", 1)
    slots.install(_package())
    assert slots.trial and slots.running_version == "0.0.2" and slots.installed_counter == 1
    assert slots.boot_started() is False
    slots.confirm()
    assert not slots.trial and slots.installed_counter == 2
    slots.install(_package(version="0.0.3", counter=3))
    assert slots.active == "a"


def test_unconfirmed_update_rolls_back_after_the_allowed_boots():
    slots = pm.SlotModel(POLICY, "0.0.1", 1)
    slots.install(_package())
    assert [slots.boot_started(), slots.boot_started(), slots.boot_started()] == [False, False, True]
    assert slots.running_version == "0.0.1" and not slots.trial
    assert slots.installed_counter == 1
    assert slots.boot_started() is False


def test_manual_rollback_and_nothing_to_roll_back():
    slots = pm.SlotModel(POLICY, "0.0.1", 1)
    assert slots.rollback() is False
    slots.install(_package())
    assert slots.rollback() is True and slots.running_version == "0.0.1"


def test_no_second_install_during_a_trial():
    slots = pm.SlotModel(POLICY)
    slots.install(_package())
    with pytest.raises(RuntimeError):
        slots.install(_package(version="0.0.3", counter=3))
