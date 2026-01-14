"""
UTF-8 Compatible Runner for IQFT Project
This script sets the proper encoding before running main.py
"""

import sys
import io

# Set UTF-8 encoding for stdout
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# Now import and run the main program
from main import main

if __name__ == "__main__":
    sys.exit(main())
