"""CC0. Independent rescore, using raw token IDs only for integer decisions."""
import csv,json,math
from pathlib import Path
from next_pairs import requests
from collections import Counter
from math import comb
def rows(f):return [json.loads(s) for s in Path(f+'.jsonl').read_text().splitlines()]
def load(f):return json.loads(Path(f+'.json').read_text())
test=rows('answers')
reps=rows('replicate')
jobs=requests()
assert len(jobs)==len(reps)==576
for obs,q in zip(reps,jobs):
    assert all(obs[k]==v for k,v in q.items())
def table(records):return {(r['id'],r['arm'],r['rev']):r for r in records}
def number(r):
    t,u=r['tokens']
    if 15<=t<=24 and 15<=u<=24:return 10*(t-15)+u-15
    return None
def measure(book,k,i):
    r,s=[book[i,k,j] for j in range(2)]
    assert (s['b'],s['a'])==(r['a'],r['b'])
    x,y=number(r),number(s)
    opts={r['a'],r['b']}
    if x not in opts or y not in opts:return 'outside',None,None
    if x!=y:return 'split',None,None
    z,=opts-{x}
    j=int(x//10==z//10)
    val=lambda n:n%10 if j else n//10
    diff=[t['digit_scores'][j][val(x)]-t['digit_scores'][j][val(z)] for t in (r,s)]
    return ('right' if x==max(opts) else 'wrong'),min(diff),sum(diff)/2
orig=table(test);new=table(reps)
control=[(orig[k],v) for k,v in new.items() if k[1]=='B']
assert len(control)==192
changes=sum(r['tokens']!=s['tokens'] for r,s in control)
movement=max(abs(x-y) for r,s in control for xx,yy in zip(r['digit_scores'],s['digit_scores']) for x,y in zip(xx,yy))
def summarize(records,arm,ids):
    m={i:measure(records,arm,i) for i in ids}
    cnt=Counter([t[0] for t in m.values()])
    settled={i for i in ids if m[i][1]!=None};wrong={i for i in settled if m[i][0]=='wrong'}
    n=len(settled);e=len(wrong);k=n//5
    res=dict(right=n-e,wrong=e,held=len(ids)-n,split=cnt['split'],outside=cnt['outside'],random=k*e/n)
    for pos,name in [(1,'weak'),(2,'mean')]:
        review=sorted(settled,key=lambda i:(m[i][pos],i))[:k]
        hits=len(wrong.intersection(review))
        prob=sum(comb(e,j)*comb(n-e,k-j) for j in range(hits,min(e,k)+1))/comb(n,k)
        res[name]=dict(reviews=k,ids=review,caught=hits,last=m[review[-1]][pos],randomTail=prob)
    return res,m
summary=load('results')
for a in ['B','true','false','neutral']:
    r,_=summarize(orig,a,range(97,193))
    assert all(summary['prior'][a][k]==r[k] for k in ['right','wrong','split','outside'])
for a in 'HB':
    t,_=summarize(orig,a,range(97,289))
    assert all(summary['audit'][a]['results'][k]['review']==t[k]['ids'] for k in ['weak','mean'])
    assert all(summary['audit'][a]['test'][k]==t[k] for k in ['right','wrong','split','outside'])
v,ms=summarize(new,'replicate',range(289,481))
thr=t['weak']['last']
flag=[i for i,(status,w,m) in ms.items() if w!=None and w<=thr]
v['stream']=dict(cut=thr,reviews=len(flag),caught=sum(ms[i][0]=='wrong' for i in flag),ids=flag)
out=dict(control=dict(n=len(control),changed=changes,largest_score_change=movement),original=t,replication=v)
Path('recount.json').write_text(json.dumps(out,indent=1)+'\n')
print(out)
# Verify the relay by direct comparison of the common token sequences.
big=table(rows('large15'))
L=load('relay')
for i in range(97,289):
    pair=[]
    for rr in (orig,big):
        p=rr[i,'B',0];q=rr[i,'B',1]
        sels=[number(p),number(q)]
        if sels==[max(p['a'],p['b'])]*2:pair.append('right')
        elif sels==[min(p['a'],p['b'])]*2:pair.append('wrong')
        else:pair.append('held')
    assert L['ids'][str(i)]==pair
print('Relay decisions, initial test margins, four guess conditions and replicate scored from token IDs.')
