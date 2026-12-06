"""Why ring phi is the same in every present state (prediction side, no PyPhi call).

Model: every node i is a noisy affine parity of the past state: next_i = (XOR over j in N_i of past_j) XOR b_i, flipped with chance q_i (0 < q_i < 1/2).
A is the n x n 0/1 matrix whose row i is N_i; b is the offset vector. A ring of copies is the matrix with N_i = {i-1} and b = 0.
Derivation (gauge argument): P(x | c) = product over i of (1 - q_i if x_i == (A c)_i XOR b_i, else q_i). If A is invertible let d = A^-1 (x XOR b). Then c -> c XOR d is a bijection
of past states that preserves the uniform distribution (which is what a cut replaces a severed input with) and turns every factor into the factor for the all-zero state.
So P_cut(x | c) = P_cut(0 | c XOR d) for every cut, and on the effect side P_cut(e | x) = P_cut(e XOR (A x XOR b) | 0). Therefore the specified cause state is c* = A^-1 (x XOR b),
the specified effect state is e* = A x XOR b, and every cut value, hence phi of the system, is the same in every present state. If A is singular the same argument works for every x with
x XOR b in the column space of A (the image); a state outside the image cannot be matched by any past state and has a different (lower) information.
"""
import zlib

import numpy as np

SEED = 20261201


def parity(v):
    return int(sum(v)) & 1


def matvec(A, c):
    return tuple(parity([A[i][j] & c[j] for j in range(len(c))]) for i in range(len(A)))


def rank_and_image(A):
    n = len(A)
    img = set()
    for c in range(2 ** n):
        cs = tuple((c >> j) & 1 for j in range(n))
        img.add(matvec(A, cs))
    return img


def invertible(A):
    n = len(A)
    return len(rank_and_image(A)) == 2 ** n


def solve(A, y):
    n = len(A)
    sols = []
    for c in range(2 ** n):
        cs = tuple((c >> j) & 1 for j in range(n))
        if matvec(A, cs) == tuple(y):
            sols.append(cs)
    return sols


def tpm(A, b, q):
    n = len(A)
    rows = []
    for idx in range(2 ** n):
        s = tuple((idx >> j) & 1 for j in range(n))
        a = matvec(A, s)
        rows.append([(1 - q[i]) if (a[i] ^ b[i]) == 1 else q[i] for i in range(n)])
    return rows


def ring_matrix(n):
    return [[1 if j == (i - 1) % n else 0 for j in range(n)] for i in range(n)]


def networks():
    rng = np.random.default_rng(SEED)
    nets = []

    def add(family, n, A, b, q, states="all", tag=""):
        nets.append(dict(family=family, n=n, A=[list(map(int, r)) for r in A], b=list(map(int, b)), q=[round(float(v), 4) for v in q], states=states, tag=tag))

    def rq(n):
        return rng.uniform(0.03, 0.45, size=n)

    for n in (3, 4, 5, 6):  # rings of copies, per-node noise, no offset
        for t in range(2):
            add("ring", n, ring_matrix(n), [0] * n, rq(n), states="all" if n <= 4 else ("sample8" if n == 5 else "sample4"), tag=f"ring{n}.{t}")
    for n in (3, 4, 5):  # rings with random offsets (some links invert)
        for t in range(2):
            add("ring_offset", n, ring_matrix(n), rng.integers(0, 2, size=n), rq(n), states="all" if n <= 4 else "sample8", tag=f"ringoff{n}.{t}")
    for n, count in ((3, 6), (4, 6), (5, 4)):  # random invertible
        got = 0
        while got < count:
            A = rng.integers(0, 2, size=(n, n))
            if invertible(A.tolist()):
                add("invertible", n, A, rng.integers(0, 2, size=n), rq(n), states="all" if n <= 4 else "sample8", tag=f"inv{n}.{got}")
                got += 1
    for n, count in ((3, 6), (4, 6), (5, 4)):  # random singular
        got = 0
        while got < count:
            A = rng.integers(0, 2, size=(n, n))
            if not invertible(A.tolist()):
                add("singular", n, A, rng.integers(0, 2, size=n), rq(n), states="all" if n <= 4 else "sample8", tag=f"sing{n}.{got}")
                got += 1
    return nets


def states_for(net, rng_seed=0):
    n = net["n"]
    allst = [tuple((i >> j) & 1 for j in range(n)) for i in range(2 ** n)]
    if net["states"] == "all":
        return allst
    k = int(net["states"][6:])
    r = np.random.default_rng(SEED + zlib.crc32(net["tag"].encode()))
    idx = sorted(r.choice(len(allst), size=k, replace=False).tolist())
    if 0 not in idx:
        idx[0] = 0
    return [allst[i] for i in sorted(set(idx))]


def in_image(net, x):
    y = tuple(int(x[i]) ^ int(net["b"][i]) for i in range(net["n"]))
    return y in rank_and_image(net["A"])


# Control: threshold hubs are not parity networks; their phi must depend on the present state
CONTROL_HUBS = [(2, 1, 0.1, 0.2), (2, 2, 0.1, 0.2), (3, 1, 0.1, 0.2), (3, 2, 0.1, 0.2), (3, 3, 0.1, 0.2), (3, 2, 0.25, 0.3), (4, 2, 0.1, 0.2), (4, 3, 0.1, 0.2)]
