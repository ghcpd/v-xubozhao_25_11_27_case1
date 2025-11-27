#!/bin/bash

# run_tests.sh - Execute tests and print result summary
# This script runs pytest with coverage and formatting options

set -e  # Exit on error

echo "=========================================="
echo "  Test Execution Script"
echo "=========================================="
echo ""

# Check if virtual environment is activated
if [ -z "$VIRTUAL_ENV" ]; then
    echo "[INFO] Virtual environment not activated, attempting to activate..."
    if [ -d "venv" ]; then
        source venv/bin/activate || . venv/Scripts/activate 2>/dev/null || {
            echo "✗ Failed to activate virtual environment"
            echo "  Please run: source venv/bin/activate"
            exit 1
        }
        echo "✓ Virtual environment activated"
    else
        echo "✗ Virtual environment not found"
        echo "  Please run: bash setup.sh"
        exit 1
    fi
fi
echo ""

# Verify pytest is installed
if ! python -m pytest --version > /dev/null 2>&1; then
    echo "✗ pytest not found"
    echo "  Please run: bash setup.sh"
    exit 1
fi

# Run tests
echo "Running pytest..."
echo "------------------------------------------"
echo ""

# Run pytest with verbose output and capture results
python -m pytest tests/ -v --tb=short --color=yes

# Capture exit code
test_exit_code=$?

echo ""
echo "=========================================="
if [ $test_exit_code -eq 0 ]; then
    echo "  ✓ ALL TESTS PASSED"
else
    echo "  ✗ TESTS FAILED"
fi
echo "=========================================="
echo ""

# Summary
echo "Test Summary:"
python -m pytest tests/ --collect-only -q | tail -n 1

echo ""
echo "Environment Info:"
echo "  Python: $(python --version)"
echo "  pytest: $(python -m pytest --version)"
echo "  Working Directory: $(pwd)"
echo ""

exit $test_exit_code
