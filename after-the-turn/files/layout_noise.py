"""CC0. Exploratory follow-up after detecting rank deficits at seven snapshots.
Exact rank by identical cases under signed coordinate permutations.
Noise and RMSE use double precision. Run with OPENBLAS_NUM_THREADS=1.
"""
from pathlib import Path
import json,itertools,numpy as np
from collections import Counter
from pulse_check import triangles,axes,neg,W,good,V,rank
X=np.asarray([np.asarray(x,dtype=float)/8.**t for t,x in enumerate(W)])
def report(a):
    return dict(min=float(a.min()),median=float(np.median(a)),max=float(a.max()),count=int(len(a)))
def loss(x):
    sig=np.linalg.svd(x.reshape(-1,x.shape[-3]*9,48),compute_uv=False)
    assert (sig[:,-1]>1e-9).all()
    return np.sqrt(np.mean(sig**-2,axis=1))
def move(v,k):
    w=list(v)
    if k==0:w[0]=-w[0]
    else:w[k-1],w[k]=w[k],w[k-1]
    return V.index(tuple(w))
gens=[[move(v,k) for v in V] for k in range(4)]
def orbit(S):
    found={S};todo=[S]
    while todo:
        s=todo.pop()
        for g in gens:
            t=tuple(sorted(g[i] for i in s))
            if t not in found:found.add(t);todo.append(t)
    return found
def first(s):
    Y=[];Z=[];raw=ref=None
    for t,w in enumerate(W):
        Y.extend(w[i] for i in s)
        Z.extend([a-8**t*b for a,b in zip(w[i],W[0][i])] for i in s)
        if t>=5 and raw is None and rank(Y)==48:raw=t+1
        if t>=6 and rank(Z)==47:
            # The one-dimensional missing direction is uniform at both starting times,
            # so every individual raw starting sensor sees the missing direction.
            assert rank(Z+[W[0][s[0]]])==48
            ref=t+1
            break
    assert ref is not None and raw is not None
    return raw,ref
allsets=set()
for tri in triangles:
    keys=sorted(set(axes)-set(tri))
    allsets.update(tuple(sorted(s)) for s in itertools.product(*[(i,neg(i)) for i in keys]))
assert len(allsets)==24576
obs=Counter();n=0;costs=[];paired=[]
while allsets:
    s=min(allsets);e=orbit(s);assert e<=allsets
    allsets-=e;n+=1
    a,b=first(s);obs[(a,b)]+=len(e)
    if a<=7:
        x=X[:7,s,:]
        costs.extend([float(loss(x)[0])]*len(e))
        if b<=7:
            for j in range(9):
                y=x-x.mean(axis=0)
                y[:,j]=x[:,j]
                paired.extend([float(loss(y)[0])]*len(e))
print('Orbits',n,'(minimum raw snapshots, minimum with one saved level)',sorted(obs.items()))
out={'orbits':n,'counts':[[a,b,v] for (a,b),v in sorted(obs.items())],
     'seven_raw':report(np.array(costs)),'seven_one_all_anchor_choices':report(np.array(paired))}
print(out)
g=X[:7,good,:]
refs={}
for k in range(1,10):
    vals={}
    for keep in itertools.combinations(range(9),k):
        h=g-g.mean(axis=0)
        h[:,keep,:]=g[:,keep,:]
        vals[keep]=float(loss(h)[0])
    refs[str(k)]=dict(**report(np.asarray(list(vals.values()))),best=[i+1 for i in min(vals,key=vals.get)])
out['original_layout_bookmarks']=refs
print('keeping 1 through 9',[(k,round(v['min'],3),round(v['max'],3), v['best']) for k,v in refs.items()])
Path('layouts.json').write_text(json.dumps(out,indent=1)+'\n')
