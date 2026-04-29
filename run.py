#!/usr/bin/env python3
"""ChemMind Agent — entry point. Run: python run.py demo"""

import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from chemmind.cli import main

if __name__ == "__main__":
    main()