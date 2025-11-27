# Dependency Upgrade Report

## Summary
- Target runtime: **Python 3.10+**
- All packages upgraded to latest stable releases (as of 2025-11) with known Python 3.10 compatibility.
- Major-version jumps: **Flask**, **NumPy**, **pandas**, **pytest**, **uvicorn**. Review release notes before adopting in production.

## Before → After

| Package   | Before   | After    | Notes |
|-----------|----------|----------|-------|
| flask     | 2.0.1    | 3.0.3    | Major upgrade; Flask 3.x drops Python <3.8, removes many deprecated APIs. Addresses security issues via newer Werkzeug/Jinja2. |
| requests  | 2.25.0   | 2.32.3   | Minor upgrades; fixes CVEs in transitive deps (urllib3, charset-normalizer). |
| numpy     | 1.19.5   | 2.1.2    | Major upgrade; 1.19.x is EOL and incompatible with Python 3.10. NumPy 2.x removes deprecated aliases; adjust code if using `np.matrix`, `np.bool`, etc. |
| pandas    | 1.2.3    | 2.2.3    | Major upgrade; supports NumPy 2.x. Deprecated APIs removed (`.ix`, `.panel`, etc. long gone). Verify custom extension types. |
| pytest    | 6.2.2    | 8.3.3    | Major upgrade; requires Python ≥3.8. Some plugins may need updates. |
| uvicorn   | 0.13.4   | 0.30.1   | Minor/medium bump; improved HTTP/2, lifespan handling, logging. Requires Python ≥3.8. |

## Compatibility & Risk Notes
- **Python 3.10+**: Old NumPy/Pandas versions do not support 3.10; upgrades are mandatory for compatibility.
- **Deprecated aliases**: NumPy 2.x removes deprecated aliases (`np.bool`, `np.int`, etc.). Replace with built-ins or `np.bool_`, `np.int64` as appropriate.
- **Flask 3.x**: Removes deprecated helpers (`flask.ext.*`, some CLI behaviors). Verify blueprints, extensions, and custom JSON handling.
- **Pytest 8.x**: Tightens warnings-as-errors behavior for some plugins; ensure third-party plugins are up to date.

## Security Highlights (non-exhaustive)
- **requests 2.25.0** transitively pulls older **urllib3** with known vulnerabilities (e.g., request smuggling, header injection). Upgrading to 2.32.3 mitigates.
- **Werkzeug/Jinja2** versions bundled with **Flask 2.0.1** have security advisories addressed in newer releases.

## Migration Tips
- Run your test suite after upgrading; pay attention to deprecation warnings.
- If you relied on removed NumPy/Pandas APIs, refactor incrementally and consult official migration guides (NumPy 2.0, Pandas 2.0/2.1/2.2, Flask 3.0).
- Pin plugin versions for **pytest** and Flask extensions to versions compatible with the upgraded stack.
