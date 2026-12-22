# =============================================================================
# NEXUSWAVE-UPDATER - tests/test_release_registry_limits.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The signed registry of releases at its limits and in its failures, with no ssh-keygen: the verifying tool is a double, so every refusal is reached the same way on every system."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

from nexuswave_updater import release_registry as rr

COMMIT = "a" * 40
OTHER = "b" * 40
HASH = "c" * 64
OTHER_HASH = "d" * 64
KEY_LINE = "someone ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIEXAMPLE\n"


def _document(releases) -> str:
    return json.dumps({"schema_version": 1, "releases": releases})


def _item(**fields):
    base = {"project": "NEXUSWAVE-SERVER", "version": "0.8.1.7", "commit": COMMIT}
    base.update(fields)
    return base


class Verifier:
    """A double of ssh-keygen: it answers with a return code or raises, and keeps what it was called with."""

    def __init__(self, code: int = 0, error: BaseException | None = None) -> None:
        self.code = code
        self.error = error
        self.calls: list[list[str]] = []
        self.signers_text = ""
        self.stdin_bytes = b""

    def __call__(self, command, **kwargs):
        self.calls.append(list(command))
        self.signers_text = Path(command[command.index("-f") + 1]).read_text(encoding="utf-8")
        self.stdin_bytes = kwargs["stdin"].read()
        if self.error is not None:
            raise self.error
        return subprocess.CompletedProcess(command, self.code, b"", b"")


def _files(tmp_path: Path, text: str, *, signature: bool = True) -> tuple[Path, Path]:
    registry = tmp_path / "releases.json"
    registry.write_bytes(text.encode("utf-8"))
    if signature:
        (tmp_path / "releases.json.sig").write_text("signature", encoding="utf-8")
    signers = tmp_path / "signers"
    signers.write_text(KEY_LINE, encoding="utf-8")
    return registry, signers


# -- the format --------------------------------------------------------------

@pytest.mark.parametrize("fields", [
    {"board": ""},                    # an empty board
    {"board": 5},                     # a board that is not text
    {"commit": 123},                  # a commit that is not text
    {"commit": "A" * 40},             # upper case
    {"commit": "a" * 39},             # one digit short
    {"commit": "a" * 41},             # one digit too long
    {"commit": "g" * 40},             # not hex
    {"commit": None, "sha256": "C" * 64},
    {"commit": None, "sha256": "c" * 63},
    {"commit": None, "sha256": "c" * 65},
    {"commit": None, "sha256": 5},
    {"version": "1.0"},
    {"version": "1.0.0.0.0"},
    {"version": "v1.0.0"},
    {"version": "1.0.0 "},
    {"version": ""},
    {"version": 1},
    {"project": ""},
    {"project": 7},
    {"project": None},
])
def test_a_release_outside_the_format_refuses_the_whole_registry(fields):
    with pytest.raises(ValueError):
        rr.parse_registry(_document([_item(), dict(_item(project="OTHER"), **fields)]))


def test_a_release_with_neither_a_commit_nor_a_hash_is_refused():
    with pytest.raises(ValueError, match="neither a commit nor a file hash"):
        rr.parse_registry(_document([{"project": "A", "version": "1.0.0"}]))


def test_the_same_version_on_two_boards_is_not_a_duplicate_but_on_the_same_board_it_is():
    two = [_item(commit=None, sha256=HASH, board="s3"), _item(commit=None, sha256=OTHER_HASH, board="c6")]
    assert len(rr.parse_registry(_document(two))) == 2
    with pytest.raises(ValueError, match="listed twice"):
        rr.parse_registry(_document([two[0], dict(two[0], sha256=OTHER_HASH)]))
    with pytest.raises(ValueError, match="listed twice"):
        rr.parse_registry(_document([_item(commit=None, sha256=HASH), _item(commit=None, sha256=OTHER_HASH)]))   # both without a board


def test_an_empty_list_is_a_valid_registry_that_lists_nothing():
    assert rr.parse_registry(_document([])) == []
    assert rr.parse_registry(rr.render_registry([])) == []


