
import itertools, json, math, sys
from fractions import Fraction
sys.path.insert(0,'/workspace/fs52')
exec(open('/workspace/fs52/pre_enum.py').read().split("old=json.load")[0])
old=json.load(open('/workspace/fs45/candidates.json')); fresh=json.load(open('/workspace/fs52/fresh.json'))
for d in old: d['name']='n%d_w%sq%d'%(d['n'],''.join(map(str,d['w'])),d['q'])
D=[d for d in old if d['dummy']>0]+fresh['dummy']
def reduce_(d):
    n=d['n']; t=d['table']; keep=[i for i in range(n) if not all(t[x]==t[x^(1<<i)] for x in range(2**n))]
    m=len(keep); r=[]
    for y in range(2**m):
        x=0
        for j,i in enumerate(keep):
            if (y>>j)&1: x|=1<<i
        r.append(t[x])
    return m,tuple(r)
def p1(t,n,e): return sum(t[x]*e**bin(x).count('1')*(1-e)**(n-bin(x).count('1')) for x in range(2**n))
def ii(p,u): return p*(math.log2(p/u)+1) if p>0 else 0.0
def gap(t,n,e):
    a,f=p1(t,n,e),sum(t)/2**n; return ii(a,f)-ii(1-a,1-f)
def root(t,n):
    prev,k=1e-6,1
    while prev<0.5-1e-4:
        cur=min(1e-6+k*1e-4,0.5-1e-9)
        if gap(t,n,cur)>0:
            lo,hi=prev,cur
            while hi-lo>1e-13:
                m=(lo+hi)/2; lo,hi=(lo,m) if gap(t,n,m)>0 else (m,hi)
            return hi
        prev,k=cur,k+1
seen={}
for d in D:
    m,t=reduce_(d)
    f=Fraction(sum(t),2**m)
    if m<2 or not (Fraction(1,2)<f<1): continue
    c=(m,canon(t,m))
    if c in seen: seen[c]['from'].append(d['name']); continue
    seen[c]=dict(m=m,table=list(c[1]),f=str(f),from_=None,**{'from':[d['name']]})
R=list(seen.values())
for i,r in enumerate(R):
    r['name']='r%d_f%s_%d'%(r['m'],r['f'].replace('/','o'),i+1); r['eta_star']=root(tuple(r['table']),r['m'])
json.dump(R,open('/workspace/fs52/reduced.json','w'))
for r in R: print('| %s | %d | %s | %.9f | %.9f | %.9f | %s |'%(r['name'],r['m'],r['f'],r['eta_star'],r['eta_star']-5e-6,r['eta_star']+5e-6,', '.join(r['from'])))
print(len(R),len(D))
