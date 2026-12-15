
import itertools, json, random
from fractions import Fraction
def table_of(w,q):
    n=len(w); return tuple(int(sum(wi*((x>>i)&1) for i,wi in enumerate(w))>=q) for x in range(2**n))
def canon(t,n):
    best=None
    for p in itertools.permutations(range(n)):
        u=[0]*(2**n)
        for x in range(2**n):
            y=0
            for i in range(n):
                if (x>>i)&1: y|=1<<p[i]
            u[y]=t[x]
        u=tuple(u)
        if best is None or u<best: best=u
    return best
def dummies(t,n): return sum(all(t[x]==t[x^(1<<i)] for x in range(2**n)) for i in range(n))
old=json.load(open('/workspace/fs45/candidates.json'))
oldd={(d['n'],canon(tuple(d['table']),d['n'])) for d in old if d['dummy']>0}
print(len(oldd))
found={}
for n,mx in ((3,6),(4,6),(5,5)):
    for w in itertools.combinations_with_replacement(range(1,mx+1),n):
        for q in range(1,sum(w)+1):
            t=table_of(w,q); f=Fraction(sum(t),2**n)
            if not (0<f<1): continue
            if n==5 and dummies(t,n)==0: continue
            c=(n,canon(t,n))
            if c in oldd: continue
            cur=found.get(c)
            if cur is None or (sum(w),w)<(sum(cur['w']),tuple(cur['w'])): found[c]=dict(n=n,w=list(w),q=q,f=str(f),table=list(t),dummy=dummies(t,n))
L=list(found.values())
for d in L: d['name']="n%d_w%sq%d"%(d['n'],"".join(map(str,d['w'])),d['q'])
L.sort(key=lambda d:(d['n'],d['name']))
dum=[d for d in L if d['dummy']>0]; non=[d for d in L if d['dummy']==0]
r=random.Random(52)
dum3=[d for d in dum if d['n']<=4]; dum5=[d for d in dum if d['n']==5]
r.shuffle(dum5); dum5=sorted(dum5[:40],key=lambda d:d['name'])
non3=[d for d in non if d['n']==3]; non4=[d for d in non if d['n']==4]; r.shuffle(non4); non4=sorted(non4[:24],key=lambda d:d['name'])
print(len(dum3),len(dum5),len(non3),len(non),len(non4))
json.dump(dict(dummy=dum3+dum5,nondummy=non3+non4),open('/workspace/fs52/fresh.json','w'))
for k,v in (('DUMMY',dum3+dum5),('NONDUMMY',non3+non4)): print(k,len(v),' '.join(d['name']+('/d%d'%d['dummy'] if d['dummy'] else '') for d in v))
