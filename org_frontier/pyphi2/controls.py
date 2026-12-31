"""Recompute the lab's published PyPhi 2.0 controls.

Reference build: ``wmayner/pyphi`` ``main`` at
``00b5adaf4f7520ea19333448cc9076f7f73bf366`` (version ``2.0.0rc5.dev1415+g00b5adaf4``).
The table below was first recorded at ``134a8f31`` (tag ``v2.0.0rc4``)
and again at ``799c4e67`` (``2.0.0rc5.dev78``), at ``e2085e6e``
(``2.0.0rc5.dev170``), at ``bfaef1f1`` (``2.0.0rc5.dev191``), at
``929093f0`` (``2.0.0rc5.dev206``), at ``07793e66``
(``2.0.0rc5.dev246``), at ``edbc1750``
(``2.0.0rc5.dev311``), at ``ce6ca31e``
(``2.0.0rc5.dev332``), at ``f796ecdd``
(``2.0.0rc5.dev333``), at ``a52dde98``
(``2.0.0rc5.dev334``), at ``0b1f8d5f``
(``2.0.0rc5.dev335``), at ``bffcf18e``
(``2.0.0rc5.dev338``), and at ``4abcfc99``
(``2.0.0rc5.dev1400``). On this re-run the printed figures
were unchanged.

Binary noise is an independent output bit-flip: if the gate would emit
``b``, ``P(next=1) = (1-p)*b + p*(1-b)``. Ternary noise keeps the intended
state with probability ``1-ε`` and puts probability ``ε/2`` on each of the
other two states. ``iit4_2023`` is ``formalism="IIT_4_0_2023"``. ``iit4_2026``
is ``formalism="IIT_4_0_2026"``.

On the legacy pin this module prints the recorded table and does not call
PyPhi 2.0. When PyPhi 2.0 is installed it recomputes the table and exits
non-zero if any line differs.

    python -m org_frontier.pyphi2.controls
"""

from __future__ import annotations

import sys

PIN_COMMIT = "00b5adaf4f7520ea19333448cc9076f7f73bf366"
VERSION_PREFIX = "2.0.0rc5.dev1415"
VERSION = "2.0.0rc5.dev1415+g00b5adaf4"
# A pip install directly from Git abbreviates the same commit to eight characters.
ACCEPTED_VERSIONS = (VERSION, "2.0.0rc5.dev1415+g00b5adaf")

REFERENCE = f"pyphi2 reference: {PIN_COMMIT} version {VERSION}"

