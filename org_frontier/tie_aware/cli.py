"""Tie-aware verdict for a built-in coordination form.

    python -m org_frontier.tie_aware.cli --form ats_triad_mediator
    python -m org_frontier.tie_aware.cli --form ats_triad_mediator --numbering
    python -m org_frontier.tie_aware.cli --list

``--numbering`` adds one line: does the default verdict depend on how the nodes are numbered (all n! renamings,
scored from the same tie-aware run; see numbering.py)?
"""
import argparse
import sys

from org_frontier.classifier import forms
from org_frontier.tie_aware.classifier_ties import classify_rules_ties
from org_frontier.tie_aware.numbering import form_numbering_flag


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--form", help="name of a built-in coordination form")
    g.add_argument("--list", action="store_true", help="list built-in forms and exit")
    p.add_argument("--numbering", action="store_true",
                   help="also report whether the default verdict depends on the node numbering")
    p.add_argument("--flips", action="store_true",
                   help="with --numbering: also count each renaming with every node's 0 and 1 swapped (2 * n! in all)")
    args = p.parse_args(argv)
    if args.list:
        for name in forms.FORMS:
            print(f"  {name}")
        return 0
    if args.form not in forms.FORMS:
        raise SystemExit(f"unknown form '{args.form}'. Use --list to see options.")
    rules = forms.FORMS[args.form]()
    t = classify_rules_ties(rules)
    print(f"Form: {args.form}")
    print(f"tie-aware: default Φ {t.phi_default:.6f}; binds under some tie choice: "
          f"{'yes' if t.binds_some else 'no'} (Φ {t.phi_some:.6f}); under every tie choice: "
          f"{'yes' if t.binds_every else 'no'} (Φ {t.phi_every:.6f}); "
          f"{t.n_tied_states} of {t.n_states} reachable states have tied choices")
    if args.numbering:
        f = form_numbering_flag(rules, with_flips=args.flips)
        if not f["applicable"]:
            print("numbering: not applicable (some state has effect-side ties)")
        else:
            print(f"numbering: default verdict binds under {f['binds_count']} of {f['total']} renamings of the "
                  f"{f['n']} nodes{' (each also with 0 and 1 swapped)' if args.flips else ''}; depends on the numbering: {'yes' if f['sensitive'] else 'no'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
