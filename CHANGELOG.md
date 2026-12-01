# Changelog
All notable changes to this project will be documented in this file.

## [Unreleased]

## [0.2.3] - 2026-11-30 (fork: jaguirre/zreion)

### Fixed
- Build with current setuptools: removed PyScaffold and `pkg_resources` from
  `setup.py`, `setup.cfg` and `__init__.py` (version now from `importlib.metadata`).
- Compile with Cython 3: added the `cpow=True` directive to `zreion.pyx`, which keeps
  the C power-operator semantics of Cython 0.29.
- Declared the version statically, so the sdist no longer reports 0.0.0.
- Compile with `-std=gnu99` on Linux, so older gcc (C89 by default) can build the
  C99 code that Cython 3 generates.

## [0.2.2] - 2022-07-29

### Fixed
- Fixed PyPI upload yet again.

## [0.2.1] - 2022-07-29

### Fixed
- Fixed GitHub action for PyPI upload.

## [0.2.0] - 2022-07-29

### Added
- Allow users to specify `b0` parameter in scale-dependent bias term.

## [0.1.0] - 2020-01-25

Initial release