# Reconfirmed on 00b5adaf under Python 3.13. Same figures as 4abcfc99, bffcf18e, 0b1f8d5f, a52dde98, f796ecdd, ce6ca31e, edbc1750, 07793e66, 929093f0, bfaef1f1, e2085e6e, 799c4e67, and 134a8f31.
EXPECTED = [
    REFERENCE,
    "iit4_2023 binary conjunctive (1,1,1) p=0.00 phi_s=2.000000 phi_c=2.000000 phi_e=2.000000 structure_phi=12.000000 distinctions=4 sum_phi_d=5.000000 relations=8 sum_phi_r=7.000000",
    "iit4_2023 binary conjunctive (1,1,1) p=0.01 phi_s=1.898808 structure_phi=11.559196",
    "iit4_2023 binary conjunctive (1,1,1) p=0.05 phi_s=1.533412 structure_phi=9.937348",
    "iit4_2023 binary conjunctive (1,1,1) p=0.10 phi_s=1.155438",
    "iit4_2023 binary conjunctive (1,1,1) p=0.20 phi_s=0.610634",
    "iit4_2023 binary conjunctive (1,1,1) p=0.30 phi_s=0.276923",
    "iit4_2023 binary conjunctive (1,1,1) p=0.40 phi_s=0.089648",
    "iit4_2026 binary conjunctive (1,1,1) p=0.00 phi_s=0.000000 structure_phi=12.000000 ii=0.000000",
    "iit4_2026 binary conjunctive (1,1,1) p=0.01 phi_s=0.043216",
    "iit4_2026 binary conjunctive (1,1,1) p=0.05 phi_s=0.215495",
    "iit4_2026 binary conjunctive (1,1,1) p=0.10 phi_s=0.432740",
    "iit4_2026 binary conjunctive (1,1,1) p=0.20 phi_s=0.610634 ii=0.894818",
    "iit4_2026 binary conjunctive (1,1,1) p=0.30 phi_s=0.276923",
    "iit4_2026 binary conjunctive (1,1,1) p=0.40 phi_s=0.089648",
    "majority (1,1,1) iit4_2023 phi_s=0.000000 nties=4",
    "majority (1,1,1) iit4_2026 phi_s=0.000000 nties=4",
    "majority A purview_ties: (0, 1)=0.500000 (0, 2)=0.500000 (1, 2)=0.500000",
    "iit4_2023 ternary (2,2,2) eps=0.00 phi_s=3.169925 structure_phi=16.906267",
    "iit4_2026 ternary (2,2,2) eps=0.00 phi_s=0.000000",
    "iit4_2026 ternary (2,2,2) eps=0.01 phi_s=0.043499 phi_c=2.991744 phi_e=3.020328",
    "iit4_2026 ternary (2,2,2) eps=0.05 phi_s=0.222002 phi_c=2.387629 phi_e=2.481492",
    "iit4_2023 ternary (1,1,1) eps=0.00 phi_s=0.194988 phi_c=0.194988 phi_e=0.584963 nties=3 structure_phi=7.258146",
    "iit4_2023 ternary dyad (0, 1) phi_s=0.508798",
    "iit4_2023 ternary dyad (1, 2) phi_s=0.508798",
    "iit4_2026 ternary (1,1,1) eps=0.00 phi_s=0.000000",
    "iit4_2026 ternary (1,1,1) eps=0.01 phi_s=0.043499",
    "iit4_2026 ternary (1,1,1) eps=0.05 phi_s=0.179018 phi_c=0.179018",
]


def _installed_pin_ok(version: str) -> bool:
    """True when this process is the pinned PyPhi 2.0 commit and version."""
    if version not in ACCEPTED_VERSIONS:
        return False
    short = PIN_COMMIT[:8]
    if short in version:
        return True
    try:
        from importlib.metadata import distribution

        direct = distribution("pyphi").read_text("direct_url.json") or ""
    except Exception:
        return False
    return PIN_COMMIT in direct or short in direct


def _is_pyphi2() -> bool:
    try:
        import pyphi
    except ImportError:
        return False
    return hasattr(pyphi, "Substrate") and not hasattr(pyphi, "Network")


def _f(x) -> str:
    return f"{float(x):.6f}"


def _binary_tpm(rules, p, n=3):
    import numpy as np

    tpm = np.zeros((2**n, n))
    for s in range(2**n):
        cur = tuple((s >> i) & 1 for i in range(n))
        for j, rule in enumerate(rules):
            bit = int(rule(cur))
            tpm[s, j] = (1.0 - p) * bit + p * (1.0 - bit)
    return tpm


def _cm(rules, n=3):
    import numpy as np

    cm = np.zeros((n, n), dtype=int)
    for j, rule in enumerate(rules):
        for i in range(n):
            for s in range(2**n):
                cur = [(s >> k) & 1 for k in range(n)]
                flipped = cur.copy()
                flipped[i] ^= 1
                if rule(tuple(cur)) != rule(tuple(flipped)):
                    cm[i, j] = 1
                    break
    return cm


def _conjunctive():
    return (lambda x: x[1], lambda x: x[0] & x[2], lambda x: x[1])


def _majority():
    rule = lambda x: int(sum(x) >= 2)  # noqa: E731
    return (rule, rule, rule)


