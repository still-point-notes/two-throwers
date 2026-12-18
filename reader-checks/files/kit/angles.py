"""Offline contrast scores and operand-based check."""
from grade import *
from analyze import raw,ap,outcome
from ladders import cases,prompts
import re,itertools
def polar(f,r):
    x=(f-r)/2;y=(f+r)/2
    return dict(f=f,r=r,x=x,y=y,phase=math.degrees(math.atan2(abs(y),abs(x))) if x or y else None,small=-abs(x),choice=int(x<0) if x else None)
def polar_table(z):
    g=[r for r in z if r['choice'] is not None]
    return dict(held=len(z)-len(g),unresolved=sum(r['phase']==None for r in z),phase=budget(g,'phase'),margin=budget(g,'small'),overlap=compare(g,'phase','small'))
def archived(m):
    a={(d['i'],d['w'],d['o']):d for d in (json.loads(r) for r in open('fresh-'+m+'.jsonl'))}
    out=[]
    for i in range(1,101):
        p=a[i,'B',0];opts=p['a'],p['b'];correct=int(int(opts[0])<int(opts[1]))
        for w in ('B','X','BX'):
            contrast=[]
            for j in (0,1):
                diff=[]
                for k in w:
                    d=a[i,k,j];assert (d['a'],d['b'])==opts[::(-1)**j]
                    diff.append((d['first'][1]+d['afterA'][1])-(d['first'][2]+d['afterB'][2]))
                contrast.append(sum(diff))
            s=polar(*contrast)
            out.append(dict(i=i,m=m,method=w,a=opts[0],b=opts[1],correct=correct,bad=int(s['choice']!=correct),**s))
    save('numbers-angle-'+m,out)
    return {w:polar_table([r for r in out if r['method']==w]) for w in ['B','X','BX']}
def residues():
    z=[];out={}
    for split in ['paired','field']:
        for m in models:
            for d in readlog(m+'-'+split):
                if d['task']!='sum' or d['edit']!=('base' if split=='field' else 'base0'):continue
                codes=dict(re.findall(r'(\w+) has code (\d)\.',d['prompt']))
                a,b=re.search(r'code for (\w+) plus the code for (\w+)\?',d['prompt']).groups()
                u,v=codes[a],codes[b]
                residue=lambda s:sum(map(int,s))%9
                ans=token(d);valid=bool(re.fullmatch('[0-9]',ans))
                flag=(residue(u)+residue(v))%9!=residue(ans) if valid else None
                total=int(u)+int(v);assert 1<=total<=9
                z.append(dict(split=split,m=m,i=d['i'],u=u,v=v,ans=ans,valid=int(valid),flag=int(flag) if valid else None,total=total,bad=int(str(total)!=ans),diff=int(ans)-total if valid else None))
        for m in models+['all']:
            a=[r for r in z if r['split']==split and (m=='all' or r['m']==m)]
            g=[r for r in a if r['valid']]
            by9=[r['diff'] for r in g if not r['flag'] and r['bad']]
            assert all(e and e%9==0 for e in by9)
            out[split+'-'+m]=dict(invalid=len(a)-len(g),multiple=by9,**simple(g,[r for r in g if r['flag']]))
    save('remainders',z)
    return out
def four(m):
    f=raw(m,'new','lookup')
    z=[]
    for p in ap('new')[:480 if m=='qwen' else 48]:
        i=p['i'];d=f[i];a=outcome(p,'lookup',d)
        def center(r):
            s=[r['digits'][int(k)] for k in p['digits']]
            return [x-mean(s) for x in s]
        u,v=center(d['base0']),center(d['base1'])
        X,Y=[[(a+b*sgn)*.5 for a,b in zip(u,v)] for sgn in (1,-1)]
        j,k=sorted(range(4),key=lambda j:-X[j])[:2]
        aa=polar(u[j]-u[k],v[k]-v[j])
        assert math.isclose(aa['x'],X[j]-X[k],abs_tol=1e-10)
        norm=math.hypot(*X);move=math.hypot(*Y)
        z.append(dict(**a,lead=p['digits'][j],next=p['digits'][k],tie=int(aa['x']==0),small=aa['small'],phase=aa['phase'],flat=-norm,allAngle=math.degrees(math.atan2(move,norm)) if norm or move else None))
    save('four-values-'+m,z)
    out={}
    def summarize(g):
        ok=[r for r in g if None not in (r['phase'],r['allAngle'])]
        return dict(tied=sum(r['tie'] for r in g),unresolved=len(g)-len(ok),**{k:budget(ok,k) for k in ['small','phase','flat','allAngle','thin']},overlap=compare(ok,'phase','small'))
    if m=='qwen':
        out.update(all=summarize(z),steady=summarize([r for r in z if r['stable']]))
    out['first48']=summarize(z[:48])
    return out
def ladder(m):
    inp={(d['i'],d['edit']):d for d in (json.loads(row) for row in open(m+'-ladder.jsonl'))};assert len(inp)==72*26
    z=[];result={}
    for p in cases():
        i=p['i']
        def diff(r):
            a,b=r['AB'];return a-b
        def aligned(k):return diff(inp[i,k])*(1 if k.index('0')<k.index('1') else -1)
        for r in prompts(p):
            assert r['prompt']==inp[i,r['edit']]['prompt']
        for name,keys in [('bare',['01','10']),('four',[r['edit'] for r in prompts(p) if len(r['edit'])==4])]:
            scores=[aligned(k) for k in keys];toks=[token(inp[i,k]) for k in keys]
            a=polar(scores[0],-scores[-1]);v=a['choice'];base=int(scores[0]<0) if scores[0] else None
            risk=lambda x:sum((.5 if not y else int(y<0)!=x) for y in scores) if x is not None else None
            z.append(dict(**p,form=name,**a,bad=int(v!=p['key']),shuffle=risk(v),forward=base,baseBad=int(base!=p['key']),forwardShuffle=risk(base),
                          passes=len(keys),valid=sum(s in ['A','B'] for s in toks),A=sum(diff(inp[i,k])>0 for k in keys),B=sum(diff(inp[i,k])<0 for k in keys),rawA=toks.count('A'),rawB=toks.count('B'),first=toks[0]))
    save('angle-results-'+m,z)
    for form in ['bare','four']:
        for t in ['ratio','root','constant','all']:
            g=[r for r in z if r['form']==form and (t=='all' or r['task']==t)]
            s=polar_table(g);s['seats']={k:sum(r[k] for r in g) for k in ['passes','valid','A','B','rawA','rawB']}
            if form=='four':
                s['shuffle']=budget([r for r in g if r['choice'] is not None],'shuffle')
                s['forwardShuffle']=budget([dict(r,bad=r['baseBad']) for r in g if r['forward'] is not None],'forwardShuffle')
            result[form+'-'+t]=s
    return result
if __name__=='__main__':
    check('angles.sha256');check('four.sha256')
    if 'base' in sys.argv:
        dump('angle-archive',{m:archived(m) for m in models[:2]})
        dump('residues',residues())
        dump('four-angle',{m:four(m) for m in models})
    if 'new' in sys.argv:dump('angle-ladder',{m:ladder(m) for m in models[:2]})
