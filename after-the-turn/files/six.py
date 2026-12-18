"""Post hoc follow-up to layout_noise.py. Compare all 84 choices, then vary the three middle cells."""
from pulse_check import good,F,M,adj,criterion,W,combinations
import numpy as np,json
from pathlib import Path
X=np.asarray([np.asarray(x,dtype=float)/8.**t for t,x in enumerate(W)])
def evaluate(J,k):
    v=X[:k,list(J)]
    Y=[]
    choices=list(combinations(range(9),6))
    for keep in choices:
        x=v-v.mean(axis=0)
        x[:,keep]=v[:,keep]
        Y.append(x.reshape(-1,48))
    sig=np.linalg.svd(Y,compute_uv=False)
    assert sig.min()>1e-9
    e=np.sqrt(np.mean(1/sig**2,axis=1))
    base=np.sqrt(np.mean(1/np.linalg.svd(v.reshape(-1,48),compute_uv=False)**2))
    fixed=next(i for i,t in enumerate(choices) if set(J[j] for j in t)==set(F))
    return dict(best=[n+1 for n in choices[e.argmin()]],mult=int(np.isclose(e.min(),e,rtol=1e-9).sum()),six=float(e[fixed]),best_error=float(e.min()),worst=float(e.max()),all=float(base),rank_six=int(sum(e<e[fixed]-1e-8)+1))
res={}
for k in range(7,11):
    r=evaluate(good,k)
    print(k,r)
    others=[evaluate(F+s,k) for s in combinations(M,3) if criterion(s)]
    assert len(others)==8
    assert all(np.isclose(row[key],r[key]) for row in others for key in ('six','best_error','worst','all','rank_six','mult'))
    res[k]=r
Path('six.json').write_text(json.dumps(res,indent=1)+'\n')
