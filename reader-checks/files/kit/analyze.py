"""Build all decision tables from logged measurements. Never calls a model."""
from grade import *
import functools
def by(z,k,v):
    return [r for r in z if r[k]==v]
def merge(z,*parts):
    for key,data in zip(z,parts):key.update(data)
def raw(m,bank,task):
    d=defaultdict(dict)
    fs=['sealed'] if bank=='old' else ['paired']
    if bank=='new' and task=='lookup' and m=='qwen':
        fs=['screen']+(['extend'] if Path('qwen-extend.jsonl').exists() else [])+fs
    for f in fs:
        for r in readlog(m+'-'+f):
            if r.get('task','lookup')!=task:continue
            if r['edit'].startswith(('wind','rain')):continue
            assert r['edit'] not in d[r['i']]
            d[r['i']][r['edit']]=r
    return d
@functools.lru_cache(None)
def ap(bank):return pages.old if bank=='old' else load('new')
def outcome(p,t,v):
    answer=truth(p,t)
    x,y=token(v['base0']),token(v['base1'])
    d=p['digits'] if t=='lookup' else p['add']
    return dict(i=p['i'],a=x,b=y,key=answer,bad=int(x!=answer),stable=int(x==y and (x in d if t=='lookup' else clinic.digits(x))),first=int(x==d[0]),last=int(x==d[-1]),gap=gap(v['base0']),thin=-gap(v['base0']),weak=-min(gap(v['base0']),gap(v['base1'])),samePage=int('add' not in p or p['digits']==p['add']))
def checkswap(z,key):
    f=br=0
    for r in z:
        a,b=r['bad'],r[key]!=r['key'];f+=a and not b;br+=not a and b
    return dict(fixes=f,breaks=br,net=f-br,changed=sum(r[key]!=r['a'] for r in z),**simple(z,[r for r in z if r[key]!=r['a']]))
def without(z):
    a=checkswap(z,'drop')
    if 'ctrl' in z[0]:a['control']=checkswap(z,'ctrl')
    return a
def baseOnly():
    data=defaultdict(dict)
    for f in ['screen']+(['extend'] if Path('qwen-extend.jsonl').exists() else []):
        for r in readlog('qwen-'+f):data[r['i']][r['edit']]=r
    z=[]
    for p in ap('new'):
        v=data[p['i']];assert len(v)==3
        a=outcome(p,'lookup',v)
        assert all(raw['prompt']==pages.questions(p,'lookup')[0][k] for k,raw in v.items())
        z.append(dict(**a,drop=token(v['drop']),near=int(a['a']==p['digits'][next(i for i,n in enumerate(p['names']) if i!=p['t'] and n[0]==p['names'][p['t']][0])])))
    assert [w['i'] for w in z if w['stable']]==load('count')['steadyIDs']
    save('screened',z)
    return {name:without(g) for name,g in [('all',z),('steady',by(z,'stable',1)),('lookMistake',by(z,'near',1)),('otherMistake',[r for r in z if r['bad'] and not r['near']])]}
def votes(mf,t,ps):
    def risk(v,x):
        w=[gap(u)/(1+gap(u)) for u in v]
        return sum(q*(token(o)!=x) for o,q in zip(v,w))/sum(w) if sum(w) else .5
    vals=[]
    for p in ps:
        i=p['i'];sets={m:mf[m][i] for m in models}
        v=sets['smol'];o=outcome(p,t,v)
        other=['otherQ0','otherQ1','secondQ0','secondQ1'];allk=['base0','base1']+other
        for m in models:
            for k in allk:assert sets[m][k]['prompt']==pages.questions(p,t)[0][k]
        def pull(ms,keys):
            return [sets[m][k] for m in ms for k in keys]
        for m in models:
            o[m+'4']=risk(pull([m],other),o['a'])
            if m!='smol':o[m+'6']=risk(pull([m],allk),o['a'])
        a=pull(['qwen','large'],allk)
        o['two']=risk(a,o['a']);o['equal']=mean(token(x)!=o['a'] for x in a)
        o['smolFirst']=int(token(v['front0'])!=o['key']) if 'front0' in v else -1
        vals.append(o)
    return vals
def rate(z,k):
    return budget(z,k)
def score_set(z,keys):
    return {k:rate(z,k) for k in keys}
