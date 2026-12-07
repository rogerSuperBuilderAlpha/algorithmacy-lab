"""Print the replication-audit table and the scored predictions from results/*.json."""
import glob, json, os
R = os.path.join(os.path.dirname(__file__), "results")
def load(n):
    p = os.path.join(R, n + ".json")
    return json.load(open(p)) if os.path.exists(p) else None
rows = [("V0 seed 11 (original)", "V0_random_s11"), ("V0 seed 12", "V0_random_s12"), ("V0 seed 13", "V0_random_s13"),
        ("V1 PRECISION 4", "V1_random_s11"), ("V2 DIRECTED_BI cuts", "V2_random_s11"),
        ("V3 PARTITION_TYPE BI", "V3_random_s11"), ("V5 eps 1e-6, tol 1e-2", "V5_random_s11")]
print("variant | forms | triadic | C1 on ladder | C2 mean fraction | C3 single state")
for lab, n in rows:
    d = load(n)
    if d:
        print(f"{lab} | {d['forms']} | {d['triadic']} | {d['C1_on_ladder']:.3f} | {d['C2_mean_fraction']:.3f} | {d['C3_single_state']:.3f}")
print("variant | C4 AND mediator/party loss | C4 XOR mediator/party loss | C5 same-direction max Phi | C5 others max Phi")
for v in ["V0", "V1", "V2", "V3", "V5"]:
    d = load(v + "_exact")
    if d:
        a, x, c = d["C4"]["AND"], d["C4"]["XOR"], d["C5"]
        same = sorted({c[k]["max_phi"] for k in ["AND", "OR", "NAND", "NOR"]})
        oth = sorted({c[k]["max_phi"] for k in c if k not in ["AND", "OR", "NAND", "NOR"]})
        print(f"{v} | {a['loss_mediator']:.3f}/{a['loss_party']:.3f} | {x['loss_mediator']:.3f}/{x['loss_party']:.3f} | {same} | {oth}")
