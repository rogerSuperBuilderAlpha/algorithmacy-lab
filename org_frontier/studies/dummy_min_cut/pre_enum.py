"""Pre-commit, no-PyPhi enumeration and predictions for FS-53 (dummy_min_cut)."""
import itertools, json, math, random, sys
from fractions import Fraction
sys.path.insert(0, '/workspace/fs52/repo')
from org_frontier.studies.dummy_voter_reducible.study import table_of, canon, dummies, nm, sets, p1, root

A, B, C, D = sets()
used = {(d['n'], canon(tuple(d['table']), d['n'])) for d in A + B}
pool = {}
for n, mx in ((4, 7), (5, 6)):
    for w in itertools.combinations_with_replacement(range(1, mx + 1), n):
        for q in range(1, sum(w) + 1):
            t = table_of(w, q)
            if not (0 < Fraction(sum(t), 2 ** n) < 1):
                continue
            dm = dummies(t, n)
            if not dm or n - len(dm) < 2:
                continue
            k = (n, canon(t, n))
            if k in used:
                continue
            cur = pool.get(k)
            if cur is None or (sum(w), w) < (sum(cur['w']), tuple(cur['w'])):
                pool[k] = dict(n=n, w=list(w), q=q, table=list(t), dummy=len(dm))
L = sorted(pool.values(), key=lambda d: (d['n'], nm(d['n'], d['w'], d['q'])))
for d in L:
    d['name'] = nm(d['n'], d['w'], d['q'])
    t, n = tuple(d['table']), d['n']
    keep = [i for i in range(n) if i not in dummies(t, n)]
    m = len(keep)
    red = tuple(t[sum(1 << keep[j] for j in range(m) if (y >> j) & 1)] for y in range(2 ** m))
    d['m'] = m; d['red'] = list(red); d['f_red'] = str(Fraction(sum(red), 2 ** m)); d['eta_red'] = root(red, m)
    d['pred'] = {}
    for e in (0.30, 0.45):
        if d['eta_red'] is not None and e > d['eta_red']:
            a = p1(red, m, e); f = sum(red) / 2 ** m
            d['pred'][str(e)] = a * math.log2(a / f)
        else:
            d['pred'][str(e)] = 0.0
print(len(L), sum(1 for d in L if d['n'] == 4), sum(1 for d in L if d['n'] == 5))

r = random.Random(53)
def pred_for(red, m, etas):
    eta_red = root(red, m); out = {}
    for e in etas:
        a = p1(red, m, e); f = sum(red) / 2 ** m
        if eta_red is not None and e > eta_red and a < f:
            out[str(e)] = a * math.log2(a / f)
        else:
            out[str(e)] = 0.0
    return eta_red, out
def depends_all(t, m): return not dummies(t, m)
three = {}
for tv in range(1, 255):
    t = tuple((tv >> x) & 1 for x in range(8))
    if depends_all(t, 3): three.setdefault(canon(t, 3), t)
T3 = sorted(t for t in three.values() if t[0] == 0)
hi=[t for t in T3 if sum(t)>4]; lo=[t for t in T3 if sum(t)<=4]; r.shuffle(hi); r.shuffle(lo); T3 = hi[:6]+lo[:6]; print('hi pool',len([t for t in T3 if sum(t)>4]))
E = []
ETAS_E = (0.30, 0.40, 0.45, 0.49)
for t3 in T3:
    pos = r.randrange(4)  # position of the dummy voter among 4
    keep = [i for i in range(4) if i != pos]
    t4 = tuple(t3[sum(1 << j for j, i in enumerate(keep) if (x >> i) & 1)] for x in range(16))
    assert dummies(t4, 4) == [pos]
    eta_red, pr = pred_for(t3, 3, ETAS_E)
    E.append(dict(name='rt3_%02x_d%d' % (sum(b << x for x, b in enumerate(t3)), pos), n=4, m=3, table=list(t4), red=list(t3), dummy=1, f_red=str(Fraction(sum(t3), 8)), eta_red=eta_red, pred=pr))
F = []
for d in L:
    eta_red, pr = pred_for(tuple(d['red']), d['m'], (0.45,))
    d['eta_red'], d['pred'] = eta_red, pr; F.append(d)
Rset = []
for dd in A + B:
    if dd['n'] > 4: continue
    t, n = tuple(dd['table']), dd['n']
    keep = [i for i in range(n) if i not in dummies(t, n)]; m = len(keep)
    red = tuple(t[sum(1 << keep[j] for j in range(m) if (y >> j) & 1)] for y in range(2 ** m))
    eta_red, pr = pred_for(red, m, (0.35, 0.40, 0.49))
    Rset.append(dict(name=dd['name'], n=n, m=m, table=list(t), red=list(red), dummy=n - m, f_red=str(Fraction(sum(red), 2 ** m)), eta_red=eta_red, pred=pr))
json.dump(dict(E=E, F=F, R=Rset), open('/workspace/fs53/fresh.json', 'w'))
def row(d, etas):
    return '| %s | %d | %d | %s | %s | %s |' % (d['name'], d['n'], d['m'], d['f_red'], 'none' if d['eta_red'] is None else '%.9f' % d['eta_red'], ' | '.join('%+.9f' % d['pred'][str(e)] for e in etas))
print('SET E', len(E)); [print(row(d, ETAS_E)) for d in E]
print('SET F', len(F)); [print(row(d, (0.45,))) for d in F]
print('SET R', len(Rset)); [print(row(d, (0.35, 0.40, 0.49))) for d in Rset]
