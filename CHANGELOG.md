# Changelog

## [Unreleased]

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
