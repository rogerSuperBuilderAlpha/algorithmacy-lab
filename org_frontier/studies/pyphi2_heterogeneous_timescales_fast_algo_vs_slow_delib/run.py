#!/usr/bin/env python3
"""Convenience entry point; CI runs study.py directly."""
import sys

sys.dont_write_bytecode = True
from study import main

if __name__ == "__main__":
    sys.exit(main())