@pytest.mark.parametrize("document", ['{"schema_version": 1, "releases": {}}', '{"schema_version": 1, "releases": null}', '{"schema_version": "1", "releases": []}',
                                      '{"schema_version": 1.5, "releases": []}', "null", '"text"', "", "   "])
def test_a_top_level_that_is_not_the_format_is_refused(document):
    with pytest.raises(ValueError):
        rr.parse_registry(document)


def test_a_registry_that_cannot_be_written_back_is_not_rendered():
    with pytest.raises(ValueError):
        rr.render_registry([rr.Release("A", "1.0.0", commit=COMMIT), rr.Release("A", "1.0.0", commit=OTHER)])
    with pytest.raises(ValueError):
        rr.render_registry([rr.Release("A", "1.0.0")])   # neither a commit nor a hash


def test_the_layout_does_not_depend_on_the_order_it_is_given():
    items = [rr.Release("B", "0.2.0", commit=COMMIT), rr.Release("A", "0.1.0", commit=OTHER), rr.Release("A", "0.1.0", board="x", sha256=HASH), rr.Release("A", "0.1.0", board="a", sha256=OTHER_HASH)]
    assert rr.render_registry(items) == rr.render_registry(list(reversed(items)))


# -- what the check hands to the verifying tool ------------------------------

def test_the_registry_is_verified_in_its_own_namespace_and_with_keys_limited_to_it(tmp_path: Path):
    text = _document([_item()])
    registry, signers = _files(tmp_path, text)
    signers.write_text('someone namespaces="git" ssh-ed25519 AAAAEXAMPLE\n', encoding="utf-8")
    verifier = Verifier()
    assert rr.registry_refusal(registry, "NEXUSWAVE-SERVER", "0.8.1.7", COMMIT, signers=signers, runner=verifier) is None
    command = verifier.calls[0]
    assert command[:3] == ["ssh-keygen", "-Y", "verify"]
    assert command[command.index("-n") + 1] == rr.NAMESPACE
    assert command[command.index("-I") + 1] == rr.IDENTITY
    assert command[command.index("-s") + 1] == str(tmp_path / "releases.json.sig")
    assert 'namespaces="nexuswave-releases"' in verifier.signers_text and 'namespaces="git"' not in verifier.signers_text
    assert verifier.stdin_bytes == text.encode("utf-8")
    assert signers.read_text(encoding="utf-8").count("git") == 1      # the file of the user is not changed


# -- every way to say no -----------------------------------------------------

def test_a_registry_that_does_not_exist_or_has_no_signature_is_refused_before_the_tool_runs(tmp_path: Path):
    verifier = Verifier()
    missing = tmp_path / "none.json"
    signers = tmp_path / "signers"
    signers.write_text(KEY_LINE, encoding="utf-8")
    assert "does not exist" in (rr.registry_refusal(missing, "A", None, COMMIT, signers=signers, runner=verifier) or "")
    registry, signers = _files(tmp_path, _document([_item()]), signature=False)
    assert "no signature" in (rr.file_refusal(registry, "A", "1.0.0", None, HASH, signers=signers, runner=verifier) or "")
    assert verifier.calls == []


def test_a_directory_in_place_of_the_registry_is_refused(tmp_path: Path):
    folder = tmp_path / "releases.json"
    folder.mkdir()
    signers = tmp_path / "signers"
    signers.write_text(KEY_LINE, encoding="utf-8")
    assert "does not exist" in (rr.registry_refusal(folder, "A", None, COMMIT, signers=signers, runner=Verifier()) or "")


@pytest.mark.parametrize("code", [1, 255, -1])
def test_a_verifier_that_says_no_refuses(tmp_path: Path, code: int):
    registry, signers = _files(tmp_path, _document([_item()]))
    refusal = rr.registry_refusal(registry, "NEXUSWAVE-SERVER", None, COMMIT, signers=signers, runner=Verifier(code))
    assert refusal == "the release registry is not signed by a trusted key"


@pytest.mark.parametrize("error", [OSError("no such program"), PermissionError("denied"), subprocess.TimeoutExpired("ssh-keygen", 60)])
def test_a_verifier_that_cannot_run_or_hangs_refuses(tmp_path: Path, error: BaseException):
    registry, signers = _files(tmp_path, _document([_item()]))
    refusal = rr.registry_refusal(registry, "NEXUSWAVE-SERVER", None, COMMIT, signers=signers, runner=Verifier(error=error))
    assert refusal is not None and refusal.startswith("the release registry could not be verified")


