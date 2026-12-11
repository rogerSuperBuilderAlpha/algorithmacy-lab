"""quorum_pair_errors: POST HOC continuity check near rho = 0 (not pre-registered, not scored).

Written after run.py's scored grid showed OR/AND dropping from 1.854569 at rho = 0 to
0.635362 at rho = 0.25. Recomputes OR at eta = 0.1 for three small rho values.
python -m org_frontier.studies.quorum_pair_errors.posthoc
"""

from org_frontier.studies.quorum_pair_errors.run import labels_for, pair_tpm, read, table_of

for rho in (0.001, 0.01, 0.1):
    whole, top, win = read(pair_tpm(table_of((1, 1, 1), 1), 0.1, rho), labels_for(3))
    print(f"posthoc OR eta=0.1 rho={rho:g} whole={whole:.6f} core_phi={top:.6f} "
          f"cores={['+'.join(c) for c in win]}")
