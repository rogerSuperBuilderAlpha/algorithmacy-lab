"""platform_grain: triadic Φ under TPM powers (k=1,2,3) and under grouping a 2-node platform.

Run:  python -m org_frontier.studies.platform_grain.run [--part T|M|all]
"""
import os, sys, json, itertools
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import exceptions, new_big_phi, convert  # noqa: E402
from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = os.path.dirname(os.path.abspath(__file__))


def bits(s, n):
    return tuple((s >> i) & 1 for i in range(n))


def det_sbn(rules, n):
    return np.array([[float(rules[j](bits(s, n))) for j in range(n)] for s in range(2 ** n)])


def noisy(sbn, eta):
    return (1 - 2 * eta) * sbn + eta


def sbs_of(sbn):
    return convert.state_by_node2state_by_state(sbn)


def sbn_of(sbs):
    return np.asarray(convert.state_by_state2state_by_node(sbs)).reshape(sbs.shape[0], -1)


def numeric_cm(tpm):
    n = tpm.shape[1]
    cm = np.zeros((n, n), dtype=int)
    for j in range(n):
        for i in range(n):
            if any(abs(tpm[s, j] - tpm[s ^ (1 << i), j]) > 1e-12 for s in range(2 ** n)):
                cm[i, j] = 1
    return cm


def whole_phi(tpm):
    n = tpm.shape[1]
    tpm = np.clip(tpm, 0.0, 1.0)
    net = pyphi.Network(tpm, cm=numeric_cm(tpm))
    best, bst = 0.0, None
    for idx in reachable_states(tpm, n):
        st = bits(idx, n)
        try:
            p = float(new_big_phi.sia(pyphi.Subsystem(net, st)).phi)
        except (exceptions.StateUnreachableError, ValueError):
            continue
        if bst is None or p > best + 1e-12:
            best, bst = p, st
    return max(best, 0.0), "".join(map(str, bst or ()))


GATES = list(itertools.product((0, 1), repeat=4))  # truth table of f over (W,C) in order 00,10,01,11


def triad(g, pw, pc):
    f = lambda b: g[b[0] + 2 * b[2]]
    return [lambda b: b[1] ^ pw, lambda b: f(b), lambda b: b[1] ^ pc]


def part_t():
    rows = []
    for gi, g in enumerate(GATES):
        for pw, pc in itertools.product((0, 1), repeat=2):
            sbn = det_sbn(triad(g, pw, pc), 3)
            for eta in (0.0, 0.1):
                P = sbs_of(noisy(sbn, eta))
                r = dict(gate="".join(map(str, g)), pw=pw, pc=pc, eta=eta)
                for k in (1, 2, 3):
                    ph, st = whole_phi(sbn_of(np.linalg.matrix_power(P, k)))
                    r[f"phi_k{k}"], r[f"state_k{k}"] = round(ph, 9), st
                rows.append(r)
        print(f"  gate {gi+1}/16 done", flush=True)
    return rows


def macro_sbn(micro_sbn, mapf, n_micro, n_macro):
    """Uniform average over micro states per macro state, then per-node marginals."""
    P = sbs_of(micro_sbn)
    lab = [mapf(bits(s, n_micro)) for s in range(2 ** n_micro)]
    M = np.zeros((2 ** n_macro, 2 ** n_macro))
    cnt = np.zeros(2 ** n_macro)
    for s in range(2 ** n_micro):
        cnt[lab[s]] += 1
        for t in range(2 ** n_micro):
            M[lab[s], lab[t]] += P[s, t]
    M = M / cnt[:, None]
    return sbn_of(M)


def grp(op):
    def m(b):  # micro (W,S1,S2,C) -> macro (W,S,C)
        s = (b[1] & b[2]) if op == "AND" else (b[1] | b[2])
        return b[0] | (s << 1) | (b[3] << 2)
    return m


M_FORMS = {
    "M1_twin_servers": [lambda b: b[1] & b[2], lambda b: b[0] & b[3], lambda b: b[0] & b[3], lambda b: b[1] & b[2]],
    "M2_split_intake": [lambda b: b[1] & b[2], lambda b: b[0], lambda b: b[3], lambda b: b[1] & b[2]],
    "M3_relay": [lambda b: b[2], lambda b: b[0], lambda b: b[3], lambda b: b[1]],
}


def part_m():
    rows = []
    for name, rules in M_FORMS.items():
        ops = ("AND", "OR") if name.startswith("M3") else ("AND",)
        for eta in (0.0, 0.1):
            micro = noisy(det_sbn(rules, 4), eta)
            mphi, mst = whole_phi(micro)
            for op in ops:
                Mphi, Mst = whole_phi(macro_sbn(micro, grp(op), 4, 3))
                rows.append(dict(form=name, eta=eta, map=op, micro_phi=round(mphi, 9), micro_state=mst,
                                 macro_phi=round(Mphi, 9), macro_state=Mst))
                print(f"  {name} eta={eta} map={op}: micro {mphi:.6f} macro {Mphi:.6f}", flush=True)
    return rows


def controls():
    and_sbn = det_sbn(triad((0, 0, 0, 1), 0, 0), 3)
    c1 = whole_phi(and_sbn)[0]
    c2 = whole_phi(macro_sbn(and_sbn, lambda b: b[0] | (b[1] << 1) | (b[2] << 2), 3, 3))[0]
    ok = abs(c1 - 2.0) < 1e-6 and abs(c2 - c1) < 1e-9
    print(f"CONTROL C1 AND triad whole {c1:.6f}; C2 identity-grouped {c2:.6f}: {'PASS' if ok else 'FAIL'}")
    return dict(c1=c1, c2=c2, ok=ok)


def main():
    part = sys.argv[sys.argv.index("--part") + 1] if "--part" in sys.argv else "all"
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    out = dict(controls=controls())
    if part in ("M", "all"):
        out["M"] = part_m()
    if part in ("T", "all"):
        out["T"] = part_t()
    with open(os.path.join(HERE, "results", f"results_{part}.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print("WROTE", f"results_{part}.json")


if __name__ == "__main__":
    main()
