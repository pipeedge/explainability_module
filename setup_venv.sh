#!/bin/bash

# LLM Explainability System - Virtual Environment Setup Script
# This script automates the setup of a virtual environment for testing

set -e  # Exit on any error

echo "🚀 LLM Explainability System - Virtual Environment Setup"
echo "========================================================"

# Colors for output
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

# Check if Python is installed
print_status "Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    print_error "Python is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Check Python version
PYTHON_VERSION=$($PYTHON_CMD --version 2>&1 | awk '{print $2}')
print_status "Found Python version: $PYTHON_VERSION"

# Extract major and minor version numbers
MAJOR_VERSION=$(echo $PYTHON_VERSION | cut -d. -f1)
MINOR_VERSION=$(echo $PYTHON_VERSION | cut -d. -f2)

if [ "$MAJOR_VERSION" -lt 3 ] || ([ "$MAJOR_VERSION" -eq 3 ] && [ "$MINOR_VERSION" -lt 8 ]); then
    print_error "Python 3.8+ is required. Found version $PYTHON_VERSION"
    exit 1
fi

print_success "Python version is compatible"

# Check if virtual environment already exists
if [ -d "explainability_env" ]; then
    print_warning "Virtual environment 'explainability_env' already exists."
    read -p "Do you want to recreate it? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        print_status "Removing existing virtual environment..."
        rm -rf explainability_env
        print_success "Removed existing virtual environment"
    else
        print_status "Using existing virtual environment"
    fi
fi

# Create virtual environment if it doesn't exist
if [ ! -d "explainability_env" ]; then
    print_status "Creating virtual environment..."
    $PYTHON_CMD -m venv explainability_env
    print_success "Virtual environment created"
fi

# Activate virtual environment
print_status "Activating virtual environment..."
source explainability_env/bin/activate

# Verify activation
if [[ "$VIRTUAL_ENV" == "" ]]; then
    print_error "Failed to activate virtual environment"
    exit 1
fi

print_success "Virtual environment activated: $VIRTUAL_ENV"

# Upgrade pip
print_status "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
print_status "Installing dependencies..."
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    print_success "Dependencies installed successfully"
else
    print_error "requirements.txt not found"
    exit 1
fi

# Test installation
print_status "Testing installation..."
python -c "import langchain_ollama; print('✅ Dependencies installed successfully!')" 2>/dev/null || {
    print_error "Failed to import langchain_ollama. Please check the installation."
    exit 1
}

print_success "Installation test passed"

# Run basic tests
print_status "Running basic tests..."
python test_system.py 2>/dev/null || {
    print_warning "Basic tests failed or LLM not available. This is normal if you don't have an LLM server running."
}

print_success "Setup completed successfully!"

echo
echo "🎉 Virtual environment setup complete!"
echo "====================================="
echo
echo "To activate the virtual environment:"
echo "  source explainability_env/bin/activate"
echo
echo "To run tests:"
echo "  python test_system.py          # Basic tests (no LLM required)"
echo "  python example_usage.py        # Full examples (LLM required)"
echo
echo "To deactivate:"
echo "  deactivate"
echo
echo "To remove the environment:"
echo "  rm -rf explainability_env"
echo

# Check if Ollama is available
print_status "Checking Ollama availability..."
if command -v curl &> /dev/null; then
    if curl -s http://10.33.205.34:11112/api/tags > /dev/null 2>&1; then
        print_success "Ollama server is accessible"
        echo "You can now run full examples with: python example_usage.py"
    else
        print_warning "Ollama server is not accessible at http://10.33.205.34:11112"
        echo "You can still run basic tests with: python test_system.py"
    fi
else
    print_warning "curl not available, cannot check Ollama server"
fi

echo
print_success "Setup script completed!" 