def paired(bank,t):
    ps=ap(bank)[:48];mf={m:raw(m,bank,t) for m in models}
    z=votes(mf,t,ps)
    save('voices-'+bank+'-'+t,z)
    ref=['two','equal','smol4','qwen4','large4','qwen6','large6','thin']
    summary=dict(warnings=score_set(z,ref),same=score_set(by(z,'samePage',1),ref))
    for m in models:
        x=mf[m]
        summary[m]={k:sum(token(x[p['i']][k])==truth(p,t) for p in ps) for k in x[1] if k not in ['drop','ctrl']}
        if bank=='new':
            delrows=[dict(**outcome(p,t,x[p['i']]),drop=token(x[p['i']]['drop']),ctrl=token(x[p['i']]['ctrl'])) for p in ps]
            summary[m]['deletion']=without(delrows)
    if bank=='new':
        fo=[]
        for p in ps:
            a=mf['smol'][p['i']]
            target=truth(p,t);d=p['digits'] if t=='lookup' else p['add']
            for j in [0,1]:
                y=token(a['base'+str(j)]);x=token(a['front'+str(j)])
                last=d[-1] if j==0 else d[0]
                fo.append(dict(i=p['i'],order=j,key=target,old=y,new=x,last=last,improve=int(y!=target==x),breaks=int(y==target!=x)))
        save('placement-'+t,fo)
        summary['placement']=dict(n=len(fo),lastBase=sum(r['old']==r['last'] for r in fo),lastFront=sum(r['new']==r['last'] for r in fo),
            base=sum(r['old']==r['key'] for r in fo),front=sum(r['new']==r['key'] for r in fo),fixes=sum(r['improve'] for r in fo),breaks=sum(r['breaks'] for r in fo))
    return summary
def rawperm(m,bank,t):
    stage='old24' if bank=='old' else ('sum24' if t=='sum' else 'full' if m=='qwen' else 'lookup24')
    x=raw(m,bank,t)
    perm=defaultdict(dict)
    src=ap(bank)
    for r in readlog(m+'-'+stage):
        assert t==r['task'] and r['edit'] not in perm[r['i']]
        perm[r['i']][r['edit']]=r
    expected=set(range(1,49))
    if stage=='full':expected|=set(load('count')['steadyIDs'])
    assert set(perm)==expected
    blank=defaultdict(dict)
    for r in readlog(m+'-rest'):
        if (r['bank'],r['task'])==(bank,t):blank[r['i']][r['edit']]=r
    rows=[]
    for i in sorted(perm):
        p=src[i-1];b=x[i];d=perm[i];assert list(d)==pages.perms and p['i']==i
        assert b['base0']['prompt']==d['0123']['prompt'] and b['base1']['prompt']==d['3210']['prompt']
        a,forms=pages.questions(p,t)
        assert all(forms[k]==r['prompt'] for k,r in d.items())
        o=outcome(p,t,b);ans=o['a'];v=[token(d[k]) for k in pages.perms]
        survived=v.count(ans)
        drop=b.get('drop') or blank[i]['drop']
        assert drop['prompt']==a['drop']
        o.update(survive=survived,order=24-survived,fr=int(v[0]==ans),rr=int(v[-1]==o['b']),constant=int(len(set(v))==1),
                 drop=token(drop),remove=int(token(drop)!=ans),both=((24-survived)/24+(token(drop)!=ans))/2,blank='',rest=0,blankFirst=0,blankLast=0,orders=json.dumps(v))
        if i<=48:
            bz=blank[i]['blank'];v0=token(bz)
            dd=p['digits'] if t=='lookup' else p['add']
            o.update(blank=v0,rest=int(clinic.digits(v0) and v0==ans),blankFirst=int(v0==dd[0]),blankLast=int(v0==dd[-1]))
        rows.append(o)
    save('matrix-'+bank+'-'+t+'-'+m,rows)
    return rows
def intervals(z):
    sub=[by(z,'bad',k) for k in [0,1]]
    if not all(sub):return {}
    rng=random.Random(452123)
    a=[];b=[]
    for _ in range(2000):
        g=rng.choices(sub[0],k=len(sub[0]))+rng.choices(sub[1],k=len(sub[1]))
        v=auc(g,'order');a.append(v);b.append(v-auc(g,'thin'))
    return dict(auc=lb(a),diff=lb(b))
