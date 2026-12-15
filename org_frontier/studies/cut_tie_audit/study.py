"""cut_tie_audit: audit of earlier studies whose scoring picked the minimum over cuts by plain float comparison
instead of PyPhi's own comparison (normalized phi within 1e-13 = tie, larger phi preferred).
Re-analysis of stored files in src/ only; PyPhi is not called.

--quick: checks that the stored files are present and consistent, and prints the census.
(no flag): the full audit and the scores.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE / "src"
TOL = 1e-9


def load(name):
    return json.loads((SRC / name).read_text())


def census():
    """Which scripts in scope pick an all-cuts minimum by the plain tuple (normalized phi, -phi)."""
    hits = []
    for p in sorted(SRC.glob("*.py")):
        s = p.read_text()
        plain = ("k = (s.normalized_phi, -s.phi)" in s) or ("k = key(float(s.normalized_phi), float(s.phi))" in s)
        pyphi = "PyPhiFloat" in s
        if plain and not pyphi:
            hits.append(p.name)
    return hits


def quick():
    need = ["1500_exploratory_allcuts.json", "1500_exploratory_prefix.json", "1500_fresh_sets.json", "1510_results.json",
            "1510_exploratory_pyphi_key.json", "1513_results.json", "1516_results.json"]
    print("stored files present:", all((SRC / n).exists() for n in need), f"({len(need)})", flush=True)
    d = load("1510_results.json")["results"]
    k = load("1510_exploratory_pyphi_key.json")
    km = {(o["name"], o["label"]) for o in k}
    print("#1510 stored evaluations:", len(d), "PyPhi-key re-scan rows:", len(k), "matched:", sum((r["name"], r["label"]) in km for r in d), flush=True)
    print("scripts in src/ that pick the all-cuts minimum by the plain tuple:", ", ".join(census()), flush=True)
    print("QUICK OK", flush=True)


def audit():
    out = {}
    # ---- census
    hits = census()
    h1 = hits == ["1500_exploratory_allcuts.py", "1500_exploratory_prefix.py", "1510_study.py"]
    print(f"H1 census: scripts in src/ that pick the all-cuts minimum by the plain tuple: {', '.join(hits)}: {'SUPPORTED' if h1 else 'REFUTED'}", flush=True)

    # ---- #1510
    d = load("1510_results.json")["results"]
    k = {(o["name"], o["label"]): o for o in load("1510_exploratory_pyphi_key.json")}
    rows = []
    for r in d:
        o = k[(r["name"], r["label"])]
        assert abs(o["plain_true"] - r["true"]["phi"]) < 1e-12
        rows.append(dict(name=r["name"], label=r["label"], tier=r["tier"], rep=r["reported"]["phi"], plain=r["true"]["phi"], key=o["pyphi_all_cuts_phi"],
                         plain_cut=r["true"]["cut_ones"], key_cut=o["pyphi_all_cuts_cut"], sia_cut=r["reported"].get("cut_ones"),
                         replay=r["replay_phi"], replay_key=o["replay_pyphi_key"], n_tied=o["n_tied_normalized"], r=r))
    issue = [x for x in rows if abs(x["plain"] - x["key"]) >= TOL]
    orule = lambda n: n.startswith("1of")
    a_ok = len(issue) == 7 and all(x["tier"] == "below" and orule(x["name"]) for x in issue)
    print(f"#1510: {len(rows)} evaluations; tie issue (plain != PyPhi key) in {len(issue)}; all below the onset and 1-of-n: {all(x['tier'] == 'below' and orule(x['name']) for x in issue)}", flush=True)
    for x in issue:
        print(f"  TIE ISSUE {x['name']} {x['label']}: sia {x['rep']:.9f}, plain {x['plain']:.9f}, PyPhi key {x['key']:.9f}, cuts tied on normalized phi {x['n_tied']}", flush=True)
    same_phi_diff_cut = [x for x in rows if abs(x["plain"] - x["key"]) < TOL and sorted(map(tuple, x["plain_cut"])) != sorted(map(tuple, x["key_cut"]))]
    print(f"#1510: plain and key pick different cuts with the same phi in {len(same_phi_diff_cut)}: " + ", ".join(f"{x['name']} {x['label']}" for x in same_phi_diff_cut), flush=True)
    keyeq = sum(abs(x["rep"] - x["key"]) < TOL for x in rows)
    print(f"#1510: sia = PyPhi-key all-cuts minimum in {keyeq} of {len(rows)}", flush=True)

    below = [x for x in rows if x["tier"] == "below"]
    ja = [x for x in rows if x["tier"] == "just_above"]
    ab = [x for x in rows if x["tier"] == "above"]
    vts = lambda n: [[i, 0] for i in range(1, n + 1)]
    sc = {}
    for tag in ("plain", "key"):
        h1c = sum(x["rep"] > 0 and x["r"]["n_nonpositive"] == 0 and abs(x["rep"] - x[tag]) < 1e-12 for x in below)
        H1 = h1c == len(below)
        def cut_of(x):
            return x["plain_cut"] if tag == "plain" else x["key_cut"]
        h2c = sum(x["rep"] < 0 and abs(x["rep"] - x[tag]) < TOL and abs(x["rep"] - x["r"]["formula"]) < TOL and sorted(x["r"]["reported"]["cut_ones"]) == vts(x["r"]["n"])
                  and sorted(cut_of(x)) == vts(x["r"]["n"]) and x["r"]["n_nonpositive"] <= 3 for x in ja)
        h2noc = sum(x["rep"] < 0 and abs(x["rep"] - x[tag]) < TOL and abs(x["rep"] - x["r"]["formula"]) < TOL and sorted(x["r"]["reported"]["cut_ones"]) == vts(x["r"]["n"])
                    and sorted(cut_of(x)) == vts(x["r"]["n"]) for x in ja)
        H2 = h2c == len(ja)
        kb = sum(abs(x["rep"] - x[tag]) < TOL for x in ab)
        kc = sum(abs(x["rep"] - x["r"]["formula"]) < TOL for x in ab)
        H3 = kb >= 0.9 * len(ab) and kc >= 0.95 * len(ab)
        sg = sum((x["rep"] > TOL) == (x[tag] > TOL) and (x["rep"] < -TOL) == (x[tag] < -TOL) for x in rows)
        H5 = sg == len(rows)
        div = [x for x in rows if x[tag] < x["rep"] - TOL]
        H6 = "VACUOUS (no divergence)" if not div else ("REFUTED" if not all(False for _ in div) else "SUPPORTED")
        sc[tag] = dict(H1=(h1c, len(below), H1), H2=(h2c, len(ja), H2, h2noc), H3=(kb, len(ab), H3), H5=(sg, len(rows), H5), H6=(len(div), H6))
    for tag in ("plain", "key"):
        s = sc[tag]
        print(f"#1510 scored with {tag}: H1 {s['H1'][0]} of {s['H1'][1]} {'SUPPORTED' if s['H1'][2] else 'REFUTED'}; "
              f"H2 {s['H2'][0]} of {s['H2'][1]} {'SUPPORTED' if s['H2'][2] else 'REFUTED'} (without the 'at most 3 cuts with phi <= 0' clause: {s['H2'][3]} of {s['H2'][1]}); "
              f"H3 agreement {s['H3'][0]} of {s['H3'][1]}; H5 same sign {s['H5'][0]} of {s['H5'][1]}; H6 divergent evaluations {s['H6'][0]} -> {s['H6'][1]}", flush=True)
    rk = sum(abs(x["replay_key"] - x["rep"]) < TOL for x in rows)
    rp = sum(abs(x["replay"] - x["rep"]) < TOL for x in rows)
    print(f"#1510 H4(a) replay reproduces sia: plain {rp} of {len(rows)}, PyPhi key {rk} of {len(rows)} (reported as a number only; the early stop is not analysed)", flush=True)
    b_ok = (not sc["plain"]["H1"][2]) and sc["key"]["H1"][2] and sc["plain"]["H1"][0] == 59 and sc["key"]["H1"][0] == 66 and sc["plain"]["H6"][0] == 7 and sc["key"]["H6"][0] == 0
    c_ok = sc["plain"]["H2"][2] == sc["key"]["H2"][2] and sc["plain"]["H3"][2] == sc["key"]["H3"][2] and sc["plain"]["H5"][2] == sc["key"]["H5"][2] and sc["key"]["H2"][3] == len(ja)
    d_ok = len(same_phi_diff_cut) == 6
    h2 = a_ok and b_ok and c_ok and d_ok
    print(f"H2 #1510: (a) {a_ok}; (b) H1 and H6 change as predicted: {b_ok}; (c) H2, H3, H5 keep their scores: {c_ok}; (d) 6 same-phi cut swaps: {d_ok}: {'SUPPORTED' if h2 else 'REFUTED'}", flush=True)

    # ---- #1500 set E
    A = load("1500_exploratory_allcuts.json")
    P = {(p["name"], p["state"]): p for p in load("1500_exploratory_prefix.json")}
    D = {(x["name"], x["id"].rsplit("_", 1)[1], x["side"]): x
         for x in load("1513_results.json")["results"] if x["kind"] == "D"}
    sets = load("1500_fresh_sets.json")
    orred = {t["name"] for t in sets["E"] if t["red"][0] == 0 and all(t["red"][1:])}
    n_eq = 0
    n_sys = 0
    mism = []
    rel_plain = rel_key = 0
    for a in A:
        st = a["state"]
        for side in ("T", "R"):
            x = D[(a["name"], st, side)]
            n_sys += 1
            if abs(x["plain"] - a[side]["all_phi"]) < TOL and abs(x["plain"] - x["key"]) < TOL:
                n_eq += 1
            else:
                mism.append((a["name"], st, side))
        if abs(a["T"]["all_phi"] - min(0.0, a["R"]["all_phi"])) < TOL:
            rel_plain += 1
        t, rr = D[(a["name"], st, "T")], D[(a["name"], st, "R")]
        if abs(t["key"] - min(0.0, rr["key"])) < TOL:
            rel_key += 1
    pre_eq = sum(abs(D[(p[0], p[1], "T")]["plain"] - P[p]["all_cuts_phi"]) < TOL for p in P)
    orpts = [(a["name"], a["state"], D[(a["name"], a["state"], "R")]["key"], D[(a["name"], a["state"], "R")]["n_tied_normalized"]) for a in A if a["name"] in orred]
    print(f"#1500 set E: {len(A)} (table, state) pairs, {n_sys} systems; stored plain all-cuts minimum = #1513 plain = #1513 PyPhi key in {n_eq}; mismatches {mism}", flush=True)
    print(f"#1500 set E: exploratory_prefix all-cuts value = #1513 plain in {pre_eq} of {len(P)}", flush=True)
    print(f"#1500 set E: min_T = min(0, min_R) with plain in {rel_plain} of {len(A)}, with PyPhi key in {rel_key} of {len(A)}", flush=True)
    print("#1500 set E OR reduced table: " + "; ".join(f"{n} {s}: R key {v:.9f}, tied cuts {t}" for n, s, v, t in orpts), flush=True)
    h3 = n_eq == n_sys and rel_plain == rel_key == len(A) and pre_eq == len(P)
    print(f"H3 #1500 set E: {'SUPPORTED' if h3 else 'REFUTED'}", flush=True)

    # ---- #1500 sets R and F (#1516 re-run)
    F = load("1516_results.json")["results"]
    h4 = True
    for kind, npair in (("R", 33), ("F", 8)):
        S_ = [x for x in F if x["kind"] == kind]
        T = {(x["name"], x["eta"]): x for x in S_ if x["side"] == "T"}
        R = {(x["name"], x["eta"]): x for x in S_ if x["side"] == "R"}
        pairs = sorted(set(T) & set(R))
        kp = sum(abs(T[p]["key"] - min(0.0, R[p]["key"])) < TOL for p in pairs)
        pp = sum(abs(T[p]["plain"] - min(0.0, R[p]["plain"])) < TOL for p in pairs)
        iss = [x for x in S_ if abs(x["plain"] - x["key"]) >= TOL]
        print(f"#1500 set {kind} (#1516 re-run): {len(S_)} systems, tie issue in {len(iss)} ({', '.join(x['id'] for x in iss) or 'none'}); pairs {len(pairs)}: min_T = min(0, min_R) with PyPhi key in {kp}, with plain in {pp}", flush=True)
        h4 = h4 and len(pairs) == npair and kp == pp == npair
    print(f"H4 #1500 sets R and F: {'SUPPORTED' if h4 else 'REFUTED'}", flush=True)

    h5 = b_ok and h3 and h4
    print(f"H5 published scores: only H1 and H6 of #1510 would change; no published number of #1500 changes: {'SUPPORTED' if h5 else 'REFUTED'}", flush=True)
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5)
    print("SCORES " + ", ".join(f"{a} {'SUPPORTED' if v else 'REFUTED'}" for a, v in scores.items()), flush=True)
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(hypotheses=scores, census=hits,
        onset_1510=[{kk: v for kk, v in x.items() if kk != "r"} for x in rows]), indent=1))


if __name__ == "__main__":
    if "--quick" in sys.argv:
        quick()
    else:
        audit()