def test_a_signers_file_that_cannot_be_read_refuses(tmp_path: Path):
    registry, _ = _files(tmp_path, _document([_item()]))
    refusal = rr.registry_refusal(registry, "NEXUSWAVE-SERVER", None, COMMIT, signers=tmp_path / "missing", runner=Verifier())
    assert refusal is not None and refusal.startswith("the release registry could not be verified")


def test_a_signed_registry_that_cannot_be_read_as_a_registry_refuses(tmp_path: Path):
    for content in (b"{not json", b'{"schema_version": 2, "releases": []}', b"\xff\xfe\x00bad bytes"):
        registry, signers = _files(tmp_path, "")
        registry.write_bytes(content)
        refusal = rr.registry_refusal(registry, "NEXUSWAVE-SERVER", None, COMMIT, signers=signers, runner=Verifier())
        assert refusal is not None and refusal.startswith("the release registry cannot be read")
        refusal = rr.file_refusal(registry, "NEXUSWAVE-SERVER", "0.8.1.7", None, HASH, signers=signers, runner=Verifier())
        assert refusal is not None and refusal.startswith("the release registry cannot be read")


def test_without_a_usable_signers_file_nothing_is_accepted(tmp_path: Path, monkeypatch):
    registry, _ = _files(tmp_path, _document([_item()]))
    verifier = Verifier()
    monkeypatch.setattr(rr, "signers_file_for_tags", lambda policy: (None, "the pinned keys are not in the signers file"))
    assert rr.registry_refusal(registry, "NEXUSWAVE-SERVER", None, COMMIT, runner=verifier) == "the pinned keys are not in the signers file"
    assert rr.file_refusal(registry, "NEXUSWAVE-SERVER", "0.8.1.7", None, HASH, runner=verifier) == "the pinned keys are not in the signers file"
    monkeypatch.setattr(rr, "signers_file_for_tags", lambda policy: (None, None))
    assert rr.registry_refusal(registry, "NEXUSWAVE-SERVER", None, COMMIT, runner=verifier) == "no usable allowed signers file"
    assert rr.file_refusal(registry, "NEXUSWAVE-SERVER", "0.8.1.7", None, HASH, runner=verifier) == "no usable allowed signers file"
    assert verifier.calls == []


# -- what is listed ----------------------------------------------------------

def test_a_commit_is_accepted_only_for_the_project_and_the_version_that_list_it(tmp_path: Path):
    registry, signers = _files(tmp_path, _document([_item(), _item(project="NEXUSWAVE-STUDIO", version="0.3.0", commit=OTHER)]))
    check = lambda project, version, commit: rr.registry_refusal(registry, project, version, commit, signers=signers, runner=Verifier())  # noqa: E731
    assert check("NEXUSWAVE-SERVER", "0.8.1.7", COMMIT) is None
    assert check("NEXUSWAVE-SERVER", None, COMMIT) is None                       # no version asked: any version of that commit
    assert "another version" in (check("NEXUSWAVE-SERVER", "0.8.1.8", COMMIT) or "")
    assert "does not list this commit" in (check("NEXUSWAVE-SERVER", "0.8.1.7", OTHER) or "")   # the commit of another project is not good here
    assert "does not list NEXUSWAVE-NODE-RDS" in (check("NEXUSWAVE-NODE-RDS", None, COMMIT) or "")
    assert "does not list this commit" in (check("NEXUSWAVE-SERVER", None, COMMIT[:-1] + "b") or "")   # one digit off
    assert "does not list this commit" in (check("NEXUSWAVE-SERVER", None, "") or "")
    assert "does not list this commit" in (check("NEXUSWAVE-SERVER", None, COMMIT.upper()) or "")      # commits are compared as written


