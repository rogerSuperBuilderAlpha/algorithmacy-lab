"""Replication audit (Dec 7 sprint). Re-runs five headline findings under changed settings.

Usage: python org_frontier/studies/replication_audit/audit.py VARIANT GROUP [FORMS] [SEED]
  VARIANT: V0 | V1 (PRECISION 4) | V2 (SYSTEM_PARTITION_TYPE DIRECTED_BI) | V3 (PARTITION_TYPE BI) | V5 (eps 1e-6, ladder tol 1e-2)
  GROUP:   exact (C4 fragility + C5 co-monotonicity, exhaustive) | random (C1-C3 on random forms)
Writes results/<VARIANT>_<GROUP>[_s<SEED>].json. Each call runs in a fresh process so no in-memory cache crosses variants.
"""
import json, os, random, sys, time
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
import numpy as np
import pyphi

VARIANT, GROUP = sys.argv[1], sys.argv[2]
FORMS = int(sys.argv[3]) if len(sys.argv) > 3 else 60
SEED = int(sys.argv[4]) if len(sys.argv) > 4 else 11
EPS, TOL = 1e-9, 1e-3
if VARIANT == "V1": pyphi.config.PRECISION = 4
if VARIANT == "V2": pyphi.config.SYSTEM_PARTITION_TYPE = "DIRECTED_BI"
if VARIANT == "V3": pyphi.config.PARTITION_TYPE = "BI"
if VARIANT == "V5": EPS, TOL = 1e-6, 1e-2

from org_frontier.classifier.classifier import classify_rules
from org_frontier.threads.designed_mediator._harness import _rule_of_one
from org_frontier.threads.coalition_structure._harness import network, phi_s_maxstate

LADDER = [0.415037, 0.830075, 1.0, 2.0]
t0 = time.time()
out = {"variant": VARIANT, "group": GROUP, "precision": pyphi.config.PRECISION,
       "system_partition_type": pyphi.config.SYSTEM_PARTITION_TYPE, "partition_type": pyphi.config.PARTITION_TYPE,
       "eps": EPS, "ladder_tol": TOL}

if GROUP == "exact":
    L = tuple("WSC")
    gates = {"AND": lambda x: x[0] & x[2], "XOR": lambda x: x[0] ^ x[2]}
    frag = {}
    for g, gate in gates.items():
        lm, lp, tri = [], [], 0
        for a in range(4):          # every one-input rule for W and C (the original drew these at random)
            for c in range(4):
                rules = [_rule_of_one(a, 1), gate, _rule_of_one(c, 1)]
                if classify_rules(list(rules), L, eps=EPS).structure != "triadic":
                    continue
                tri += 1
                net, tpm = network(rules, L)
                whole = phi_s_maxstate(net, tpm, 3, (0, 1, 2))
                if whole <= EPS:
                    continue
                lm.append((whole - phi_s_maxstate(net, tpm, 3, (0, 2))) / whole)
                lp.append((whole - phi_s_maxstate(net, tpm, 3, (1, 2))) / whole)
        frag[g] = {"triadic": tri, "n_scored": len(lm), "loss_mediator": float(np.mean(lm)) if lm else None,
                   "loss_party": float(np.mean(lp)) if lp else None}
    out["C4"] = frag
    med = {"AND": lambda w, c: w & c, "OR": lambda w, c: w | c, "NAND": lambda w, c: 1 - (w & c),
           "NOR": lambda w, c: 1 - (w | c), "W&~C": lambda w, c: w & (1 - c), "~W&C": lambda w, c: (1 - w) & c,
           "W|~C": lambda w, c: w | (1 - c), "~W|C": lambda w, c: (1 - w) | c,
           "XOR": lambda w, c: w ^ c, "XNOR": lambda w, c: 1 - (w ^ c)}
    copy = lambda x: x[1]
    c5 = {}
    for name, f in med.items():
        v = classify_rules([copy, (lambda x, _f=f: _f(x[0], x[2])), copy], L, eps=EPS)
        c5[name] = {"max_phi": round(float(v.max_phi), 6), "structure": v.structure}
    out["C5"] = c5
else:
    L = tuple("ABC")
    rng = random.Random(SEED)
    rule = lambda tt: (lambda x, _t=tt: _t[x[0] * 4 + x[1] * 2 + x[2]])
    tri = on = one = 0
    fr = []
    for _ in range(FORMS):
        rules = [rule([rng.randint(0, 1) for _ in range(8)]) for _ in range(3)]
        v = classify_rules(rules, L, eps=EPS)
        if v.structure != "triadic":
            continue
        tri += 1
        on += any(abs(v.max_phi - x) < TOL for x in LADDER)
        fr.append(v.n_states_irreducible / v.n_states_evaluated)
        one += v.n_states_irreducible == 1
    out.update({"seed": SEED, "forms": FORMS, "triadic": tri, "C1_on_ladder": on / tri if tri else None,
                "C2_mean_fraction": float(np.mean(fr)) if fr else None, "C3_single_state": one / tri if tri else None})
out["seconds"] = round(time.time() - t0, 1)
name = f"{VARIANT}_{GROUP}" + (f"_s{SEED}" if GROUP == "random" else "")
json.dump(out, open(os.path.join(os.path.dirname(__file__), "results", name + ".json"), "w"), indent=1)
print(json.dumps(out))
