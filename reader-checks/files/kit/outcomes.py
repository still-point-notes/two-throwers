"""Recount supplemental challenges. No model or external data access."""
from grade import *
from analyze import raw,ap
from pages import perms
from pathlib import Path
from statistics import median
import layouts,support,rebuild,re
def stats(z):
    return dict(n=len(z),R=z.count(1),W=z.count(0),H=z.count(-1))
def val(x,key):return -1 if x is None else int(x==key)
def one(t):return t if clinic.digits(t) else None
def add(a,b):return str(int(a)+int(b)) if a!=None and b!=None else None
def vote(xs):
    ys=[x for x,n in Counter(xs).items() if n>=2 and x!=None]
    if ys:return ys[0]
def audit_calc():
    check('rebuild.sha256');check('layouts.sha256')
    pp=load('repair-pages');assert pp==list(rebuild.bank())
    assert not {n for p in pp for n in p['names']}&{n for p in ap('new')+clinic.create('practice')+clinic.create('field') for n in p['names']}
    z=[]
    for m in models:
        records={(r['i'],r['edit']):r for r in readlog(m+'-repair')}
        extra={r['i']:r for r in readlog(m+'-confirm')} if m!='smol' else {}
        for p in pp:
            i=p['i'];keys=[p['digits'][k] for k in [p['t'],p['u']]]
            goal=str(sum(map(int,keys)))
            assert all(records[i,r['edit']]['prompt']==r['prompt'] for r in rebuild.inputs(p,m))
            def r(k):return records[i,k]
            def digit(k):return one(token(r(k)))
            c='first' if m=='smol' else ''
            a,b=digit('a'+c),digit('b'+c)
            x,y=digit('a'),digit('b')
            u=r('afirst') if m=='smol' else extra[i];assert u['prompt']==layouts.cols(p,'0123')[0]
            codes=dict(re.findall(r'([A-Z][a-z]+) has code (\d)\.',r('direct')['prompt']))
            t,v=re.search(r'code for (\w+) plus the code for (\w+)\?',r('direct')['prompt']).groups()
            parser=str(int(codes[t])+int(codes[v]))
            assert parser==goal
            row=dict(m=m,i=i,k1=keys[0],k2=keys[1],key=goal,a=a,b=b,ans=add(a,b),direct=digit('direct'),bare=digit('digits'),parser=parser,
                     rawDirect=token(r('direct')),rawA=token(r('a'+c)),rawB=token(r('b'+c)),orig=add(x,y),last=x,front=one(token(u)),gap=gap(r('a')),ca=int(a==keys[0]),cb=int(b==keys[1]))
            z.append(row)
    save('rebuilt',z);summary={}
    for m in models:
        g=[r for r in z if r['m']==m]
        rates={k:stats([val(r[k],r['key']) for r in g]) for k in ['ans','direct','bare','parser','orig']}
        kinds=Counter('invalid' if r['ans']==None else ('bothRight' if r['ca'] and r['cb'] else 'firstOff' if r['cb'] else 'secondOff' if r['ca'] else 'bothOff') for r in g)
        ctrl=Counter('fixed' if r['direct']!=r['key']==r['ans'] else 'broke' if r['direct']==r['key']!=r['ans'] else 'kept' if r['key']==r['ans'] else 'missed' for r in g)
        faulty=[r for r in g if r['key']==r['ans'] and not r['ca']*r['cb']]
        assert not any(r['ans']!=r['key'] and r['ca'] and r['cb'] for r in g)
        summary[m]=dict(**rates,kinds=kinds,changed=ctrl,accidental=len(faulty),swapped=sum(r['a']==r['k2'] and r['b']==r['k1'] for r in g),
                        invalidA=sum(r['a']==None for r in g),invalidB=sum(r['b']==None for r in g),
                        lookup={k:sum(r[k]==r['k1'] for r in g) for k in ['a','last','front']})
    pairs=[]
    for i in range(1,49):
        g=[r for r in z if r['i']==i];assert len(g)==3
        def pick(k):return vote([r[k] for r in g])
        pairs.append(dict(i=i,key=g[0]['key'],a=pick('a'),b=pick('b'),parts=add(pick('a'),pick('b')),totals=pick('ans'),direct=pick('direct')))
    summary['panel']={k:stats([val(p[k],p['key']) for p in pairs]) for k in ['parts','totals','direct']}
    save('sum-votes',pairs);dump('rebuilding',summary)
    return z
