"""pair_error_jump: POST HOC check (not pre-registered, not scored).

Written after run.py showed that at rho = 0 the reported MIP is the 4-part partition with phi_s
equal to three times the value of a single-party cut. Prints, at state 0000, phi_s and
normalized phi_s for rho = 0 and rho = 0.001, and the ratio phi_s(rho=0) / phi_s(rho=0.001).
python -m org_frontier.studies.pair_error_jump.posthoc
"""

import pyphi
from pyphi import new_big_phi

from org_frontier.studies.pair_error_jump.run import ETAS, cm_numeric, labels_for, pair_tpm, table_of

for eta in ETAS:
    vals = {}
    for rho in (0.0, 0.001):
        tpm = pair_tpm(table_of((1, 1, 1), 1), eta, rho)
        net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(3))
        s = new_big_phi.sia(pyphi.Subsystem(net, (0, 0, 0, 0)))
        vals[rho] = float(s.phi)
        part = str(s.partition).splitlines()[0].strip()
        print(f"posthoc eta={eta:.1f} rho={rho:g} phi_s={float(s.phi):.6f} "
              f"normalized={float(s.normalized_phi):.6f} cut={part}")
    print(f"posthoc eta={eta:.1f} ratio phi_s(0)/phi_s(0.001) = {vals[0.0] / vals[0.001]:.6f}")
