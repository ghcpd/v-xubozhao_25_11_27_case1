#!/usr/bin/env bash
set -euo pipefail

# Run tests using pytest. Exits with non-zero code when tests fail.
# Usage: ./run_tests.sh

if [ -f ".venv/bin/activate" ]; then
  # shellcheck source=/dev/null
  source .venv/bin/activate
else
  echo "Virtualenv not activated. Attempting to create and install dependencies..."
  python -m venv .venv
  # shellcheck source=/dev/null
  source .venv/bin/activate
  python -m pip install --upgrade pip
  python -m pip install -r requirements.txt
fi

pytest -q tests || {
  echo "Some tests failed" >&2
  exit 1
}

echo "All tests passed" 
