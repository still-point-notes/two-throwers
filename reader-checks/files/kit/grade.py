"""Pure Python recount. Run with assertions on from the kit directory."""
from pathlib import Path
from collections import Counter,defaultdict
from statistics import correlation,mean
import math, csv, json, random, hashlib,sys
import clinic,pages
from clinic import tasks,models
def check(name):
    for row in Path(name).read_text().splitlines():
        h,f=row.split(maxsplit=1)
        assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h,f
def load(path):
    return json.loads(Path(path+'.json').read_text())
def dump(path,s):
    Path(path+'.json').write_text(json.dumps(s,ensure_ascii=False,indent=1,allow_nan=False)+'\n')
def save(path,z):
    with open(path+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(z[0]));w.writeheader();w.writerows(z)
def token(r):return r['top'][1].strip()
def gap(r):return r['top'][2]-r['second'][2]
def readlog(name):
    for l in open(name+'.jsonl'):
        r=json.loads(l); assert gap(r)>=0 and len(r['digits'])==10
        yield r
def truth(p,t):
    return p['digits'][p['t']] if t=='lookup' else str(int(p['add'][p['t']])+int(p['add'][p['u']]))
def pct(d,x):
    return (sum(a<x for a in d)+sum(a==x for a in d)/2)/len(d)
def simple(z,sel):
    n=len(z);e=sum(r['bad'] for r in z);got=sum(r['bad'] for r in sel);k=len(sel)
    return dict(n=n,errors=e,right=k-got,caught=got,flags=k,expected=e*k/n if n else None,missed=e-got)
def midrank(v):
    result={};i=0
    for x,n in sorted(Counter(v).items()):
        result[x]=i+(n+1)/2;i+=n
    return [result[x] for x in v]
def rho(a,b):
    if len(set(a))<=1 or len(set(b))<=1:return None
    return correlation(midrank(a),midrank(b))
def auc(z,score):
    n=len(z);w=sum(x['bad'] for x in z)
    if not 0<w<n:return None
    ranks=midrank([x[score] for x in z])
    return (sum(y*x['bad'] for x,y in zip(z,ranks))-w*(w+1)/2)/(w*(n-w))
def top(z,score,k=None):
    if k is None:k=len(z)//5
    return sorted(z,key=lambda r:(-r[score],r['i']))[:k]
def budget(z,score,k=None):
    s=top(z,score,k)
    return {**simple(z,s),'auc':auc(z,score)}
def compare(z,a,b,k=None):
    key=lambda v:v['i']
    u={key(r) for r in top(z,a,k)};v={key(r) for r in top(z,b,k)}
    def count(ids):
        s=[r for r in z if key(r) in ids]
        e=sum(r['bad'] for r in s)
        return dict(errors=e,right=len(s)-e,missIDs=[r['i'] for r in s if r['bad']])
    return dict(a=a,b=b,onlyA=count(u-v),onlyB=count(v-u),both=count(u&v),rho=rho([r[a] for r in z],[r[b] for r in z]))
def lb(v):
    s=sorted(v);return [s[int((len(v)-1)*q)] for q in [.025,.975]]
