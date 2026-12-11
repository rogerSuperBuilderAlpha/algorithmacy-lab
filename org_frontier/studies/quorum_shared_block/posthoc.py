"""quorum_shared_block: POST HOC look at the negative whole Phi (not pre-registered, not scored).

Written after run.py reported whole = -0.067251 for 3-of-5 with k = 3. Prints the whole-system
Phi in every reachable state for 3-of-5 at k = 2 and k = 3, with the minimum-information partition.
python -m org_frontier.studies.quorum_shared_block.posthoc
"""

import pyphi
from pyphi import new_big_phi

from foundations.proxy_audit.exact_phi import reachable_states
from org_frontier.studies.quorum_shared_block.run import N, block_tpm, cm_numeric, labels_for, table_of

labels = labels_for(N)
for k in (2, 3):
    tpm = block_tpm(table_of((1,) * N, 3), k)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels)
    for idx in reachable_states(tpm, N + 1):
        st = tuple((idx >> i) & 1 for i in range(N + 1))
        s = new_big_phi.sia(pyphi.Subsystem(net, st))
        part = str(s.partition).splitlines()[0].strip() if s.partition is not None else "none"
        print(f"posthoc q=3 k={k} state={''.join(map(str, st))} whole={float(s.phi):.6f} partition={part}")
