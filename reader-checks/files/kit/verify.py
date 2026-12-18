"""Independent recount of result tables from prompts and highest scoring tokens.
Python standard library. This script imports no other project file. Run with assertions.
"""
import hashlib,itertools,json,sys,re,statistics,csv,math
from pathlib import Path
from collections import defaultdict,Counter
def load(n):return json.loads(Path(n+'.json').read_text())
def log(n):return list(map(json.loads,open(n+'.jsonl')))
def tok(r):return r['top'][1].strip()
def valid(x):return x in list('0123456789')
def gap(a):return a['top'][2]-a['second'][2]
def rows(s):return list(csv.DictReader(open(s+'.csv')))
def table(s):return {(v.get('task','lookup'),v['i'],v['edit']):v for v in log(s)}
def parse(s):
    pairs=re.findall(r'(\w+) has code (\d)\.',s)
    d=dict(pairs);assert len(pairs)==len(d)==4
    a=re.search(r'What is the code for (\w+)',s)[1]
    b=re.search(r'plus the code for (\w+)',s)
    return [k for k,_ in pairs],d,(a,b[1]) if b else (a,)
def score(p):
    _,d,n=parse(p['prompt'])
    return str(sum(int(d[k]) for k in n))
def keyseq(t):return range(1,t+1)
M=['qwen','smol','large']
T=['lookup','sum']
def ranks(z,ref,k=None):
    # z contains (ID, error indicator, score) with HIGH = review first.
    n=len(z);w=[a for _,e,a in z if e];good=[a for _,e,a in z if not e]
    if k==None:k=n//5
    risk=sorted(z,key=lambda r:(-r[2],r[0]))[:k]
    assert len(w)==ref['errors'] and len(good)==ref['n']-ref['errors']
    assert ref['caught']==sum(1 for _,e,a in risk if e) and ref['right']==k-ref['caught']
    assert abs(ref['expected']-len(w)*k/n)<1e-10
    if good and w:
        pairs=[int(a>b)+.5*int(a==b) for a in w for b in good]
        assert abs(statistics.mean(pairs)-ref['auc'])<1e-10
    else:assert ref['auc']==None
def digit(x):return x if valid(x) else None
def report(v):return dict(n=len(v),R=v.count(1),W=v.count(0),H=v.count(-1))
def describe(v,k):return -1 if v==None else int(v==k)
def majority(z):return next((x for x in z if x!=None and z.count(x)>=2),None)
def preflight():
    s=load('preflight');pred=load('prescriptions');n=0
    for task in T:
        z=[]
        for m in M:
            t=table(m+'-practice');v=table(m+'-field')
            joint={};gs={}
            for a in ['base','front']:
                j=0;g=[]
                for i in keyseq(24):
                    b,r,c=[t[task,i,a+h] for h in ('','R','T')]
                    assert score(b)==score(r) and int(score(b))+1==int(score(c))
                    j+=valid(tok(b)) and tok(b)==tok(r) and str(int(tok(b))+1)==tok(c)
                    g.append(gap(b))
                joint[a]=j;gs[a]=g
            choose='front' if joint['front']>joint['base'] else 'base'
            r=pred[m+'-'+task];assert choose==r['form']
            g=gs[choose];assert r[choose]['cut']==sorted(g)[4]
            assert r['hold']==(joint[choose]<12 or max(Counter(tok(t[task,i,choose]) for i in keyseq(24)).values())>=22)
            for i in keyseq(48):
                q=v[task,i,choose];e=gap(q);bad=tok(q)!=score(q)
                y=sum(1 if x<e else .5 if x==e else 0 for x in g)
                z.append((e,y,hashlib.sha256(f'{task}|{m}|{i}'.encode()).hexdigest(),bad))
                n+=1
        for k in [20,28]:
            for u,metric in enumerate(['gap','personal']):
                picked=sorted(z,key=lambda v:(v[u],v[2]))[:k]
                got=s[task][str(k)][metric]
                assert got['caught']==sum(t[3] for t in picked)
    print('Preflight prescriptions, cut points and review counts verified on',n,'reader-answers.')
