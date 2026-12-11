#!/usr/bin/env python3
"""Reject stub regressions in the Tractatus formalization.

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
    "theorem atomic_facts_independent",
    "theorem no_inference_from_atomic_fact",
    "theorem no_picture_a_priori_true",
    "theorem n_operator_complete",
    "theorem general_form",
    "theorem conditional_certainty",
    "theorem elem_half",
    "theorem elementary_independence_two",
    "theorem iterate_add",
    "theorem exponent_is_number",
    "theorem limits_of_speech",
    "theorem sayable_iff_not_senseless",
    "theorem model_nonvacuous",
    "theorem tractarian_trichotomy",
    "theorem tautology_is_sinnlos_not_unsinnig",
    "theorem contradiction_is_sinnlos_not_unsinnig",
    "theorem excluded_middle_not_sayable",
    "theorem tautology_not_sayable",
    "theorem throw_away_the_ladder",
    "theorem model_three_classes",
]
for name in needed:
    if name not in text:
        sys.exit(f"missing {name}")

print("Tractatus surface ok")
print("no sorry")
print("theorems present")
