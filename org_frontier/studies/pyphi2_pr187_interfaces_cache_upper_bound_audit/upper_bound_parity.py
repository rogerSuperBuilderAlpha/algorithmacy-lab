"""Real mip_search=UPPER_BOUND vs EXACT parity at n=13..15 on PyPhi 2.0 (PR #187)."""
import os, time, json
os.environ["PYPHI_WELCOME_OFF"]="1"
import numpy as np, pyphi
from pyphi import substrate_generator as sg
pyphi.config.progress_bars=False
def ring(n, seed):
    rng=np.random.default_rng(seed+n)
    w=np.zeros((n,n))
    for i in range(n):
        w[i,(i+1)%n]=rng.uniform(0.8,1.4); w[(i+1)%n,i]=rng.uniform(0.3,0.9)
        w[i,i]=rng.uniform(0.5,1.0); w[i,(i+2)%n]=rng.uniform(0.1,0.5)
    return w
rows=[]; t0=time.perf_counter()
for n in (13,14,15):
    for seed in range(6):
        if time.perf_counter()-t0>480: break
        sub=sg.build_substrate("ising", ring(n, 700+seed))
        st=(1,)*n if seed<3 else tuple([1]*(n-2)+[0,1])
        res={}
        for mode in ("EXACT","UPPER_BOUND"):
            with pyphi.config.override(pyphi.iit4_2026, mip_search=mode):
                t=time.perf_counter(); s=pyphi.System(sub,st).sia(); dt=time.perf_counter()-t
            res[mode]=(float(s.phi), float(s.normalized_phi) if hasattr(s,"normalized_phi") else None, str(s.mip_search), dt)
        e,u=res["EXACT"],res["UPPER_BOUND"]
        rows.append({"n":n,"seed":seed,"phi_exact":e[0],"phi_ub":u[0],"rec":[e[2],u[2]],"t_exact":round(e[3],3),"t_ub":round(u[3],3),"agree":abs(e[0]-u[0])<1e-12,"ub_ge_exact":u[0]>=e[0]-1e-12})
        print(rows[-1], flush=True)
print(json.dumps({"n_checks":len(rows),"agree":sum(r["agree"] for r in rows),"ub_ge_exact":sum(r["ub_ge_exact"] for r in rows),"recorded_ok":all(r["rec"]==["EXACT","UPPER_BOUND"] for r in rows),"nonzero":sum(r["phi_exact"]>0 for r in rows)}))
from pathlib import Path
json.dump(rows, open(Path(__file__).parent/"results"/"upper_bound_parity_n13_15.json","w"), indent=1)
