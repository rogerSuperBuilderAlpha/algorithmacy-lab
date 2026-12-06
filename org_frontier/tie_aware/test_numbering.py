"""Tests for the numbering flag. Run from the repo root: python org_frontier/tie_aware/test_numbering.py [--fast]

--fast skips the PyPhi checks (synthetic tables and rule relabelling only). Also collectable by pytest.
"""
import itertools
import os
import sys
from contextlib import redirect_stdout
from io import StringIO

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from org_frontier.classifier import forms  # noqa: E402
from org_frontier.classifier.classifier import tpm_from_rules  # noqa: E402
from org_frontier.tie_aware.numbering import (  # noqa: E402
    complement_rules, default_phi_under, form_numbering_flag, move_state, numbering_flag, relabel_rules)


def test_move_state_is_a_bijection_and_composes():
    n = 4
    for p in itertools.permutations(range(n)):
        assert sorted(move_state(s, p, n) for s in range(2 ** n)) == list(range(2 ** n))
    assert move_state(0b0011, (1, 0, 2, 3), 4) == 0b0011
    assert move_state(0b0001, (1, 0, 2, 3), 4) == 0b0010


def test_relabel_rules_matches_moved_tpm():
    rules = forms.ats_triad_mediator()
    n = 3
    T = tpm_from_rules(rules)
    for p in itertools.permutations(range(n)):
        T2 = tpm_from_rules(relabel_rules(rules, p))
        for s in range(2 ** n):
            nxt = sum(int(T[s, j]) << p[j] for j in range(n))
            assert sum(int(T2[move_state(s, p, n), j]) << j for j in range(n)) == nxt


def test_synthetic_table_default_pick_follows_lowest_index():
    # one state, two tied cause states (index 1 -> phi 0, index 2 -> phi 1); swapping bits 0 and 1 flips which is lowest
    table = [dict(state=0, ties=[[1, 0, 0.0], [2, 0, 1.0]])]
    assert default_phi_under(table, (0, 1), 2) == 0.0
    assert default_phi_under(table, (1, 0), 2) == 1.0
    f = numbering_flag(table, itertools.permutations(range(2)), 2)
    assert f == dict(binds_count=1, total=2, sensitive=True)


def test_effect_ties_refused():
    table = [dict(state=0, ties=[[1, 0, 0.0], [1, 1, 1.0]])]
    try:
        default_phi_under(table, (0, 1), 2)
    except ValueError:
        return
    raise AssertionError("expected ValueError")


def test_pyphi_flag_agrees_with_direct_on_a_builtin_form():
    from org_frontier.tie_aware import classify_rules_ties
    rules = forms.ats_triad_mediator()
    flag = form_numbering_flag(rules)
    assert flag["applicable"] and flag["total"] == 6
    direct = [classify_rules_ties(relabel_rules(rules, p)).binds_default for p in itertools.permutations(range(3))]
    assert flag["binds_count"] == sum(direct)


def test_cli_numbering_line():
    from org_frontier.tie_aware import cli
    buf = StringIO()
    with redirect_stdout(buf):
        cli.main(["--form", "ats_triad_mediator", "--numbering"])
    assert "numbering: default verdict binds under" in buf.getvalue()


def test_complement_rules_twice_is_identity_and_moves_state_index():
    import numpy as np
    from org_frontier.classifier.classifier import tpm_from_rules
    rules = forms.ats_triad_mediator()
    t = np.asarray(tpm_from_rules(rules))
    c = np.asarray(tpm_from_rules(complement_rules(rules)))
    cc = np.asarray(tpm_from_rules(complement_rules(complement_rules(rules))))
    assert (t == cc).all()
    full = len(t) - 1
    assert all((c[full - i] == 1 - t[i]).all() for i in range(len(t)))


def test_synthetic_flip_picks_the_highest_index():
    table = [dict(state=0, ties=[[1, 0, 0.0], [2, 0, 1.0]])]
    assert default_phi_under(table, (0, 1), 2) == 0.0
    assert default_phi_under(table, (0, 1), 2, flip=True) == 1.0
    assert default_phi_under(table, (1, 0), 2, flip=True) == 0.0      # swapping bits sends index 1 <-> 2
    assert numbering_flag(table, itertools.permutations(range(2)), 2, with_flips=True) == dict(binds_count=2, total=4, sensitive=True)
    assert numbering_flag(table, [(0, 1)], 2) == dict(binds_count=0, total=1, sensitive=False)


def test_pyphi_flip_helper_agrees_with_direct_on_a_builtin_form():
    from org_frontier.tie_aware import classify_rules_ties
    rules = forms.ats_triad_mediator()
    flag = form_numbering_flag(rules, with_flips=True)
    assert flag["applicable"] and flag["total"] == 12
    direct = [classify_rules_ties(complement_rules(relabel_rules(rules, p))).binds_default for p in itertools.permutations(range(3))]
    direct += [classify_rules_ties(relabel_rules(rules, p)).binds_default for p in itertools.permutations(range(3))]
    assert flag["binds_count"] == sum(direct)


def test_cli_flips_line():
    from org_frontier.tie_aware import cli
    buf = StringIO()
    with redirect_stdout(buf):
        cli.main(["--form", "ats_triad_mediator", "--numbering", "--flips"])
    assert "of 12 renamings" in buf.getvalue() and "0 and 1 swapped" in buf.getvalue()


if __name__ == "__main__":
    fast = "--fast" in sys.argv
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and not (fast and "pyphi" in k or fast and "cli" in k)]
    for t in tests:
        t()
        print("ok", t.__name__)
    print("all tests passed" if not fast else "fast tests passed")