def panel():
    z=audit_calc()
    out={};allrows=[]
    for name in ['doctor','repair']:
        if name=='doctor':
            rows=[dict(i=int(r['i']),m=r['model'],k1=r['truth'],last=one(r['base']),front=one(r['front']),a=one(r['answer']),gap=float(r['baseGap'])) for r in csv.DictReader(open('field-decisions.csv')) if r['task']=='lookup']
        else:rows=z
        c={}
        for i in range(1,49):
            g=[v for v in rows if v['i']==i]
            assert [v['m'] for v in g]==models
            r={'cohort':name,'i':i,'key':g[0]['k1']}
            for k in ['last','front','a']:
                x=[v[k] for v in g];vv=vote(x)
                r[k+'Vote']=vv;r[k+'Joint']=x[0] if len(set(x))==1 else None
                for m,q in zip(models,x):r[k+m]=q
                r[k+'Odd']=next((m for m,q in zip(models,x) if q!=vv and q is not None),'') if vv is not None else ''
            c[i]=r;allrows.append(r)
        info={}
        for type in ['Vote','Joint']:
            for k in ['last','front','a']:
                fs=[val(r[k+type],r['key']) for r in c.values()]
                ref=[val(r['last'+type],r['key']) for r in c.values()]
                info[k+type]=dict(**stats(fs),moves=Counter(str(x)+'>'+str(y) for x,y in zip(ref,fs)),odd=Counter(r[k+'Odd'] for r in c.values()))
        for m in models:
            g=[r for r in rows if r['m']==m]
            info[m]=dict(last=sum(r['last']==r['k1'] for r in g),front=sum(r['front']==r['k1'] for r in g),chosen=sum(r['a']==r['k1'] for r in g),
                         fixes=sum(r['last']!=r['k1']==r['a'] for r in g),breaks=sum(r['last']==r['k1']!=r['a'] for r in g),
                         same=sum(r['last']==r['front'] for r in g))
            if m=='smol':
                gg=[dict(i=r['i'],bad=int(r['last']!=r['k1']),thin=-r['gap'],fixed=int(r['last']!=r['k1']==r['a']),broke=int(r['last']==r['k1']!=r['a'])) for r in g]
                info['thin']=review(gg,'thin',9)
        out[name]=info
    save('lookup-votes',allrows);dump('panels',out)
def review(z,s,k):
    a=top(z,s,k)
    fixed=sum(r['fixed'] for r in a);broke=sum(r['broke'] for r in a)
    return dict(**budget(z,s,k),fixed=fixed,broke=broke,net=fixed-broke,IDs=[r['i'] for r in a],tied=sum(r[s]==a[-1][s] for r in z),fixedOutside=sum(r['fixed'] for r in z)-fixed)
