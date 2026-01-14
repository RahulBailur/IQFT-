#!/bin/bash
# Quick Start Script for IQFT Project
# This script sets up and runs the IQFT implementation

echo "================================================================"
echo "  IQFT Project - Quick Start"
echo "================================================================"
echo ""

# Check if virtual environment exists
if [ -d "venv" ]; then
    echo "Virtual environment found."
    echo "Activating virtual environment..."
    source venv/bin/activate
else
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
fi

echo ""
echo "Installing/Updating dependencies..."
python -m pip install --upgrade pip
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo ""
    echo "Error: Failed to install dependencies."
    echo "Please check your internet connection and try again."
    exit 1
fi

echo ""
echo "================================================================"
echo "  Running Installation Verification"
echo "================================================================"
echo ""

python verify_installation.py

if [ $? -ne 0 ]; then
    echo ""
    echo "Verification failed. Please fix the issues above and try again."
    exit 1
fi

echo ""
echo "================================================================"
echo "  Running Main IQFT Program"
echo "================================================================"
echo ""

python main.py

echo ""
echo "================================================================"
echo "  Execution Complete"
echo "================================================================"
echo ""
