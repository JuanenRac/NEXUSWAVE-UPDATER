# Changelog

## [Unreleased]

- The screen repository is now NEXUSWAVE-HMI.

## [0.0.5] - The network screen joins the node profile

- Project manifest: maturity `functional` and evidence `simulator`, shown by the README files and the banner. Tried with automated tests and simulation, not on real hardware.
- Nodes profile: added NEXUSWAVE-HMI-NETWORK, the networked 10.1 inch panel.
- Shared project tool: `ctest` runs with `--no-tests=error`, so a test build that registers no test fails instead of passing.
- The changelog is no longer merged with `merge=union`, which left entries repeated or in the wrong section.

## [0.0.4] - A damaged lock file no longer stops the updater

- A damaged lock file of a workspace, or a step limit in the settings too large to count with, no longer ends the updater with a traceback.
- More tests: damaged lock files and step limits.
- CI: a push starts the workflows only on `main`, so a pull request is no longer checked twice.

## [0.0.3] - Clearer window and terminal views

- CodeQL workflow: newer pinned version of the CodeQL action.
- README (eight languages): the quick facts give the number of automated tests. The list of repositories includes NEXUSWAVE-IOS.

### Changed

- The project manifest, the package description and the texts (eight languages) describe what the updater does today in place of calling it a skeleton.
- README screenshots of the window taken again with the current versions.
- On Linux the window and the terminal menu show every project at first, as on the other systems, not only the server ones.

### Fixed

- The window: the filter box shows the filter that is applied (on Linux it said all the projects while listing only the server ones), and the profile box keeps the active profile.
- The window: in a narrower window the list keeps the names of the projects and its headers no longer run into each other; the less needed columns are left out and the minimum width is 1280.
- `status`: long role and stack texts are cut with `...`, so the table stays lined up.

- Screenshots in the eight READMEs, taken from the running software (`docs/screenshots/`); the captions say where the data comes from. The `Screenshots` workflow of NEXUSWAVE-DOCS takes them again.

### Added

- The certificate of the release key is now included for the phone and watch apps (`NEXUSWAVE-ANDROID` and `NEXUSWAVE-WATCH-ANDROID`), so `android --apply` installs their published APK only when it is signed with it, without `--cert-sha256` or `--allow-unpinned` (`apksigner` of the Android build-tools is needed).

## [0.0.2] - First release

- The README (eight languages) and `docs/` no longer say that no release key is shipped or that no repository of the family has a release: the public key of the ecosystem is in `data/allowed_signers` and pinned, and the release channel installs only what is signed with it.
- The public release key of the ecosystem is shipped in `data/allowed_signers` and its fingerprint is pinned in `signature.py`, so the release channel can verify signed tags and the signed release registry. No release exists yet.

- Manual build workflow (`.github/workflows/package-build.yml`): the Python wheel, with `SHA256SUMS`, a build manifest and a build-provenance attestation. It signs and publishes nothing.

- README (eight languages) and `docs/`: state the model of signed node packages, document the `android` command and list every command in the usage text, and say where the update profiles come from. The repository structure figure lists the folders the repository has now.
### Fixed

- **The `min_common` reader only accepts ASCII digits:** the shared `common_gate.py` matched versions with `\d`, which also takes Arabic-Indic and fullwidth digits, so a `min_common` written with them was read as a version. It now uses `[0-9]` and ends with `\Z`; the same change is in every copy of the file and the digest in the tests is updated. Test in `tests/test_common_gate.py`.

### Added

- Tests of the signed release registry at its limits and in its failures, with a double of the verifying tool so they run the same everywhere (`tests/test_release_registry_limits.py`): every shape of a release that the format refuses, the same version on two boards, an unreadable or damaged registry, a verifier that fails, hangs or cannot run, a missing signers file, and what is accepted only for the exact project, version, commit, board and hash.

- Tests of the project manifest and of version text at their edges (`tests/test_manifest_edges.py`): texts that are not an object, a byte-order mark, a final new line, versions with spaces, signs, a new line or a wrong number of parts, values that are not texts, empty or repeated lists, the exact words of maturity, ecosystem and schema, names in `requires`, and how a version is read from text when the pattern does not match.

### Fixed

- The signed release registry no longer accepts `schema_version: true` as version 1: the schema version must be the integer 1. More limit tests of the registry: non-integer schema versions, numbers that are not finite, versions that must match as a whole and in ASCII digits only and one bad release refusing the whole file.

- A step time limit of `NaN` or `Infinity` in a hand-edited settings file (`git_timeout_s`, `build_timeout_s`) no longer reaches the wait of the child process: a number that is not finite leaves the default, like any other value that is not a time. Tests of the limits at their edges (fractions, zero, an empty command).

- A project manifest no longer accepts a version (or a `min_common`) written with digits of another script, such as full-width or Arabic-Indic digits: only the ASCII digits 0-9 make a version.
- Model of the signed update package check and of rollback (`package_model.py`): a package is refused when it is malformed, too large, its digest does not match, its signer is not trusted, its signature fails, or its counter does not go up; an installed package runs as a trial in the inactive slot and is rolled back if it is not confirmed within the allowed number of boots. The bytes and the signature check are passed in, so nothing is read from a device or a network. The limits and the list of trusted signers (empty until a release key exists) are read from `data/package_policy.json`, which refuses unknown settings; with host tests.

- A version text with a sign, spaces, a final line break, underscores or digits of another script (`-1.2.3`, `1_0.2.3`) was read as a version; only plain numbers separated by dots are now.

- The release tags and the version of a tool took digits of other scripts (full-width, Arabic-Indic) as numbers; they now read ASCII digits only.

- An answer about the newest release of the phone app with a list of files that is not a list (or with entries that are not objects) ended the `android` command with an unhandled error; it is now refused with a message, and entries that are not objects are skipped. Tests of each case.

### Security

- **The phone app is installed only when its signer is trusted:** `android --apply` now needs the certificate of the project (the file of trusted signers, or `--cert-sha256`); no certificate is included yet, so it has to be given, and `--allow-unpinned` is the explicit way to install without that check.
- Downloads of the APK and of its release accept only https addresses of GitHub, redirects included, and the file is saved under a fixed name.

### Changed

- The banner has the same composition as in the sister ecosystem: the emblem on the left, the name, the group and the technologies.
- The name and e-mail of the author are now in the file headers and in an author section of the README in the eight languages.
- The manifest of this repository states `evidence` and `hardware_bound`.
- The shared validator requires `evidence` and `hardware_bound` in the project manifest.
- The workflows use the newer pinned versions of the actions they call.
- Development tools: ruff 0.17.7 and mypy 2.4.1.
- The test of a hanging step no longer fails when the ended process disappears while it is being read.

## [0.0.1]

### Added

- Repository skeleton: the manifest-driven discovery, version comparison, signature and SHA-256 checks, staged install and update with backups and rollback,
  command line and windows in eight languages.
- No release key is configured, so the release channel installs nothing.
