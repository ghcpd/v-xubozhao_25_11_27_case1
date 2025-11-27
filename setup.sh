#!/usr/bin/env bash
set -euo pipefail

# Create a virtual environment in .venv (if not present)
if [ ! -d ".venv" ]; then
  python -m venv .venv
fi

# Activate the virtual environment
# shellcheck disable=SC1091
source .venv/bin/activate

# Upgrade pip & install wheel
python -m pip install --upgrade pip setuptools wheel

# Install from requirements
pip install -r requirements.txt

# Print versions for verification
python -V
pip freeze | sed -n -e '1,200p'

echo "✅ Setup completed: virtual environment created and dependencies installed."
