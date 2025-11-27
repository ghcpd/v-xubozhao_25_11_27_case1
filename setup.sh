#!/bin/bash

# setup.sh - Install dependencies and prepare environment
# This script sets up a Python virtual environment and installs all upgraded dependencies

set -e  # Exit on error

echo "=========================================="
echo "  Dependency Setup Script"
echo "=========================================="
echo ""

# Check Python version
echo "[1/5] Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Found Python $python_version"

# Verify Python 3.10+
required_version="3.10"
if ! python3 -c "import sys; exit(0 if sys.version_info >= (3, 10) else 1)"; then
    echo "✗ Error: Python 3.10 or higher is required"
    echo "  Current version: $python_version"
    exit 1
fi
echo "✓ Python version compatible"
echo ""

# Create virtual environment
echo "[2/5] Creating virtual environment..."
if [ -d "venv" ]; then
    echo "⚠ Virtual environment already exists, removing..."
    rm -rf venv
fi
python3 -m venv venv
echo "✓ Virtual environment created"
echo ""

# Activate virtual environment
echo "[3/5] Activating virtual environment..."
source venv/bin/activate || . venv/Scripts/activate 2>/dev/null || {
    echo "✗ Failed to activate virtual environment"
    exit 1
}
echo "✓ Virtual environment activated"
echo ""

# Upgrade pip
echo "[4/5] Upgrading pip..."
pip install --upgrade pip setuptools wheel --quiet
echo "✓ pip upgraded to latest version"
echo ""

# Install dependencies
echo "[5/5] Installing dependencies from requirements.txt..."
echo ""
pip install -r requirements.txt

echo ""
echo "=========================================="
echo "  ✓ Setup Complete!"
echo "=========================================="
echo ""
echo "Installed packages:"
pip list --format=columns | grep -E "flask|requests|numpy|pandas|pytest|uvicorn"
echo ""
echo "To activate the environment, run:"
echo "  source venv/bin/activate    # Linux/macOS"
echo "  .\\venv\\Scripts\\activate      # Windows"
echo ""
echo "To run tests, execute:"
echo "  bash run_tests.sh"
echo ""
