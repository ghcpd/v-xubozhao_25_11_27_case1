# Dependency Upgrade Report — Before → After

This document shows the recommended safe upgrades for `old_requirements.txt` and explains the rationale behind each change.

| Package | Old Version | New Version | Notes (why changed) |
|---|---:|---:|---|
| flask | 2.0.1 | 2.3.3 | Upgraded to latest 2.x release to keep API stable and pick up security fixes; avoid jumping to Flask 3.x which is a breaking change. |
| requests | 2.25.0 | 2.32.5 | Latest stable 2.x release; includes security and TLS updates. |
| numpy | 1.19.5 | 1.25.5 | 1.19.5 is incompatible with Python 3.10+; 1.25.x is a stable, well-tested version that keeps code compatible and avoids 2.x breakage. |
| pandas | 1.2.3 | 1.5.3 | 1.2.3 is too old and may not support Python 3.10; 1.5.x is a conservative, stable upgrade (avoids 2.x breaking changes). |
| pytest | 6.2.2 | 9.0.1 | Major updates to pytest are mostly backwards compatible for basic test patterns; 9.0.1 supports Python 3.10+. |
| uvicorn | 0.13.4 | 0.38.0 | Updated to latest minor release with bug fixes and performance improvements; compatible with Python 3.10+.

## Compatibility / Security Notes
- Numpy 1.19.5: Released in 2020, wheel support and binary builds may not be available for Python 3.10+ and newer CPython ABIs, so upgrading is necessary.
- Pandas 1.2.3: Tied to older Numpy; newer pandas needs newer numpy. Choosing pandas 1.5.3 (instead of pandas 2.x) reduces break risk.
- Flask: Flask 3.x has breaking changes; we recommend staying on 2.3.3 to avoid API changes for this project.
- request/pytest/uvicorn: Upgrading to latest patch/minor releases fixes bugs and security patches.

## Major-version upgrades/Notes (possible breakage)
- numpy: Upgrading from 1.19.5 to 1.25.5 is backwards-compatible for most array operations, but there are deprecations and behaviour changes (fast path and dtype changes). Test thoroughly if the project relies on internal behaviour.
- pandas: Staying within 1.x avoids the big 2.0 migration pain (2.0 removes some deprecated APIs). If you want to go to pandas 2.x, expect code migrations.

## Recommended path
1. Ensure Python 3.10+ (3.10, 3.11 or 3.12) is used.
2. Create a new virtual environment (see `setup.sh`).
3. Install updated requirements (this locks to safer versions).
4. Run `pytest` and ensure the test suite passes; fix any deprecation issues or dtype changes.

---

If you want me to move specific packages to the latest major versions (e.g., Flask 3.x or Pandas 2.x), I can produce a separate compatibility/migration plan and run a small migration test, or create a branch that follows those breaking upgrades.
