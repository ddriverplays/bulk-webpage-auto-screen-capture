#!/bin/bash

# Webpage Auto Screen Capture - Installation Script
# This script sets up the Python environment and installs all dependencies

set -e  # Exit on error

echo "=========================================="
echo "Webpage Auto Screen Capture - Installer"
echo "=========================================="
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
echo "✓ Found Python $PYTHON_VERSION"

# Create virtual environment
echo ""
echo "Creating virtual environment..."
if [ -d "venv" ]; then
    echo "  Virtual environment already exists, skipping..."
else
    python3 -m venv venv
    echo "  ✓ Virtual environment created"
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate
echo "  ✓ Virtual environment activated"

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
echo "  ✓ pip upgraded"

# Install Python dependencies
echo ""
echo "Installing Python dependencies..."
pip install -r requirements.txt
echo "  ✓ Python dependencies installed"

# Install Playwright browsers
echo ""
echo "Installing Playwright browsers (this may take a few minutes)..."
playwright install chromium
echo "  ✓ Playwright Chromium browser installed"

# Make the main script executable
echo ""
echo "Making script executable..."
chmod +x screenshot_capture.py
echo "  ✓ screenshot_capture.py is now executable"

# Create screenshots directory
echo ""
echo "Creating output directory..."
mkdir -p screenshots
echo "  ✓ screenshots/ directory created"

echo ""
echo "=========================================="
echo "Installation Complete!"
echo "=========================================="
echo ""
echo "To use the tool:"
echo "  1. Activate the virtual environment:"
echo "     source venv/bin/activate"
echo ""
echo "  2. Run the script:"
echo "     python screenshot_capture.py sample_urls.txt"
echo ""
echo "  3. For more options:"
echo "     python screenshot_capture.py --help"
echo ""
echo "See README.md for detailed usage instructions."
echo ""
