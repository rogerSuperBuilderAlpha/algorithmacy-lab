"""quorum_pair_errors: POST HOC mechanism check (not pre-registered, not scored).

At rho = 1, is the majority hub's update the same as a clean 2-of-3 majority followed by an
independent slip of probability eta?  i.e. P(S'=1 | x) = eta + (1 - 2 eta) * maj(x) for every x.
python -m org_frontier.studies.quorum_pair_errors.mechanism
"""

from org_frontier.studies.quorum_pair_errors.run import pair_tpm, table_of

table = table_of((1, 1, 1), 2)
for eta in (0.1, 0.2):
    tpm = pair_tpm(table, eta, 1.0)
    dev = max(abs(tpm[s, 0] - (eta + (1 - 2 * eta) * table[s >> 1])) for s in range(16))
    print(f"mechanism majority eta={eta} rho=1 max|P - (eta + (1-2eta) maj)| = {dev:.1e}")