def _ternary_marginals(eps: float):
    import numpy as np

    k = 3
    marginals = []
    for unit in range(3):
        factor = np.zeros((k, k, k, k))
        for w, s, c in np.ndindex(k, k, k):
            intended = s if unit != 1 else min(w, c)
            dist = np.full(k, eps / (k - 1) if eps else 0.0)
            dist[intended] = 1.0 - eps
            factor[w, s, c, :] = dist
        marginals.append(factor)
    return marginals


def _analyze(substrate, state, formalism, subset=None, compute=None):
    import pyphi

    return pyphi.analyze(
        substrate,
        state,
        subset=subset,
        formalism=formalism,
        compute=compute,
        progress=False,
        parallel=False,
    )


def _purview_indices(mice) -> tuple:
    purview = mice.purview
    indices = []
    for node in purview:
        if hasattr(node, "index"):
            indices.append(int(node.index))
        else:
            indices.append(int(node))
    return tuple(indices)


def compute() -> list[str]:
    import pyphi

    lines = [REFERENCE]
    rules = _conjunctive()
    cm = _cm(rules)
    labels = ("W", "S", "C")

    def binary_line(formalism, p, full):
        substrate = pyphi.Substrate(_binary_tpm(rules, p), cm=cm, unit_labels=labels)
        if full:
            analysis = _analyze(substrate, (1, 1, 1), formalism)
            ces = analysis.ces
            sia = analysis.sia
            extra = ""
            if formalism == "IIT_4_0_2023" and p == 0.0:
                extra = (
                    f" phi_c={_f(sia.cause.phi)} phi_e={_f(sia.effect.phi)}"
                    f" structure_phi={_f(analysis.big_phi)}"
                    f" distinctions={len(list(ces.distinctions))}"
                    f" sum_phi_d={_f(ces.sum_phi_distinctions)}"
                    f" relations={ces.relations.num_relations()}"
                    f" sum_phi_r={_f(ces.sum_phi_relations)}"
                )
            elif p in (0.01, 0.05) and formalism == "IIT_4_0_2023":
                extra = f" structure_phi={_f(analysis.big_phi)}"
            elif formalism == "IIT_4_0_2026" and p == 0.0:
                extra = f" structure_phi={_f(analysis.big_phi)} ii={_f(sia.intrinsic_information)}"
            elif formalism == "IIT_4_0_2026" and p == 0.20:
                extra = f" ii={_f(sia.intrinsic_information)}"
            name = "iit4_2023" if formalism == "IIT_4_0_2023" else "iit4_2026"
            return (
                f"{name} binary conjunctive (1,1,1) p={p:.2f} "
                f"phi_s={_f(analysis.phi)}{extra}"
            )
        sia = _analyze(substrate, (1, 1, 1), formalism, compute="sia")
        name = "iit4_2023" if formalism == "IIT_4_0_2023" else "iit4_2026"
        return f"{name} binary conjunctive (1,1,1) p={p:.2f} phi_s={_f(sia.phi)}"

    full_points = {
        ("IIT_4_0_2023", 0.0),
        ("IIT_4_0_2023", 0.01),
        ("IIT_4_0_2023", 0.05),
        ("IIT_4_0_2026", 0.0),
        ("IIT_4_0_2026", 0.20),
    }
    for formalism in ("IIT_4_0_2023", "IIT_4_0_2026"):
        for p in (0.0, 0.01, 0.05, 0.10, 0.20, 0.30, 0.40):
            lines.append(binary_line(formalism, p, (formalism, p) in full_points))

    maj = _majority()
    maj_cm = _cm(maj)
    maj_sub = pyphi.Substrate(_binary_tpm(maj, 0.0), cm=maj_cm, unit_labels=("A", "B", "C"))
    for formalism, tag in (("IIT_4_0_2023", "iit4_2023"), ("IIT_4_0_2026", "iit4_2026")):
        sia = _analyze(maj_sub, (1, 1, 1), formalism, compute="sia")
        lines.append(
            f"majority (1,1,1) {tag} phi_s={_f(sia.phi)} nties={len(sia.ties)}"
        )
    analysis = _analyze(maj_sub, (1, 1, 1), "IIT_4_0_2023")
    voter_a = next(d for d in analysis.distinctions if tuple(d.mechanism) == (0,))
    pairs = []
    for mice in voter_a.cause.purview_ties:
        pairs.append((_purview_indices(mice), float(mice.phi)))
    pairs.sort()
    rendered = " ".join(f"({a}, {b})={phi:.6f}" for (a, b), phi in pairs)
    lines.append(f"majority A purview_ties: {rendered}")

    def ternary(eps):
        return pyphi.Substrate(
            marginals=_ternary_marginals(eps),
            alphabet=3,
            unit_labels=("W", "S", "C"),
        )

    analysis = _analyze(ternary(0.0), (2, 2, 2), "IIT_4_0_2023")
    lines.append(
        "iit4_2023 ternary (2,2,2) eps=0.00 "
        f"phi_s={_f(analysis.phi)} structure_phi={_f(analysis.big_phi)}"
    )
    for eps in (0.0, 0.01, 0.05):
        sia = _analyze(ternary(eps), (2, 2, 2), "IIT_4_0_2026", compute="sia")
        extra = ""
        if eps:
            extra = f" phi_c={_f(sia.cause.phi)} phi_e={_f(sia.effect.phi)}"
        lines.append(
            f"iit4_2026 ternary (2,2,2) eps={eps:.2f} phi_s={_f(sia.phi)}{extra}"
        )
    analysis = _analyze(ternary(0.0), (1, 1, 1), "IIT_4_0_2023")
    sia = analysis.sia
    lines.append(
        "iit4_2023 ternary (1,1,1) eps=0.00 "
        f"phi_s={_f(analysis.phi)} phi_c={_f(sia.cause.phi)} phi_e={_f(sia.effect.phi)} "
        f"nties={len(sia.ties)} structure_phi={_f(analysis.big_phi)}"
    )
    for subset in ((0, 1), (1, 2)):
        sia = _analyze(ternary(0.0), (1, 1, 1), "IIT_4_0_2023", subset=subset, compute="sia")
        lines.append(f"iit4_2023 ternary dyad {subset} phi_s={_f(sia.phi)}")
    for eps in (0.0, 0.01, 0.05):
        sia = _analyze(ternary(eps), (1, 1, 1), "IIT_4_0_2026", compute="sia")
        extra = f" phi_c={_f(sia.cause.phi)}" if eps == 0.05 else ""
        lines.append(
            f"iit4_2026 ternary (1,1,1) eps={eps:.2f} phi_s={_f(sia.phi)}{extra}"
        )
    return lines


def main() -> int:
    recomputed = "no"
    if _is_pyphi2():
        import pyphi

        version = str(getattr(pyphi, "__version__", ""))
        if not _installed_pin_ok(version):
            print(
                f"pyphi2 controls require {PIN_COMMIT} ({VERSION_PREFIX}); "
                f"installed {version or 'unknown'}",
                file=sys.stderr,
            )
            return 1
        got = compute()
        if got != EXPECTED:
            print("pyphi2 controls diverged from the recorded table", file=sys.stderr)
            for i, (left, right) in enumerate(zip(got, EXPECTED)):
                if left != right:
                    print(f"  line {i} got:    {left}", file=sys.stderr)
                    print(f"  line {i} record: {right}", file=sys.stderr)
            if len(got) != len(EXPECTED):
                print(f"  length got {len(got)} record {len(EXPECTED)}", file=sys.stderr)
                for line in got:
                    print(f"  got {line}", file=sys.stderr)
            return 1
        recomputed = "yes"
    for line in EXPECTED:
        print(line)
    print("controls: match")
    print(f"recomputed: {recomputed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
