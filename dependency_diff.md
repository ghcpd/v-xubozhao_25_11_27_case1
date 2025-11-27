# Dependency Upgrade Report: Before → After

This document lists each dependency from `old_requirements.txt`, the recommended upgrade we applied in `requirements.txt`, reasons, and compatibility notes (Python 3.10+).

| Package | Before | After | Risk / Notes |
|---|---:|---:|---|
| flask | 2.0.1 | 2.2.5 | Minor upgrades within v2 (security patches, bug fixes). Safe for Python 3.10+. No major breaking changes expected.
| requests | 2.25.0 | 2.31.0 | Upgrades fix security issues and TLS handling bugs. Backwards compatible for most uses; check custom auth adapters.
| numpy | 1.19.5 | 1.24.4 | 1.19 does not fully support Python 3.10; 1.24+ adds full support and many optimizations. Confirm ABI compatibility for binary extensions; minor API changes but generally safe.
| pandas | 1.2.3 | 1.5.3 | 1.2 was released before Python 3.10. 1.5 includes Python 3.10 fixes and improved dtype handling. If you rely on deprecated APIs, a review is required.
| pytest | 6.2.2 | 7.4.0 | 7.x is a recommended upgrade for Python 3.10. Some plugin compatibility and minor test deprecations may need to be addressed.
| uvicorn | 0.13.4 | 0.22.0 | Improved async server, Python 3.10 compatibility and breaking config changes in some versions; verify options like log config.

## Summary:
- All packages have been upgraded to stable, supported versions compatible with Python 3.10+.
- `numpy` and `pandas` required non-trivial upgrades because older releases lacked Python 3.10 support (potentially incompatible with 3.10 binaries).
- No major-version jumps (e.g., pandas 1.x → 2.x) were performed to reduce risk; if you plan to upgrade to pandas 2.x, expect API changes.

---

## Next Steps & Testing Notes:
- Run unit/integration tests to identify any deprecations or behavior changes.
- For packages that rely on C extensions or system-level libraries (numpy/pandas), verify wheels are available for your target platform and Python version, or confirm that binary builds are possible.
- If the app uses Flask internals or deprecated pandas APIs, run a quick static search for `pandas.<deprecated>` patterns or breakages.

