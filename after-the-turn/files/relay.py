"""After the two recordings. Score proposals without exposing results to either Qwen."""
from Design import *
check()
def load(path,j):
    obs=[json.loads(l) for l in Path(path).read_text().splitlines()]
    assert len(j)==len(obs)
    out={}
    for r,t in zip(obs,j):
        assert all(r[k]==v for k,v in t.items())
        if r['arm']!='B' or r['id']<=96:continue
        assert r['answer']==''.join(r['words'])
        out[r['id'],r['rev']]=r
    return out
blocks=jobs()
s=load('answers.jsonl',blocks)
b=load('large15.jsonl',[t for t in blocks if t['arm']=='B' and t['id']>96])
I=range(97,289)
def classify(rows,i):
    u,v=(rows[i,o] for o in range(2))
    a,h=str(u['a']),str(u['b'])
    if u['answer'] not in (a,h) or u['answer']!=v['answer']:return 'held'
    return 'right' if int(u['answer'])==max(u['a'],u['b']) else 'wrong'
pairs={i:(classify(s,i),classify(b,i)) for i in I}
def policy(idx):
    c=Counter(pairs[i][int(i in idx)] for i in I)
    return dict(right=c['right'],wrong=c['wrong'],held=c['held'],small=384,large=2*len(idx))
L={i for i in I if pairs[i][0]=='held'}
A={i for i in I if i not in L}
D=json.loads(Path('results.json').read_text())['audit']['B']['results']
audit=set(D['weak']['review'])
assert len(audit)==len(A)//5 and audit<=A
base=policy(L);primary=policy(L|audit);large=policy(set(I));large['small']=0
random_mean={k:base[k]+(large[k]-base[k])*len(audit)/len(A) for k in ['right','wrong','held']}
random_mean.update(small=384,large=primary['large'])
def matrix(items):return dict(sorted(Counter('/'.join(pairs[i]) for i in items).items()))
out=dict(small=policy(set()),large=large,heldOnly=base,weakAudit=primary,uniform=random_mean,
         joint=matrix(I),audited=matrix(audit),ids={i:list(pairs[i]) for i in I})
assert primary['right']+primary['wrong']+primary['held']==len(I)
Path('relay.json').write_text(json.dumps(out,indent=1)+'\n')
del out['ids'];print(out)