def main(m,t):
    x=table(m+'-paired')
    if m=='qwen' and t=='lookup':x.update(table('qwen-screen'))
    return x
def second():
    v=load('receiver')
    for t in T:
        x={m:main(m,t) for m in M}
        u=[];d=[]
        for i in keyseq(48):
            sm=x['smol'][t,i,'base0']
            a=tok(sm);r=tok(x['smol'][t,i,'front0']);k=score(sm)
            w=0;opp=0
            for m in ['qwen','large']:
                for q in ['base0','base1','otherQ0','otherQ1','secondQ0','secondQ1']:
                    b=x[m][t,i,q];e=gap(b);h=e/(e+1)
                    w+=h
                    if tok(b)!=a:opp+=h
            u.append((i,a!=k,opp/w if w else .5));d.append((a!=k==r,a==k!=r))
        g=v['new-'+t]['warnings']['two']
        ranks(u,g)
        if t=='lookup':
            ids=sorted(u,key=lambda r:(-r[2],r[0]))[:9]
            assert sum(d[i-1][0] for i,_,_ in ids)==4 and sum(d[i-1][1] for i,_,_ in ids)==0
    print('Receiver verified from 12 individual scores per page on both paired tasks.')
def permutations():
    d=load('perm')
    for label,scorecard in d.items():
        bank,t,m=label.split('-')
        stem='old24' if bank=='old' else 'sum24' if t=='sum' else 'full' if m=='qwen' else 'lookup24'
        z=table(m+'-'+stem);x=table(m+'-sealed') if bank=='old' else main(m,t)
        group=[];n=48 if stem!='full' else 480
        for i in keyseq(n):
            base=x[t,i,'base0'];back=x[t,i,'base1']
            a=tok(base);k=score(base)
            names,ds,qs=parse(base['prompt'])
            steady=tok(back)==a and (a in ds.values() if t=='lookup' else valid(a))
            if i>48 and not steady:
                assert (t,i,'0123') not in z
                continue
            s=[]
            for idx in itertools.permutations('0123'):
                b=z[t,i,''.join(idx)]
                alt,dat,targets=parse(b['prompt'])
                assert dat==ds and targets==qs and alt==[names[int(j)] for j in idx]
                s.append(tok(b)!=a)
            group.append((i,int(a!=k),sum(s),-gap(base),steady))
        for key in ['all','steady','enlarged']:
            if key not in scorecard:continue
            p=[r for r in group if (r[0]<=48 or key=='enlarged') and (key=='all' or r[4])]
            if not p:continue
            for j,name in [(2,'order'),(3,'thin')]:ranks([(r[0],r[1],r[j]) for r in p],scorecard[key][name])
        print('Verified all 24 prompts, AUC and review totals for',label,len(group),'pages.')
def rebuild():
    result=load('rebuilding');s=load('panels')['repair']
    t={m:table(m+'-repair') for m in M}
    extra={m:table(m+'-confirm') for m in M if m!='smol'}
    a=defaultdict(list)
    for i in keyseq(48):
        votes=defaultdict(list)
        for m in M:
            rec=t[m]['lookup',i,'direct'];k=score(rec);v=parse(rec['prompt']);key=v[1][v[2][0]]
            def item(edit):return t[m]['lookup',i,edit]
            j='first' if m=='smol' else ''
            f=item('afirst') if j else extra[m]['lookup',i,'first']
            for form,u in [('front',f),('last',item('a')),('a',item('a'+j))]:
                assert score(u)==key
                q=digit(tok(u));votes[form].append(q);a[m,form].append(int(q==key))
            x,y=[digit(tok(item(q+j))) for q in 'ab']
            assert score(item('a'+j))==key and score(item('b'+j))==v[1][v[2][1]]
            sum2=None if x==None or y==None else str(int(x)+int(y))
            for form,u in [('ans',sum2),('direct',digit(tok(rec))),('bare',digit(tok(item('digits'))))]:a[m,form].append(describe(u,k))
            votes['B'].append(y);votes['totals'].append(sum2);votes['direct'].append(digit(tok(rec)))
        u=majority(votes['a']);w=majority(votes['B'])
        parts=str(int(u)+int(w)) if u and w else None
        for form in ['totals','direct','parts']:a['panel',form].append(describe(parts if form=='parts' else majority(votes[form]),k))
        for form in ['last','front','a']:
            vals=votes[form]
            a['layout',form+'Vote'].append(describe(majority(vals),key))
            a['layout',form+'Joint'].append(describe(vals[0] if len(set(vals))==1 else None,key))
    for (m,n),v in a.items():
        if m=='layout':assert all(s[n][j]==q for j,q in report(v).items())
        elif n in ['last','front','a']:assert sum(v)==result[m]['lookup'][n]
        else:assert result[m][n]==report(v)
    print('New confirmation, all three panels and addition checked from the four rows and lookup replies.')