def clinic_grade():
    check('doctor.sha256');check('doctor-test.sha256');check('extra.sha256');check('before-field.sha256')
    maps=load('prescriptions');assert maps==json.loads(json.dumps(clinic.prescribe()))
    rows=[];dist={};practice={};summary={};cpages=clinic.create('practice');fpages=clinic.create('field')
    assert not {n for p in cpages for n in p['names']}&{n for p in fpages for n in p['names']}
    for m in models:
        rr=clinic.read('practice',m);f=clinic.read('field',m);assert len(f)==192
        for t in tasks:
            info=maps[m+'-'+t];form=info['form']
            for o in ['base','front']:
                dist[m,t,o]=[rr[t,i,o][1] for i in range(1,25)]
                practice[m,t,o]=sum(rr[t,p['i'],o][0]==truth(p,t) for p in cpages)
            for p in fpages:
                i=p['i'];key=truth(p,t)
                a,g=f[t,i,'base'];b,h=f[t,i,'front'];v,x=f[t,i,form]
                tie=hashlib.sha256(f'{t}|{m}|{i}'.encode()).hexdigest()
                rows.append(dict(task=t,model=m,i=i,tie=tie,answer=v,gap=x,form=form,base=a,baseGap=g,front=b,frontGap=h,truth=key,bad=int(v!=key),baseBad=int(a!=key),frontBad=int(b!=key),
                                 hold=int(info['hold']),pulse=int(not clinic.digits(v) or x<=info[form]['cut']),personal=pct(dist[m,t,form],x),basePersonal=pct(dist[m,t,'base'],g),
                                 travel=pct(dist[m,'lookup','base'],g),last=p['digits'][-1]))
    assert len(rows)==288
    save('field-decisions',rows)
    def group(t):return [r for r in rows if r['task']==t]
    info=[]
    for t in tasks:
        for m in models:
            zz=[r for r in group(t) if r['model']==m]
            a=maps[m+'-'+t];b=a[a['form']]
            change=[r for r in zz if r['answer']!=r['base']]
            info.append(dict(task=t,model=m,layout=a['form'],held=a['hold'],normal=b['median'],cut=b['cut'],calibrated_right=practice[m,t,a['form']],base_right=sum(1-r['baseBad'] for r in zz),front_right=sum(1-r['frontBad'] for r in zz),chosen_right=sum(1-r['bad'] for r in zz),fixes=sum(r['baseBad'] and not r['bad'] for r in zz),breaks=sum(bool(r['bad']) and not r['baseBad'] for r in zz),
                quick=simple(zz,[r for r in zz if r['pulse']]),with_hold=simple(zz,[r for r in zz if r['pulse'] or r['hold']])))
    summary['maps']=info
    def sortlim(z,k):return sorted(z,key=lambda r:(r[k],r['tie']))
    def judge(z,k,n,bad='bad'):
        sel=sortlim(z,k)[:n];e=sum(r[bad] for r in z);c=sum(r[bad] for r in sel)
        return dict(k=n,caught=c,right=n-c,expected=n*e/len(z),errors=e,byReader={m:[sum(1-r[bad] for r in sel if r['model']==m),sum(r[bad] for r in sel if r['model']==m)] for m in models})
    def unique(z,k,a,b,bad):
        one={r['tie'] for r in sortlim(z,a)[:k]};two={r['tie'] for r in sortlim(z,b)[:k]}
        def counts(ids):
            e=sum(r[bad] for r in z if r['tie'] in ids);return [len(ids)-e,e]
        return dict(onlyPersonal=counts(one-two),onlyShared=counts(two-one),both=counts(one&two))
    for t in tasks:
        z=group(t)
        summary[t]={}
        for k in [28,20]:
            summary[t][k]={a:judge(z,a,k,'bad' if a in ['gap','personal'] else 'baseBad') for a in ['gap','personal','baseGap','basePersonal','travel']}
            summary[t][k].update(pair=unique(z,k,'personal','gap','bad'),plainPair=unique(z,k,'basePersonal','baseGap','baseBad'))
    z=group('sum')
    th={}
    for t in tasks:
        pool=sorted(x for m in models for x in dist[m,t,'base'])
        for kind in ['shared','personal']:
            key=kind+'_'+t
            cuts={m:(pool[14] if kind=='shared' else sorted(dist[m,t,'base'])[4]) for m in models}
            a=[dict(r,bad=r['baseBad']) for r in z]
            th[key]=dict(cuts=cuts,**simple(a,[r for r in a if r['baseGap']<=cuts[r['model']]]))
    summary['cutoffs']=th
    ordinary=[r for r in rows if r['pulse']]
    summary['quick']=simple(rows,ordinary)
    summary['with_holds']=simple(rows,[r for r in rows if r['pulse'] or r['hold']])
    for s,cond in [('quick',lambda r:r['pulse']),('with_holds',lambda r:r['pulse'] or r['hold'])]:
        summary[s]['matchedRandom']=sum(sum(x['bad'] for x in group(t) if x['model']==m)*sum(bool(cond(x)) for x in group(t) if x['model']==m)/48 for t in tasks for m in models)
    # Cluster bootstrap draws all six reader-task rows for a page together.
    ind={(t,i):[r for r in group(t) if r['i']==i] for t in tasks for i in range(1,49)}
    rng=random.Random(38122);d=[]
    for _ in range(2000):
        ids=rng.choices(range(1,49),k=48);diff=0
        for t in tasks:
            sample=[r for i in ids for r in ind[t,i]]
            diff+=sum(r['bad'] for r in sortlim(sample,'personal')[:28])-sum(r['bad'] for r in sortlim(sample,'gap')[:28])
        d.append(diff)
    summary['interval']=lb(d)
    dump('preflight',summary)
    return summary
def historic():
    s={}
    for m in ['qwen','smol']:
        a=[dict(i=int(d['i']),bad=int(d['wrong']),risk=int(d['risk']),thin=-float(d['gap']),stable=int(d['stable']),weak=-float(d['weak'])) for d in csv.DictReader(open(m+'-orders.csv'))]
        for name,z in [('all',a),('steady',[r for r in a if r['stable']])]:
            s[m+'-'+name]={k:budget(z,k) for k in ['risk','thin','weak']}|dict(comp=compare(z,'risk','thin'))
    dump('historic',s)
    return s
if __name__=='__main__':
    if 'historic' in sys.argv:
        for n,v in historic().items():print(n,v['risk'],v['thin']['caught'],v['comp'])
    if 'doctor' in sys.argv:
        s=clinic_grade();print([(t,s[t][28]['personal'],s[t][28]['gap']) for t in tasks],s['interval'])
