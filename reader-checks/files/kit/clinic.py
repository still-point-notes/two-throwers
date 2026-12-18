from pathlib import Path
from pages import questions, itertools, random, json
import statistics,hashlib,sys
def create(part):
    field=part=='field'
    if field:
        for line in Path('before-field.sha256').read_text().splitlines():
            h,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
    R=random.Random(280772+int(field))
    words=[c+v+d+'i' for c in ('BDGHKLMPT' if not field else 'CFJNRSVWX') for v in 'aeiou' for d in 'bdfgklmnprsvt']
    R.shuffle(words)
    out=[]
    for _ in range(1+int(field)):
        layouts=list(itertools.product(itertools.permutations(range(4),2),(False,True)));R.shuffle(layouts)
        for (t,l),short in layouts:
            root=words.pop();n=[None]*4
            n[t],n[l]=[root,root+'a'][::1 if short else -1]
            extra=[k for k in range(4) if k not in [t,l]]
            for k in extra:
                n[k]=next(x for x in reversed(words) if all(y is None or x[0]!=y[0] for y in n));words.remove(n[k])
            u=R.choice(extra)
            while True:
                d=R.sample(range(1,10),4)
                if d[t]+d[u]<9 and d[t]+1 not in d:break
            a=list(map(str,d))
            out.append(dict(i=len(out)+1,t=t,u=u,names=n,digits=a,add=a))
    return out
def capture():
    part=sys.argv[3]
    for p in create(part):
        for task in ['lookup','sum']:
            a=questions(p,task)[0]; d=p['digits'].copy();d[p['t']]=str(int(d[p['t']])+1)
            other=questions(dict(p,digits=d,add=d),task)[0]
            records=[]
            for f in ['base','front']:
                for k,prompt in [(f,a[f+'0'])]+([] if part=='field' else [(f+'R',a[f+'1']),(f+'T',other[f+'0'])]):
                    records.append(dict(i=p['i'],task=task,edit=k,prompt=prompt))
            yield records
def digits(s):return len(s)==1 and s in '0123456789'
def read(part,m):
    res={}
    for line in open(m+'-'+part+'.jsonl'):
        r=json.loads(line)
        res[r['task'],r['i'],r['edit']]=(r['top'][1].strip(),r['top'][2]-r['second'][2])
    return res
models=['qwen','smol','large']
tasks=['lookup','sum']
def prescribe():
    from collections import Counter
    maps={}
    for m in models:
        res=read('practice',m);assert len(res)==288
        for t in tasks:
            stats={}
            for f in ['base','front']:
                plus=same=joint=last=0;g=[];words=Counter()
                for p in create('practice'):
                    a,r,c=[res[t,p['i'],f+x] for x in ['','R','T']]
                    held=digits(a[0]) and a[0]==r[0]
                    changed=digits(a[0]) and digits(c[0]) and int(c[0])==int(a[0])+1
                    same+=held;plus+=changed;joint+=held and changed;g.append(a[1]);words[a[0]]+=1
                    last+=a[0]==p['digits'][-1]
                stats[f]=dict(plus=plus,same=same,joint=joint,last=last,mode=words.most_common(1)[0],median=statistics.median(g),cut=sorted(g)[4])
            best=max(stats,key=lambda x:stats[x]['joint'])
            a=stats[best]
            maps[m+'-'+t]=dict(form=best,hold=a['joint']<12 or a['mode'][1]>21.6,**stats)
    return maps
if __name__=='__main__':
    with open('prescriptions.json','x') as f:json.dump(prescribe(),f,indent=1)
