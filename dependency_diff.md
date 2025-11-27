# Dependency Upgrade Report

This document summarizes the audit and recommended upgrades for the project's dependencies.

| Package | Before | After | Notes |
|---|---:|---:|---|
| Flask | 2.0.1 | 3.1.2 | Major version upgrade. Flask 3.x aligns with newer Werkzeug and improved async/ASGI behavior; may require code changes if relying on internal API or extensions incompatible with Flask 3.x. Test app endpoints after upgrade. |
| requests | 2.25.0 | 2.32.5 | Safe upgrade. Requests 2.32.5 remains stable and compatible with Python 3.10+. No breaking API changes expected for typical usage. |
| numpy | 1.19.5 | 2.3.5 | Major version upgrade. NumPy 2.x removes many legacy behaviors and deprecations; code relying on specific dtypes or broadcasting edge-cases may need review. Ensure native extensions or binary wheels are available for target platforms. |
| pandas | 1.2.3 | 2.3.3 | Major version upgrade; pandas 2.x has breaking changes (e.g., dtype handling, deprecations removed). Review dtype conversions, .to_numpy behavior, and any internal use of extension dtypes. |
| pytest | 6.2.2 | 9.0.1 | Major upgrade in pytest; some plugins or tests may require updates due to API changes and new default behavior. Test discovery remains consistent for simple tests. |
| uvicorn | 0.13.4 | 0.38.0 | Safe upgrade. Release contains many improvements (async, extra features). Confirm flags and optional extras (uvloop/httptools) if used in deployment. |

## Security & Compatibility Notes
- The old versions are outdated and have limited support; upgrades are recommended to address potential security vulnerabilities, many of which are fixed in later releases.
- Major-version upgrades for Flask, NumPy, and pandas may introduce breaking changes. If you maintain code using internal APIs or rely on specific downstream behavior, perform a stepwise approach and run tests.
- For Python 3.10+ compatibility: these target versions support Python 3.10 or later. Some older pins (1.19.5/pandas 1.2.3) may not fully support newer Python features and platform wheels (especially NumPy on macOS/Windows). Upgrading ensures official support and pre-built wheels.

## Recommendations
1. Run the test suite after upgrading and inspect failures. Consider using a single package upgrade at a time to isolate breakages (e.g., first upgrade requests and pytest, then numpy/pandas, then flask).
2. If your codebase heavily depends on pandas/Numpy internals, audit dtype usages and test all data processing pipelines end to end.
3. For Flask 3.x, check extension compatibility (Flask extensions sometimes require updates for 3.x) and update WSGI app/server settings if switching to ASGI/async.
4. Preserve pinning in `requirements.txt` to avoid drifting versions that could cause accidental breakage; use the versions above as stable targets.

***

This upgrade minimizes security exposure and aligns the project with supported package releases as of Nov 2025.
