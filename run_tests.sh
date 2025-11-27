#!/usr/bin/env bash
# run_tests.sh — Activate venv and run pytest
set -euo pipefail

VENV_DIR=${VENV_DIR:-venv}

if [ -f "$VENV_DIR/bin/activate" ]; then
  source "$VENV_DIR/bin/activate"
elif [ -f "$VENV_DIR/Scripts/activate" ]; then
  # Windows (Git Bash / MSYS) variant
  source "$VENV_DIR/Scripts/activate"
else
  echo "No virtualenv found in $VENV_DIR. Run setup.sh first."
  exit 1
fi

pytest -q --disable-warnings --maxfail=1

RC=$?
if [ $RC -eq 0 ]; then
  echo "✅ Tests passed"
else
  echo "❌ Some tests failed (exit code $RC)"
fi
exit $RC
