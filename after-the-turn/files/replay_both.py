"""CC0. Both relays. Derive the batches and raw scores again, including error ranks."""
from next_pairs import requests
from Design import *
def rows(f):return [json.loads(s) for s in Path(f+'.jsonl').read_text().splitlines()]
def index(f,expected):
    lines=rows(f)
    assert len(lines)==len(expected)
    d={}
    for r,e in zip(lines,expected):
        assert all(r[k]==v for k,v in e.items())
        assert ''.join(r['words'])==r['answer']
        if len(r['answer'])==2 and r['answer'].isdigit():
            assert r['tokens']==[int(t)+15 for t in r['answer']]
        if (r['arm']=='B' and r['id']>96) or r['arm']=='replicate':d[r['id'],r['rev']]=r
    return d
def evalpair(d,i):
    p,q=d[i,0],d[i,1]
    a,b=str(p['a']),str(p['b'])
    who=p['answer']
    if who!=q['answer'] or who not in (a,b):return 'held',None,None
    other=(a if who==b else b)
    n=next(k for k in range(2) if a[k]!=b[k])
    m=[r['digit_scores'][n][int(who[n])]-r['digit_scores'][n][int(other[n])] for r in [p,q]] if 'digit_scores' in p else [0,0]
    return ('right' if who>other else 'wrong'),min(m),sum(m)/2
def getlot(j):
    spec=[jobs(),requests()][j]
    s=index(['answers','replicate'][j],spec)
    l=index(['large15','again15'][j],[r for r in spec if (r['arm']=='B' and r['id']>96 and not j) or r['arm']=='replicate'])
    I=range(97+192*j,289+192*j)
    D={i:evalpair(s,i) for i in I}
    L={i:evalpair(l,i)[0] for i in I}
    hold={i for i in I if D[i][0]=='held'}
    acc=[i for i in I if i not in hold]
    sample=len(acc)//5
    seq={k:sorted(acc,key=lambda i:D[i][v]) for k,v in [('weak',1),('mean',2)]}
    def rate(T):
        c=Counter(L[i] if i in T else D[i][0] for i in I)
        return {k:c[k] for k in ['right','wrong','held']}|dict(small=384,large=len(T)*2)
    def results(R):
        return dict(routed=rate(hold|R),outcomes=dict(sorted(Counter(D[i][0]+'/'+L[i] for i in R).items())))
    control=json.loads(Path('recount.json').read_text())
    for k in seq:assert control[['original','replication'][j]][k]['ids']==seq[k][:sample]
    base=rate(hold)
    full=rate(set(I))|dict(small=0)
    out=dict(small=rate(set()),large=full,heldOnly=base,ids={i:(D[i][0],L[i]) for i in I},
             uniform={k:base[k]+(full[k]-base[k])*sample/len(acc) for k in ('right','wrong','held')}|dict(small=384,large=(len(hold)+sample)*2))
    for k in seq:
        out[k]=results(set(seq[k][:sample]))
        out[k]['ordered']=[[i,int(D[i][0]=='wrong')] for i in seq[k]]
    if not j:
        check=json.loads(Path('relay.json').read_text())
        for k in ('small','large','heldOnly','uniform'):assert out[k]==check[k]
        assert out['weak']['routed']==check['weakAudit'] and out['weak']['outcomes']==check['audited']
    else:out['fixed']=results(set(control['replication']['stream']['ids']))
    print(j,{k:v for k,v in out.items() if k not in ['ids','weak','mean']})
    for k in seq:
        print(k,out[k]['routed'],out[k]['outcomes'],[(t+1,i) for t,(i,w) in enumerate(out[k]['ordered']) if w])
    return out
if __name__=='__main__':
    check()
    Path('both.json').write_text(json.dumps([getlot(0),getlot(1)],indent=1)+'\n')