def test_a_project_known_only_by_the_hash_of_a_file_has_no_commit_to_accept(tmp_path: Path):
    registry, signers = _files(tmp_path, _document([_item(project="NEXUSWAVE-NODE-RDS", version="0.8.1.0", commit=None, sha256=HASH, board="module")]))
    refusal = rr.registry_refusal(registry, "NEXUSWAVE-NODE-RDS", None, COMMIT, signers=signers, runner=Verifier())
    assert refusal == "the signed release registry does not list NEXUSWAVE-NODE-RDS"


def test_a_file_is_accepted_only_with_the_same_project_version_board_and_hash(tmp_path: Path):
    registry, signers = _files(tmp_path, _document([_item(project="NEXUSWAVE-NODE-RDS", version="0.8.1.0", commit=None, sha256=HASH, board="module"),
                                                    _item(project="NEXUSWAVE-NODE-RDS", version="0.8.1.0", commit=None, sha256=OTHER_HASH)]))
    check = lambda project, version, board, sha: rr.file_refusal(registry, project, version, board, sha, signers=signers, runner=Verifier())  # noqa: E731
    assert check("NEXUSWAVE-NODE-RDS", "0.8.1.0", "module", HASH) is None
    assert check("NEXUSWAVE-NODE-RDS", "0.8.1.0", "module", HASH.upper()) is None   # the hash is compared in lower case
    assert check("NEXUSWAVE-NODE-RDS", "0.8.1.0", None, OTHER_HASH) is None         # the file without a board
    for refused in (check("NEXUSWAVE-NODE-RDS", "0.8.1.0", "module", OTHER_HASH),   # the hash of the other file
                    check("NEXUSWAVE-NODE-RDS", "0.8.1.0", None, HASH),              # a board that the registry does not give
                    check("NEXUSWAVE-NODE-RDS", "0.8.1.0", "other", HASH),
                    check("NEXUSWAVE-NODE-RDS", "0.8.1.1", "module", HASH),
                    check("NEXUSWAVE-NODE-TX", "0.8.1.0", "module", HASH),
                    check("NEXUSWAVE-NODE-RDS", "0.8.1.0", "module", ""),
                    check("NEXUSWAVE-NODE-RDS", "0.8.1.0", "module", HASH[:-1])):
        assert refused is not None and refused.startswith("the signed release registry does not list this file of ")


def test_a_registry_that_lists_only_a_commit_does_not_accept_a_file(tmp_path: Path):
    registry, signers = _files(tmp_path, _document([_item()]))
    assert rr.file_refusal(registry, "NEXUSWAVE-SERVER", "0.8.1.7", None, COMMIT, signers=signers, runner=Verifier()) is not None
    assert rr.file_refusal(registry, "NEXUSWAVE-SERVER", "0.8.1.7", None, "", signers=signers, runner=Verifier()) is not None


def test_the_command_to_sign_names_the_namespace_and_never_reads_the_key(tmp_path: Path):
    command = rr.sign_command(tmp_path / "releases.json", tmp_path / "key")
    assert command == ["ssh-keygen", "-Y", "sign", "-f", str(tmp_path / "key"), "-n", rr.NAMESPACE, str(tmp_path / "releases.json")]
    assert not (tmp_path / "key").exists()


@pytest.mark.parametrize("version", ["true", "false", "1.0", "[1]", "{}", "null"])
def test_a_schema_version_that_is_not_the_integer_one_is_refused(version):
    with pytest.raises(ValueError):
        rr.parse_registry('{"schema_version": ' + version + ', "releases": []}')


@pytest.mark.parametrize("value", ["NaN", "Infinity", "-Infinity"])
def test_a_non_finite_number_in_a_release_is_refused(value):
    with pytest.raises(ValueError):
        rr.parse_registry('{"schema_version": 1, "releases": [{"project": "A", "version": ' + value + ', "commit": "' + COMMIT + '"}]}')


@pytest.mark.parametrize("version", ["1.0.0\n", "1.0.0 ", " 1.0.0", "\u0661.0.0", "1.0.\u0662", "1..0"])
def test_a_version_must_match_the_whole_text(version):
    with pytest.raises(ValueError):
        rr.parse_registry(_document([_item(version=version)]))


def test_the_whole_registry_is_refused_when_one_release_is_bad():
    with pytest.raises(ValueError):
        rr.parse_registry(_document([_item(), _item(version="0.8.1.8", commit="short")]))