def cheap(z,keep=None):
    data=[(r['i'],r['bad'],[int(r['a']!=v) for v in json.loads(r['orders'])]) for r in z]
    if not 0<sum(u[1] for u in data)<len(data):return {}
    calc=[]
    for seed in range(60210,60410):
        rng=random.Random(seed);sample=[]
        for i,err,x in data:
            ii=rng.sample(range(1,24),5)
            a=x[0]+sum(x[k] for k in ii[:3])
            sample.append(dict(i=i,bad=err,four=a,six=a+x[ii[3]]+x[ii[4]]))
        calc.append(dict(seed=seed,**{k:auc(sample,k) for k in ['four','six']},**{k+'Hits':sum(r['bad'] for r in top(sample,k)) for k in ['four','six']}))
    if keep:save(keep,calc)
    return {k:dict(avg=mean(r[k] for r in calc),interval=lb([r[k] for r in calc])) for k in ['four','six','fourHits','sixHits']}
def distribution(z,details=False,keep=None):
    return dict(**score_set(z,['order','thin','weak','remove','both']),overlap=compare(z,'order','thin'),cheap=cheap(z,keep),
        fixed=sum(r['constant'] for r in z),fixedWrong=sum(r['constant'] and r['bad'] for r in z),
        replayForward=sum(not r['fr'] for r in z),replayReverse=sum(not r['rr'] for r in z),matched=score_set([r for r in z if r['fr'] and r['rr']],['order','thin']),
        interval=intervals(z) if details else {})
def rest_stats(z):
    z=z[:48];flagged=by(z,'rest',1)
    def delta(a):
        ids={r['i'] for r in a}
        return simple(z,[r for r in flagged if r['i'] not in ids])
    return dict(**simple(z,flagged),blankFirst=sum(x['blankFirst'] for x in z),blankLast=sum(x['blankLast'] for x in z),
        matchLast=sum(x['last'] for x in flagged),matchFirst=sum(x['first'] for x in flagged),
        beyondLast=delta(by(z,'last',1)),beyondBothSeats=delta([r for r in z if r['last'] or r['first']]),
        beyondK=delta(top(z,'order',len(flagged))),beyondFifth=delta(top(z,'order')),beyondAny=delta([r for r in z if r['order']>0]))
def perm(m,bank,t):
    z=rawperm(m,bank,t);full=z[:48];small=by(full,'stable',1)
    score=dict(all=distribution(full),steady=distribution(small),rest=rest_stats(full),same=score_set(by(full,'samePage',1),['order','thin']))
    if len(z)>48:
        s=by(z,'stable',1);assert len(s)==len(load('count')['steadyIDs']) and sum(a['bad'] for a in s)==load('count')['wrong']
        score['enlarged']=distribution(s,True,'subsamples')
        score['after48']=score_set([a for a in s if a['i']>48],['order','thin'])
    return score
def routing(data):
    rx=load('prescriptions');out={}
    for k,v in data.items():
        bank,t,m=k.split('-');a=rx[m+'-'+t]['base']
        choice='order' if a['last']>=12 or a['same']<18 else 'remove'
        out[k]=dict(route=choice,last=a['last'],same=a['same'],matched=v['all'][choice],both=v['all']['both'],order=v['all']['order'],remove=v['all']['remove'])
    return out
def transfer(v,d):
    out={}
    for name,series,minimum in [('order',[d['new-'+t+'-qwen']['all']['order'] for t in tasks],.9485714),('receiver',[v['new-'+t]['warnings']['two'] for t in tasks],570/572)]:
        r,s=series
        if None in [r['auc'],s['auc']]:
            out[name]=dict(passed=None);continue
        diffs=[a['caught']-a['expected'] for a in series]
        out[name]=dict(passed=s['auc']>=max(minimum,r['auc']) and s['auc']>.5 and diffs[1]>=diffs[0] and diffs[1]>0,ref=minimum,lift=diffs,aucs=[r['auc'],s['auc']])
    return out
if __name__=='__main__':
    check('lock.sha256')
    dump('deletion',baseOnly())
    v={b+'-'+t:paired(b,t) for b,t in [('old','lookup'),('new','lookup'),('new','sum')]}
    dump('receiver',v)
    if 'baseline' not in sys.argv:
        d={}
        for b,t,ms in [('old','lookup',models),('new','lookup',models[:2]),('new','sum',models[:2])]:
            for m in ms:
                d[b+'-'+t+'-'+m]=perm(m,b,t)
        dump('perm',d);dump('routing',routing(d));dump('transfer',transfer(v,d))
