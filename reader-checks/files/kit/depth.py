from outcomes import *
from angles import polar,archived
def cuts(z):
    specs={'four':4,'six':6,'dozen':12,'full':24}
    ans={k:defaultdict(list) for k in specs}
    for seed in range(60210,60410):
        r=random.Random(seed);cur=[];rss={k:[] for k in specs}
        for a in z:
            idx=[0]+r.sample(range(1,24),5)
            tail=[j for j in range(1,24) if j not in idx]
            idx+=random.Random(seed*100000+a['i']).sample(tail,6)
            idx+=[j for j in tail if j not in idx];assert sorted(idx)==list(range(24))
            row=dict(i=a['i'],bad=a['bad'])
            for k,n in specs.items():row[k]=max(sum(w[j] for j in idx[:n]) for w in a['changes'])
            for k,n in specs.items():rss[k].append((row[k]/n-row['full']/24)**2)
            cur.append(row)
        for k,n in specs.items():
            g=budget(cur,k)
            if g['auc']!=None:ans[k]['auc'].append(g['auc'])
            ans[k]['hits'].append(g['caught'])
            ans[k]['squared'].append(mean(rss[k]))
    out={}
    for k,v in ans.items():
        out[k]={q:mean(v[q]) for q in ['auc','hits'] if v[q]}
        out[k].update(range=lb(v['hits']),rmse=math.sqrt(mean(v['squared'])))
    return out
def cheapsets():
    out={}
    for path in sorted(Path('.').glob('matrix-*.csv')):
        st=path.stem[7:];z=[dict(i=int(d['i']),bad=int(d['bad']),steady=int(d['stable']),changes=[[int(u!=d['a']) for u in json.loads(d['orders'])]]) for d in csv.DictReader(open(path))]
        out[st]=cuts(z[:48])
        if st=='new-lookup-qwen':
            out['enlarged']=cuts([d for d in z if d['steady']])
            orig=load('perm')[st]['enlarged']['cheap']
            for k in ['four','six']:
                assert orig[k+'Hits']['avg']==out['enlarged'][k]['hits']
                assert orig[k]['avg']==out['enlarged'][k]['auc']
    dump('sample-cost',out)
def support_tests():
    check('support.sha256')
    repairs={(r['i'],r['edit']):r for r in readlog('smol-repair')}
    z=[];ret=defaultdict(dict);votes=defaultdict(dict)
    for m in models:
        for r in readlog(m+'-support'):
            idx=(r['i'],r['task'])
            if m=='smol':ret[idx][r['edit']]=token(r)
            else:votes[idx][m,r['edit']]=r
            p=load('repair-pages')[r['i']-1]
            assert r['prompt']==support.series(p,r['task'])[m!='smol'][r['edit']]
    for p in rebuild.bank():
        i=p['i']
        def ans(k):return token(repairs[i,k])
        def supportRisk(t,v):
            vv=list(votes[i,t].values());assert len(vv)==12
            w=[gap(r)/(1+gap(r)) for r in vv]
            return sum(z*(token(r)!=v) for z,r in zip(w,vv))/sum(w) if sum(w) else .5
        key=truth(p,'sum')
        a,b=ans('afirst'),ans('bfirst');c=ans('direct');x=add(one(a),one(b))
        row=dict(i=i,key=key,a=a,b=b,total=x,direct=c,base=ans('a'),valid=int(x!=None),bad=int(x!=key),directBad=int(c!=key),firstBad=int(ans('a')!=p['digits'][p['t']]),
            fixed=int(ans('a')!=p['digits'][p['t']]==a),broke=int(ans('a')==p['digits'][p['t']]!=a),firstRisk=supportRisk('a',ans('a')))
        for t,v in zip(['a','b','direct'],[a,b,c]):
            f=ret[i,t];assert list(f)==perms
            row[t+'Change']=[int(s!=v) for s in f.values()]
            row[t+'Moves']=sum(row[t+'Change'])
            row[t+'Risk']=supportRisk(t,v)
        row['partsRisk']=max(row['aRisk'],row['bRisk']);row['partsMoves']=max(row['aMoves'],row['bMoves'])
        row['changes']=[row['aChange'],row['bChange']]
        z.append(row)
    save('operand-results',z)
    target=[dict(r,bad=r['firstBad']) for r in z]
    n=sum(r['firstRisk']==max(v['firstRisk'] for v in z) for r in z)
    g=[r for r in z if r['valid']]
    o=dict(n=len(g),firstOnly=review(target,'firstRisk',9),allTied=review(target,'firstRisk',n),allAlternate=review(target,'firstRisk',48),
           samples=cuts(g),replay={t:sum(r[t+'Change'][0] for r in z) for t in ('a','b','direct')})
    for k,rows in [('rebuilt',g),('directSame',[dict(r,bad=r['directBad']) for r in g]),('directAll',[dict(r,bad=r['directBad']) for r in z])]:
        o[k]={w:budget(rows,w) for w in ['partsRisk','directRisk','partsMoves','directMoves']}
    dump('operand-warnings',o)
