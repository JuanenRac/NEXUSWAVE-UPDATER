# =============================================================================
# NEXUSWAVE-UPDATER - Signed package check and rollback as a model: package_model.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""A model of how a signed update package for a node is checked and how a bad update is undone, with only the standard library.

Nothing here reads a network, a device or a key: the package bytes and the signature check are passed in, so every outcome is deterministic. The limits come from
`data/package_policy.json` (or another file given to `load_policy`). No release key is configured yet, so the default list of trusted signers is empty and every
package is refused for an untrusted signer.

* `verify_package` returns `None` when a package may be installed, or the reason it must be refused.
* `SlotModel` keeps two slots: an update goes to the inactive one and is only a trial until it is confirmed; if it does not confirm within the allowed number of
  boots it is rolled back to the slot that was running before.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

DEFAULT_POLICY_FILE = Path(__file__).parent / "data" / "package_policy.json"
_POLICY_KEYS = ("max_boot_attempts", "max_package_bytes", "require_counter_increase", "trusted_signers")

MALFORMED = "malformed"
TOO_LARGE = "too_large"
BAD_DIGEST = "bad_digest"
UNTRUSTED_SIGNER = "untrusted_signer"
BAD_SIGNATURE = "bad_signature"
COUNTER_ROLLBACK = "counter_rollback"


@dataclass(frozen=True)
class PackagePolicy:
    max_boot_attempts: int = 3
    max_package_bytes: int = 268435456
    require_counter_increase: bool = True
    trusted_signers: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if self.max_boot_attempts < 1:
            raise ValueError("max_boot_attempts must be at least 1")
        if self.max_package_bytes < 1:
            raise ValueError("max_package_bytes must be positive")


def load_policy(path: str | Path = DEFAULT_POLICY_FILE) -> PackagePolicy:
    """Reads the policy file; an unknown or mistyped setting is refused instead of ignored."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    unknown = sorted(set(data) - set(_POLICY_KEYS))
    if unknown:
        raise ValueError("unknown setting: " + ", ".join(unknown))
    if "trusted_signers" in data:
        data["trusted_signers"] = tuple(data["trusted_signers"])
    return PackagePolicy(**data)


@dataclass(frozen=True)
class Package:
    version: str
    counter: int
    sha256: str
    size: int
    signer: str
    signature: str

    def signed_message(self) -> bytes:
        """What the signature covers: the identity and the digest of the payload, never the signature itself."""
        return f"{self.version}\n{self.counter}\n{self.sha256}\n{self.size}".encode()


#: Checks `signature` over `message` for the key of `signer`; supplied by the caller (the real one lives with the release key).
SignatureCheck = Callable[[str, bytes, str], bool]


def verify_package(package: Package, payload: bytes, policy: PackagePolicy, installed_counter: int, check_signature: SignatureCheck) -> str | None:
    """None when the package may be installed, otherwise the reason it is refused. The checks run from the cheapest to the most expensive."""
    if not package.version or package.counter < 0 or package.size < 0 or len(package.sha256) != 64:
        return MALFORMED
    if package.size > policy.max_package_bytes or len(payload) > policy.max_package_bytes:
        return TOO_LARGE
    if len(payload) != package.size or hashlib.sha256(payload).hexdigest() != package.sha256.lower():
        return BAD_DIGEST
    if package.signer not in policy.trusted_signers:
        return UNTRUSTED_SIGNER
    if not check_signature(package.signer, package.signed_message(), package.signature):
        return BAD_SIGNATURE
    if policy.require_counter_increase and package.counter <= installed_counter:
        return COUNTER_ROLLBACK
    return None


class SlotModel:
    """Two slots, one running. An installed package is a trial until `confirm`; too many boots without a confirmation roll it back."""

    def __init__(self, policy: PackagePolicy, version: str = "0.0.0", counter: int = 0) -> None:
        self.policy = policy
        self._slots: dict[str, tuple[str, int]] = {"a": (version, counter), "b": ("", -1)}
        self.active = "a"
        self._previous: str | None = None
        self._boots = 0

    @property
    def trial(self) -> bool:
        return self._previous is not None

    @property
    def running_version(self) -> str:
        return self._slots[self.active][0]

    @property
    def installed_counter(self) -> int:
        """The counter of the last confirmed version: a trial does not raise it, and a rollback does not lower it."""
        slot = self._previous if self._previous is not None else self.active
        return self._slots[slot][1]

    def install(self, package: Package) -> None:
        """Puts an already verified package in the inactive slot and starts running it as a trial."""
        if self.trial:
            raise RuntimeError("a trial is still running; confirm or roll it back first")
        inactive = "b" if self.active == "a" else "a"
        self._slots[inactive] = (package.version, package.counter)
        self._previous = self.active
        self.active = inactive
        self._boots = 0

    def boot_started(self) -> bool:
        """Counts a boot of the trial; returns True when this boot rolled the update back."""
        if not self.trial:
            return False
        self._boots += 1
        if self._boots > self.policy.max_boot_attempts:
            self.rollback()
            return True
        return False

    def confirm(self) -> None:
        self._previous = None
        self._boots = 0

    def rollback(self) -> bool:
        if self._previous is None:
            return False
        self.active, self._previous, self._boots = self._previous, None, 0
        return True
