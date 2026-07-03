#!/usr/bin/env python3
"""
Standalone analyzer runner - can be executed from any directory.

Usage:
    python run_analyzer.py --repo-path /path/to/repository
    python run_analyzer.py -r ./project -o ./reports
"""

import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Now import and run the main module
from analyzer.main import main

if __name__ == '__main__':
    sys.exit(main())