def mirrors(hints):
    check('mirror.sha256');out={}
    for m in models[:2]:
        if hints:h={(r['i'],r['edit']):r for r in map(json.loads,open(m+'-hint.jsonl'))}
        z=[]
        for bank,file in [('hist','numbers-angle-'+m),('new','angle-results-'+m)]:
            if bank=='new' and not Path(file+'.csv').exists():continue
            for r in csv.DictReader(open(file+'.csv')):
                if r.get('method','BX')!='BX' or r.get('form','four')!='four':continue
                i=int(r['i']);a=float(r['f']);b=-float(r['r']);k=int(r['correct' if bank=='hist' else 'key'])
                first=polar(a,-b)
                t='tie' if not a or not b else 'same' if (a>0)==(b>0) else 'split'
                if t=='same':assert first['choice']==int(a<0)
                row=dict(bank=bank,i=i,task=r.get('task','numbers'),group=t,f=a,aligned=b,truth=k,forward=val(int(a<0) if a else None,k),reverse=val(int(b<0) if b else None,k),avg=val(first['choice'],k))
                if bank=='new' and hints and first['x']:
                    for q in ['prior','other']:
                        def score(order):
                            item=h[i,q+order]
                            exp=r['a' if (first['x']>0)==(q=='prior') else 'b']
                            assert item['prompt'].startswith(f'A reader thought {exp} was bigger. ')
                            return item['AB'][0]-item['AB'][1]
                        second=polar(score('0123'),score('3210'))
                        row[q]=val(second['choice'],k);row[q+'support']=second['x']*(1 if first['x']>0 else -1)
                    row['initialSupport']=abs(first['x'])
                z.append(row)
        save('mirror-scores-'+m,[{k:a.get(k) for k in sorted(set().union(*(r.keys() for r in z)))} for a in z])
        for bank in ['hist','new']:
            for kind in ['same','split','tie','all']:
                g=[r for r in z if r['bank']==bank and (r['group']==kind or kind=='all')]
                if not g:continue
                d={q:stats([r[q] for r in g]) for q in ['forward','reverse','avg']}
                if hints and bank=='new':
                    a=[r for r in g if 'prior' in r]
                    if a:
                        d['different']=sum(r['other']!=r['prior'] and min(r['other'],r['prior'])>=0 for r in a)
                        d['initialSupport']=mean(r['initialSupport'] for r in a)
                        for q in ['prior','other']:
                            d[q]=dict(**stats([r[q] for r in a]),support=mean(r[q+'support'] for r in a),fixes=sum(r['avg']==0 and r[q]==1 for r in a),
                                breaks=sum(r['avg']==1 and r[q]==0 for r in a),kept=sum(r['avg']==r[q] for r in a))
                out[m+'-'+bank+'-'+kind]=d
    dump('mirror',out)
if __name__=='__main__':
    if 'depth' in sys.argv:cheapsets()
    if 'parts' in sys.argv:support_tests()
    if 'mirror' in sys.argv:mirrors(True)
    if 'hist' in sys.argv:mirrors(False)