def check_support():
    d=load('operand-warnings')
    sm=table('smol-repair');q=defaultdict(list);alt=defaultdict(list)
    for model in ('qwen','large','smol'):
        for z in log(model+'-support'):
            target=alt if model=='smol' else q
            target[z['i'],z['task']].append(z)
    risks=defaultdict(list);layout=[]
    for i in keyseq(48):
        def item(k):return sm['lookup',i,k]
        base=item('a');first=score(base)
        initial=tok(base)
        def outside(k,proposal):
            votes=q[i,k];assert len(votes)==12
            a=[1-1/(1+gap(r)) for r in votes]
            return sum(v for v,r in zip(a,votes) if tok(r)!=proposal)/sum(a) if sum(a) else .5
        lookup=outside('a',initial);direct=tok(item('direct'))
        want=score(item('direct'))
        aa,bb=[tok(item(s+'first')) for s in 'ab']
        layout.append((i,initial!=first,lookup,aa==first))
        calc=str(int(aa)+int(bb)) if valid(aa) and valid(bb) else None
        v=dict()
        for t,guess in [('a',aa),('b',bb),('direct',direct)]:
            assert len(alt[i,t])==24 and len({r['edit'] for r in alt[i,t]})==24
            for rec in alt[i,t]:
                assert score(rec)==score(item(t))
            v[t]=[outside(t,guess),sum(tok(r)!=guess for r in alt[i,t])]
        for j,end in enumerate(['Risk','Moves']):
            for prefix,risk in [('direct',v['direct'][j]),('parts',max(v['a'][j],v['b'][j]))]:
                w=prefix+end
                risks['directAll',w].append((i,direct!=want,risk))
                if calc!=None:
                    risks['directSame',w].append((i,direct!=want,risk))
                    risks['rebuilt',w].append((i,calc!=want,risk))
    for (group,k),p in risks.items():ranks(p,d[group][k])
    layout.sort(key=lambda item:(-item[2],item[0]))
    for g,k in [('firstOnly',9),('allTied',sum(item[2]==layout[0][2] for item in layout)),('allAlternate',48)]:
        r=d[g];ranks([u[:3] for u in layout],r,k)
        assert r['IDs']==[a[0] for a in layout[:k]]
        assert r['fixed']==sum(bad and ok for _,bad,x,ok in layout[:k])
        assert r['broke']==sum(not bad and not ok for _,bad,x,ok in layout[:k])
    print('Both operands, alternative votes, selective repairs and breaks verified.')
def check_grid():
    data=load('positions')
    for m in M[:2]:
        orig=main(m,'lookup')
        batch=[table(m+'-'+k) for k in ('first24','middle24','full' if m=='qwen' else 'lookup24')]
        raw=defaultdict(list)
        for i in keyseq(48):
            r=orig['lookup',i,'base0'];a=tok(r);wrong=a!=score(r)
            v=[]
            for source in batch:
                trial=[source['lookup',i,''.join(idx)] for idx in itertools.permutations('0123')]
                assert all(score(record)==score(r) for record in trial)
                v.append([tok(record)!=a for record in trial])
            for j,name in [(sum(map(sum,v)),'grid'),(sum(v[2]),'old'),(sum(block[0] for block in v),'three')]:
                raw[name].append((i,wrong,j))
        for name,g in raw.items():ranks(g,data[m]['9'][name])
    print('72 positions and orders checked from their question text for 48 pages per reader.')
