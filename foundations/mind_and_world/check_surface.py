#!/usr/bin/env python3
"""Reject stub regressions in the Mind and World formalization.

The Lean build is the real check. This script is the gate CI can run without a
Lean toolchain: the sources contain no `sorry`, no `admit`, and no `axiom`
declarations, and the theorems named here are still present.
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
FILES = sorted(ROOT.rglob("*.lean"))
if not FILES:
    sys.exit("no Lean sources")

text = "\n".join(path.read_text(encoding="utf-8") for path in FILES)
for pattern in (r"\bsorry\b", r"\badmit\b", r"(?m)^axiom "):
    if re.search(pattern, text):
        sys.exit(f"forbidden pattern: {pattern}")

needed = [
    "theorem orders_partition",
    "theorem justification_not_exculpation",
    "theorem intolerable_oscillation",
    "theorem mcdowell_dissolution",
    "theorem frictionless_spinning",
    "theorem given_only_exculpates",
    "theorem no_outer_boundary",
    "theorem not_idealism",
    "theorem vulnerability",
    "theorem repertoire_misses_a_shade",
    "theorem evans_cannot_justify",
    "theorem demonstrative_resolution",
    "theorem demonstrative_lapses",
    "theorem trilemma_resolution",
    "theorem second_nature_preserves",
    "theorem rule_following_dilemma",
    "theorem mastery_dissolves",
    "theorem formal_i_is_not_substance",
    "theorem animals_theorem",
    "theorem only_mcdowell",
    "theorem model_nonvacuous",
]
for name in needed:
    if name not in text:
        sys.exit(f"missing {name}")

print("Mind and World surface ok")
print("no sorry")
print("theorems present")
