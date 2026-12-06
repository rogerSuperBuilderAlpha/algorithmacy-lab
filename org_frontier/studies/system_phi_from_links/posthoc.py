"""POST-HOC correction, written after the run showed two cells off (3-of-3, q = 0.35).

The pre-registered rule in laws.py sorted by the score with an exact float comparison, and only then looked for ties.
In those two cells seven cuts have the same score (to 1e-16) and a float rounding of 1e-17 put a smaller-phi cut first.
PyPhi's stated rule is: smallest score, ties to the larger phi. Here ties in the score are taken within 1e-9, then the larger phi wins.
Nothing else is changed. Everything produced with this file is labelled post-hoc.
"""
from org_frontier.studies.system_phi_from_links.laws import TIE, cut_matrices, cut_phi


def predict_tol(m, k, p, q, mats=None):
    n = m + 1
    mats = mats or cut_matrices(n)
    rows = []
    for bits in mats:
        phi, cv, ev = cut_phi(m, k, p, q, bits)
        rows.append((phi / sum(bits), phi, bits, sum(bits)))
    low = min(r[0] for r in rows)
    near = [r for r in rows if r[0] - low <= TIE]
    top = max(r[1] for r in near)
    tied = [r for r in near if top - r[1] <= TIE]
    es = lambda b: (sum(1 for j in range(1, n) if b[j]), sum(1 for j in range(1, n) if b[j * n]))
    best = tied[0]
    cv, ev = cut_phi(m, k, p, q, best[2])[1:]
    return dict(phi=top, score=low, N=best[3], tied=["".join(map(str, r[2])) for r in tied], es_tied=sorted({es(r[2]) for r in tied}),
                cause=cv if k == m else None, effect=ev if k == m else None)
