"""Writes predictions.json from laws.py (no PyPhi call). Run from the repo root."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.ring_gauge.laws import CONTROL_HUBS, in_image, invertible, matvec, networks, solve, states_for  # noqa: E402

out = []
for net in networks():
    inv = invertible(net["A"])
    sts = states_for(net)
    cells = {}
    for x in sts:
        key = "".join(map(str, x))
        y = tuple(x[i] ^ net["b"][i] for i in range(net["n"]))
        e = tuple(a ^ b for a, b in zip(matvec(net["A"], x), net["b"]))
        c = solve(net["A"], y)
        cells[key] = dict(in_image=in_image(net, x), e_star="".join(map(str, e)), c_star="".join(map(str, c[0])) if inv else None)
    out.append(dict(net, invertible=inv, state_list=["".join(map(str, x)) for x in sts], cells=cells))
(Path(__file__).parent / "predictions.json").write_text(json.dumps(dict(networks=out, control_hubs=CONTROL_HUBS), separators=(",", ":")))
inv = [n for n in out if n["invertible"]]
sing = [n for n in out if not n["invertible"]]
print(len(out), "networks;", len(inv), "invertible,", len(sing), "singular; invertible cells", sum(len(n["cells"]) for n in inv),
      "; singular cells", sum(len(n["cells"]) for n in sing), "; singular with out-of-image tested state and an in-image state:",
      sum(1 for n in sing if any(not c["in_image"] for c in n["cells"].values()) and any(c["in_image"] for c in n["cells"].values())),
      "; singular with >=2 in-image:", sum(1 for n in sing if sum(c["in_image"] for c in n["cells"].values()) >= 2),
      "; n<=4 invertible:", sum(1 for n in inv if n["n"] <= 4))
