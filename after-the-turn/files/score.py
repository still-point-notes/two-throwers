"""CC0 1.0. Offline scoring. Python 3.12, NumPy. No weights required."""
import json, hashlib, csv, random, sys
from collections import Counter
from pathlib import Path
import numpy as np
from Design import jobs, check, prepare
check()
answers=[json.loads(x) for x in Path('answers.jsonl').read_text().splitlines()]
book=jobs()
assert len(answers)==len(book)
R={}
for i,(r,s) in enumerate(zip(answers,book)):
    assert all(r[k]==v for k,v in s.items()) and r['answer']==''.join(r['words'])
    assert np.isfinite(r['digit_scores']).all() and len(r['tokens'])==2
    for t,w in zip(r['tokens'],r['words']):
        if w in '0123456789' and len(w)==1:assert t==15+int(w)
    r['row']=i
    R[r['arm'],r['id'],r['rev']]=r
assert len(R)==len(answers)
if '--extract' in sys.argv:
    v={}
    for j in range(0,len(answers),8):
        if answers[j]['arm'] in ('B','H','repeat'):
            m=np.load(f'signals/{j//8:03d}.npy')
            assert m.shape==(8,24,896)
            for i in range(8):v[j+i]=m[i].astype(float)
    traces={}
    for (a,i,o),q in R.items():
        if o or q['row'] not in v:continue
        x,y=[v[R[a,i,t]['row']] for t in (0,1)]
        cos=(x*y).sum(1)/(np.linalg.norm(x,axis=1)*np.linalg.norm(y,axis=1))
        assert np.abs(cos).max()<=1+1e-10
        traces[a+str(i)]=(1-cos).tolist()
    Path('probes.json').write_text(json.dumps(traces,sort_keys=True,indent=1)+'\n')
traces=json.loads(Path('probes.json').read_text())
assert len(traces)==592
def pair(a,i):
    p,q=[R[a,i,t] for t in (0,1)]
    assert (p['a'],p['b'])==(q['b'],q['a'])
    x,y=str(p['a']),str(p['b'])
    z=p['answer']
    if z not in (x,y) or q['answer'] not in (x,y):return 'outside',None
    if z!=q['answer']:return 'split',None
    other=x if z==y else y
    k=int(x[0]==y[0])
    m=[r['digit_scores'][k][int(z[k])]-r['digit_scores'][k][int(other[k])] for r in (p,q)]
    assert min(m)>=0
    return ('right' if int(z)>int(other) else 'wrong'),m
def count(a,I):
    c=Counter(pair(a,i)[0] for i in I)
    return {k:c[k] for k in ('right','wrong','split','outside')}
pr=range(1,97);test=range(97,289);core=range(97,193)
def cross(a,b,items=core):
    return dict(sorted(Counter(pair(a,i)[0]+' -> '+pair(b,i)[0] for i in items).items()))
def repeat():
    p=[(R['B',i,t],R['repeat',i,t]) for i in range(97,113) for t in (0,1)]
    return dict(calls=len(p),changed=sum(x['answer']!=y['answer'] for x,y in p),
     max_delta=max(float(np.abs(np.array(x['digit_scores'])-y['digit_scores']).max()) for x,y in p),
     max_cosine_change=max(float(np.abs(np.subtract(traces['B'+str(i)],traces['repeat'+str(i)])).max()) for i in range(97,113)))
def evaluate(ids,bad,risk):
    assert np.isfinite(risk).all()
    order=np.lexsort((ids,-risk))
    budget=len(ids)//5
    chosen=order[:budget]
    a=risk[bad];b=risk[~bad]
    auc=float(((a[:,None]>b)+.5*(a[:,None]==b)).mean()) if len(a)*len(b) else None
    return dict(audit=budget,caught=int(bad[chosen].sum()),auc=auc,review=ids[chosen].tolist())
def ridge(X,Y,x):
    sd=X.std(0)
    sd[sd<1e-12]=1
    z=(X-X.mean(0))/sd
    beta=np.linalg.solve(z.T@z+10*np.eye(z.shape[1]),z.T@(Y-Y.mean()))
    return (x-X.mean(0))/sd@beta+Y.mean()
a_sites=[3,1,6,0,2,12,4,5,16]
b_sites=[3,1,6,0,2,7,4,5,10]
rng=random.Random(32909)
def draw():
    assignment=rng.sample(range(24),24)
    return [np.sort([assignment[i] for i in sensors]) for sensors in [a_sites,b_sites]]
good,bad=draw()
more=[draw() for _ in range(100)]
def audit(a):
    def data(items):
        ids=np.array([i for i in items if pair(a,i)[1] is not None])
        y=np.array([pair(a,i)[0]=='wrong' for i in ids])
        margins=np.array([pair(a,i)[1] for i in ids])
        d=np.array([traces[a+str(i)] for i in ids])
        return ids,y,margins,d
    ip,Y,M,X=data(pr)
    ids,y,m,x=data(test)
    f=M.min(1)[:,None];g=m.min(1)[:,None]
    def predict(s):
        return ridge(X[:,s],Y,x[:,s])
    def zero(d):return d[:,good[1:]]-d[:,good[0:1]]
    preds={'weak':-g[:,0],'mean':-m.mean(1),'nine':predict(good),
       'changes':ridge(zero(X),Y,zero(x)),
       'bookmark':ridge(np.c_[zero(X),X[:,good[0]]],Y,np.c_[zero(x),x[:,good[0]]]),
       'other':predict(bad),'even':predict(np.rint(np.linspace(0,23,9)).astype(int)),
       'all':predict(np.arange(24)),'fitMargin':ridge(f,Y,g),
       'both':ridge(np.c_[f,X[:,good]],Y,np.c_[g,x[:,good]])}
    res={k:evaluate(ids,y,risk) for k,risk in preds.items()}
    perms=[[evaluate(ids,y,predict(s))['caught'] for s in layouts] for layouts in more]
    with open('risks-'+a+'.csv','w',newline='') as file:
        w=csv.writer(file);w.writerow(['id','wrong','margin_0','margin_1',*preds])
        for j,i in enumerate(ids):w.writerow([i,int(y[j]),*m[j],*[v[j] for v in preds.values()]])
    return dict(practice=count(a,pr),test=count(a,test),results=res,random=len(ids)//5*float(y.mean()),perms=perms)
data=dict(repeat=repeat(),prior={a:count(a,core) for a in ['B','neutral','true','false']},
   transitions={a+' to '+b:cross(a,b) for a,b in [('B','true'),('B','false'),('true','false'),('neutral','false'),('B','neutral')]},
   A=(good+1).tolist(),B=(bad+1).tolist(),audit={a:audit(a) for a in 'BH'})
with open('outcomes.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['id','stage','digit_group','first','second','wording','forward','reverse','outcome'])
    for v in prepare():
        i=v['id']
        for a in ('B','H','true','false','neutral','repeat'):
            if (a,i,0) in R:w.writerow([i,v['stage'],v['stratum'],v['x'],v['y'],a,R[a,i,0]['answer'],R[a,i,1]['answer'],pair(a,i)[0]])
Path('results.json').write_text(json.dumps(data,indent=1)+'\n')
for k,v in data.items():
    if k!='audit':print(k,v)
for a,d in data['audit'].items():
    print(a,d['practice'],d['test'],'random',d['random'])
    for k,v in d['results'].items():print(k,v['audit'],v['caught'],v['auc'])
    print('mean across 100 controls',np.array(d['perms']).mean(0))
