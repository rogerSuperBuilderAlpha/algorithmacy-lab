#!/usr/bin/env python3
"""Run the study through the entry point used by the campaign CI runner."""

import runpy
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.dont_write_bytecode = True
    runpy.run_path(str(Path(__file__).resolve().with_name("study.py")), run_name="__main__")