def placement():
    check('layouts.sha256');out={}
    for m in models[:2]:
        mat=list(csv.DictReader(open('matrix-new-lookup-'+m+'.csv')))[:48]
        fr={k:{(r['i'],r['edit']):r for r in readlog(m+'-'+k+'24')} for k in ['first','middle']}
        rec={int(r['i']):float(r['two']) for r in csv.DictReader(open('voices-new-lookup.csv'))}
        main=raw(m,'new','lookup');z=[];stats0=defaultdict(Counter);cells=[]
        for p,ref in zip(ap('new')[:48],mat):
            i=p['i'];key=p['digits'][p['t']];a=ref['a'];assert i==int(ref['i'])
            orig=json.loads(ref['orders'])
            look=next(j for j in range(4) if j!=p['t'] and p['names'][j][0]==p['names'][p['t']][0])
            sets=[]
            for j,o in enumerate(perms):
                x=[fr[t][i,o] for t in ['first','middle']]
                assert [r['prompt'] for r in x]==layouts.cols(p,o)[:2]
                vals=[token(r) for r in x]+[orig[j]]
                sets.append(vals)
                for k,s in zip(['first','middle','last'],vals):
                    v=stats0[k];v['total']+=1;v['right']+=int(s==key)
                    idx=p['digits'].index(s) if s in p['digits'] else -1
                    pos=o.find(str(idx))+1 if idx>=0 else 0
                    v['printed'+str(pos)]+=1
                    if s!=key:
                        v['errorPos'+str(pos)]+=1
                        if idx!=look and idx>=0:v['errorOther'+str(pos)]+=1
                    cells.append(dict(i=i,order=o,layout=k,reply=s,correct=int(s==key),printedPosition=pos,look=int(idx==look)))
            y=sets[0][0]
            z.append(dict(i=i,a=a,front=y,key=key,bad=int(a!=key),fixed=int(a!=key==y),broke=int(a==key!=y),
                          old=int(ref['order']),changed=int(a!=y),grid=sum(s!=a for v in sets for s in v),three=sum(s!=a for s in sets[0]),
                          replay=int(y!=token(main[i]['front0'])) if m=='smol' else -1,receiver=rec[i] if m=='smol' else -1,thin=float(ref['thin'])))
        assert len(z)==48 and len(cells)==3456
        save('layout-'+m,z);save('seats-'+m,cells)
        ks=['old','grid','three','thin']+(['receiver'] if m=='smol' else [])
        a=sum(r['changed'] for r in z)
        d=dict(seats=stats0,layout=review(z,'thin',48),compare=compare(z,'grid','old'),lastRight=48-sum(r['bad'] for r in z),frontRight=sum(r['front']==r['key'] for r in z))
        if m=='smol':
            d['replay']=sum(r['replay'] for r in z)
            d['maxTie']=review(z,'receiver',sum(r['receiver']==max(v['receiver'] for v in z) for r in z))
        for k in [9,a]:
            d[k]={key:review(z,key,k) for key in ks}
        out[m]=d
    dump('positions',out)
def nudge():
    out={}
    for m in models[:2]:
        a={(r['i'],r.get('path','base')):r for r in readlog(m+'-nudge')};assert len(a)==288
        z=[]
        for i in range(1,97):
            v=a[i,'base'];r=dict(i=i,gap=gap(v),base=token(v))
            for k in ('rain','wind'):
                b=a[i,k]
                assert b['prompt'].replace(b['extra']+' ','')==v['prompt']
                r[k]=token(b);r[k+'Flip']=int(r[k]!=r['base'])
            z.append(r)
        save('knife-'+m,z)
        z.sort(key=lambda r:(r['gap'],r['i']))
        result=[]
        for j in range(4):
            q=z[j*24:j*24+24]
            result.append(dict(min=q[0]['gap'],max=q[-1]['gap'],med=median(r['gap'] for r in q),rain=sum(r['rainFlip'] for r in q),wind=sum(r['windFlip'] for r in q)))
        def loss(k,fn):
            costs=[]
            for r in z:
                q=[t for t in z if t!=r]
                X=[fn(t['gap']) for t in q];Y=[t[k+'Flip'] for t in q];a,b=mean(X),mean(Y)
                slope=sum((x-a)*(y-b) for x,y in zip(X,Y))/sum((x-a)**2 for x in X)
                pred=min(1,max(0,b+slope*(fn(r['gap'])-a)))
                costs.append((pred-r[k+'Flip'])**2)
            return mean(costs)
        gt={int(r['i']):r for r in csv.DictReader(open(m+'-orders.csv'))}
        assert all(r['base']==gt[r['i']]['b'] for r in z)
        for j,bin in enumerate(result):bin['wrong']=sum(int(gt[r['i']]['wrong']) for r in z[j*24:j*24+24])
        out[m]=dict(bins=result,**{k:dict(sqrt=loss(k,math.sqrt),linear=loss(k,float)) for k in ['rain','wind']})
    dump('nudge',out);return out
if __name__=='__main__':
    if 'panel' in sys.argv:panel()
    if 'layout' in sys.argv:placement()
    if 'knife' in sys.argv:print(nudge())
