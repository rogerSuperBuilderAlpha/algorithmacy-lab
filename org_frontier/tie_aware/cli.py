"""Tie-aware verdict for a built-in coordination form.

    python -m org_frontier.tie_aware.cli --form ats_triad_mediator
    python -m org_frontier.tie_aware.cli --list
"""
import argparse
import sys

from org_frontier.classifier import forms
from org_frontier.tie_aware.classifier_ties import classify_rules_ties


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--form", help="name of a built-in coordination form")
    g.add_argument("--list", action="store_true", help="list built-in forms and exit")
    args = p.parse_args(argv)
    if args.list:
        for name in forms.FORMS:
            print(f"  {name}")
        return 0
    if args.form not in forms.FORMS:
        raise SystemExit(f"unknown form '{args.form}'. Use --list to see options.")
    t = classify_rules_ties(forms.FORMS[args.form]())
    print(f"Form: {args.form}")
    print(f"tie-aware: default Φ {t.phi_default:.6f}; binds under some tie choice: "
          f"{'yes' if t.binds_some else 'no'} (Φ {t.phi_some:.6f}); under every tie choice: "
          f"{'yes' if t.binds_every else 'no'} (Φ {t.phi_every:.6f}); "
          f"{t.n_tied_states} of {t.n_states} reachable states have tied choices")
    return 0


if __name__ == "__main__":
    sys.exit(main())
