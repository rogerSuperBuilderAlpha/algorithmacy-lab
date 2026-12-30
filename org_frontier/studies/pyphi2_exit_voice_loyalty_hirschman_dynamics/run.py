#!/usr/bin/env python3
"""Run the Hirschman study through the same entry point used by campaign CI."""

import runpy
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.dont_write_bytecode = True
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here))
    runpy.run_path(str(here / "study.py"), run_name="__main__")
