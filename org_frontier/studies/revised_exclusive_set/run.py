"""Score the pre-registered three-group clause on published exclusive_set_one_sided states.

This study has no new PyPhi run. `run.py --quick` and `run.py --write` call score.py.
See hypotheses.md.
"""
import argparse, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    if a.quick:
        print("revised_exclusive_set: no new PyPhi run; scoring published exclusive_set_one_sided states")
        return
    cmd = [sys.executable, str(HERE / "score.py")]
    if a.write:
        cmd.append("--write")
    raise SystemExit(subprocess.call(cmd))


if __name__ == "__main__":
    main()