def angles():
    r=load('angle-ladder');hh=load('mirror')
    for m in M[:2]:
        u=table(m+'-ladder');h=table(m+'-hint');ans=defaultdict(list)
        for form,pairs in [('bare',['01','10']),('four',[''.join(o) for o in itertools.permutations('0123')])]:
            records=[]
            for p in load('ladder-pages'):
                i=p['i'];t=p['task']
                def numeric(txt):
                    if txt in ['pi','e']:return getattr(math,txt)
                    if txt.startswith('sqrt('):return math.sqrt(int(txt[5:-1]))
                    if '/' in txt:
                        a,b=txt.split('/');return int(a)/int(b)
                    return float(txt)
                key=int(numeric(p['b'])>numeric(p['a']));assert key==p['key']
                gg=[]
                for s in pairs:
                    raw=u[t,i,s];a,b=raw['AB'];gg.append((a-b)*(1 if s.index('0')<s.index('1') else -1))
                    assert 'A = '+p['a' if s.index('0')<s.index('1') else 'b']+'.' in raw['prompt']
                x=gg[0]+gg[-1];y=gg[0]-gg[-1]
                if not x:continue
                records.append([i,int(x<0)!=key,math.degrees(math.atan2(abs(y),abs(x))),-abs(x),sum(.5 if a==0 else int(a<0)!=int(x<0) for a in gg)])
                if form=='four':
                    for q in ['prior','other']:
                        def f(k):
                            a,b=h[t,i,q+k]['AB'];return a-b
                        j=f('0123')-f('3210')
                        ans[q].append(describe(int(j<0) if j else None,key))
            v=r[m][form+'-all']
            for k,j in [('phase',2),('margin',3),('shuffle',4)]:
                if k in v:ranks([(d[0],d[1],d[j]) for d in records],v[k])
        for group in ('all','same','split','tie'):
            data=defaultdict(list)
            for p in load('ladder-pages'):
                i=p['i'];t=p['task'];key=p['key']
                def read(r):return r['AB'][0]-r['AB'][1]
                f=read(u[t,i,'0123']);b=-read(u[t,i,'3210'])
                sign='same' if f*b>0 else 'split' if f*b<0 else 'tie'
                if group not in ('all',sign):continue
                def outcome(x):return describe(int(x<0) if x else None,key)
                for k,v in [('forward',f),('reverse',b),('avg',f+b)]:data[k].append(outcome(v))
                if f+b:
                    for q in ['prior','other']:
                        prompt='A reader thought '+p['a' if (f+b>0)==(q=='prior') else 'b']+' was bigger. '
                        for seq in ('0123','3210'):assert h[t,i,q+seq]['prompt']==prompt+u[t,i,seq]['prompt']
                        v=read(h[t,i,q+'0123'])-read(h[t,i,q+'3210'])
                        data[q].append(outcome(v));data[q+'base'].append(outcome(f+b))
            if not data:continue
            ref=hh[m+'-new-'+group]
            for k in ('forward','reverse','avg'):assert report(data[k])==ref[k]
            for q in ('prior','other'):
                if not data[q]:continue
                transitions=Counter(zip(data[q+'base'],data[q]))
                assert ref[q]['fixes']==transitions[0,1] and ref[q]['breaks']==transitions[1,0]
                assert ref[q]['kept']==transitions[0,0]+transitions[1,1]
            if 'different' in ref:assert ref['different']==sum({j,k}=={0,1} for j,k in zip(data['prior'],data['other']))
        for k,j in ans.items():
            assert all(hh[m+'-new-all'][k][n]==q for n,q in report(j).items())
        print('Paired signs, A/B score, hint outcome, shuffled labels and numeric keys verified for',m)
if __name__=='__main__':
    for path in sorted(Path('.').glob('*.sha256')):
        for ln in path.read_text().splitlines():
            h,f=ln.split(maxsplit=1);assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h,f
    print('All plan and configuration checksums match.')
    preflight();second()
    if 'base' not in sys.argv:permutations()
    if 'all' in sys.argv:rebuild();check_grid();check_support();angles()
