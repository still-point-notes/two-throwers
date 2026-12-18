"""CC0. Linear least squares with equal independent sensor noise at every sample.
SVD uses floating point. Exact ranks for these layouts are in pulse_check.py.
"""
import numpy as np
import json
from pathlib import Path
from pulse_check import good,bad,W,D
def raw(ms,layout,n):
    return np.array([np.asarray(m,dtype=float)[list(layout)]/8.**t for t,m in enumerate(ms[:n])])
def transform(Y,keep):
    # Project each zeroed channel onto the space orthogonal to the all-ones
    # time vector. This is sufficient for differences with the actual shared
    # first-sample noise. A retained channel has all its raw samples back.
    z=Y-Y.mean(axis=0,keepdims=True)
    z[:,keep]=Y[:,keep]
    return z.reshape(-1,Y.shape[-1])
def probe(ms,n):
    mat=raw(ms,good,n)
    result={}
    for label,keep in [('all',list(range(9))),('zero',[])]+[('keep'+str(i+1),[i]) for i in range(9)]:
        h=transform(mat,keep)
        s=np.linalg.svd(h,compute_uv=False)
        rank=int(sum(s>1e-10))
        size=h.shape[1]
        loss=None if rank<size else float(np.sqrt(np.mean(1/s**2)))
        result[label]=dict(rank=rank,rmse=loss)
        if label in ('all','keep1') and loss:
            # Repeat with an actual simulated noise array as a cross-check.
            rng=np.random.default_rng(19415+n)
            trials=rng.normal(size=(n,9,10000))
            fit=np.linalg.pinv(h,rcond=1e-12)@transform(trials,keep)
            observed=float(np.sqrt((fit**2).mean()))
            assert abs(observed/loss-1)<.04
            result[label]['sim']=observed
    return result
res={name+str(n):probe(ms,n) for name,ms,counts in [('average',D,[3,4,5]),('wave',W,[6,7,8,10])] for n in counts}
for k,d in res.items():print(k,[round(v['rmse'],4) if v['rmse'] else str(v['rank'])+' visible' for v in d.values()])
Path('noise.json').write_text(json.dumps(res,indent=1)+'\n')
