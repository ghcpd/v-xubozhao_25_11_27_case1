#!/bin/bash

# setup.sh - Environment setup and dependency installation
# This script prepares the environment and installs all upgraded dependencies
# Compatible with: Linux, macOS, Windows (Git Bash / WSL)

set -e  # Exit on error

echo "=========================================="
echo "   Dependency Upgrade Setup Script"
echo "=========================================="
echo ""

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Step 1: Check Python version
print_status "Checking Python version..."
python_version=$(python --version 2>&1 | awk '{print $2}')
print_status "Found Python: $python_version"

# Check if Python 3.10+
required_version="3.10"
if ! python -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" 2>/dev/null; then
    print_warning "Python 3.10+ recommended for full compatibility"
fi

# Step 2: Create virtual environment (optional, but recommended)
print_status "Setting up Python environment..."

if [ ! -d "venv" ]; then
    print_status "Creating virtual environment..."
    python -m venv venv
    print_success "Virtual environment created"
else
    print_status "Virtual environment already exists"
fi

# Activate virtual environment
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    # Windows Git Bash
    source venv/Scripts/activate
else
    # Linux / macOS
    source venv/bin/activate
fi

print_success "Virtual environment activated"

# Step 3: Upgrade pip, setuptools, wheel
print_status "Upgrading pip, setuptools, and wheel..."
pip install --upgrade pip setuptools wheel

# Step 4: Install dependencies from requirements.txt
print_status "Installing dependencies from requirements.txt..."
echo ""

if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    print_success "All dependencies installed successfully"
else
    print_error "requirements.txt not found in current directory"
    exit 1
fi

echo ""
print_status "Running installation verification..."

# Step 5: Verify installations
print_status "Verifying package versions..."
echo ""

verify_package() {
    local package=$1
    local min_version=$2
    
    if python -c "import $package" 2>/dev/null; then
        installed_version=$(pip show $package | grep Version | awk '{print $2}')
        echo "  ✓ $package: $installed_version"
    else
        echo "  ✗ $package: NOT INSTALLED"
        return 1
    fi
}

packages=(
    "flask:3.0.0"
    "requests:2.31.0"
    "numpy:1.24.0"
    "pandas:2.0.0"
    "pytest:7.4.0"
    "uvicorn:0.24.0"
)

for pkg in "${packages[@]}"; do
    IFS=':' read -r package version <<< "$pkg"
    verify_package "$package" "$version"
done

echo ""
print_success "Environment setup complete!"
echo ""
echo "Next steps:"
echo "  1. Activate the virtual environment:"
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    echo "     source venv/Scripts/activate"
else
    echo "     source venv/bin/activate"
fi
echo ""
echo "  2. Run tests to verify functionality:"
echo "     bash run_tests.sh"
echo ""
echo "  3. Review the dependency audit report:"
echo "     cat dependency_diff.md"
echo ""

print_success "Setup completed successfully!"
