"""Collect eta0.1.log and eta0.2.log (the scored runs) into results.json. No PyPhi."""
import json, re
from pathlib import Path
here = Path(__file__).parent
rows, verdicts = [], {}
pat = re.compile(r"eta=(\S+) \(([\d,]+)\) q(\d+) (FLAGGED|other) Phi=(\S+) naive=(\S+) gap=(\S+) (match|NO MATCH)( light-cut)?")
for eta in ("0.1", "0.2"):
    lines = (here / f"eta{eta}.log").read_text().splitlines()
    for i, l in enumerate(lines):
        m = pat.match(l)
        if m:
            rows.append(dict(eta=float(m[1]), w=[int(x) for x in m[2].split(",")], q=int(m[3]), flagged=m[4] == "FLAGGED",
                             phi=float(m[5]), naive=float(m[6]), gap=float(m[7]), match=m[8] == "match",
                             light_cut=bool(m[9]), cut=lines[i + 1].strip()[5:]))
        elif l.startswith("H"):
            verdicts.setdefault(l.split(":")[0], []).append(l.split(": ")[1])
(here / "results.json").write_text(json.dumps(dict(verdicts_per_eta=verdicts, rows=rows), indent=2) + "\n")
for eta in (0.1, 0.2):
    r = [x for x in rows if x["eta"] == eta]
    f = [x for x in r if x["flagged"]]; o = [x for x in r if not x["flagged"]]
    print(eta, len(r), "flagged fail", sum(x["gap"] > 1e-6 for x in f), "/", len(f),
          "| other match", sum(x["match"] for x in o), "/", len(o),
          "| other fail", [(tuple(x["w"]), x["q"], x["light_cut"]) for x in o if not x["match"]])
