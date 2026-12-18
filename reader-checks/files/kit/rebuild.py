import random,itertools,json,sys
from pathlib import Path
from pages import questions
def bank():
    rng=random.Random(1881278)
    stems=[a+b+'u'+c for a in 'BCDGHJKLMPRSTVZ' for b in 'aeio' for c in 'dmksvbrtpl']
    rng.shuffle(stems)
    layouts=list(itertools.product(itertools.permutations(range(4),2),[True,False]))*2;rng.shuffle(layouts)
    for i,((t,l),short) in enumerate(layouts,1):
        w=stems.pop();ns=[None]*4;ns[t],ns[l]=[w,w+'a'][::1 if short else -1]
        extra=[k for k in range(4) if k not in (t,l)]
        for k in extra:
            ns[k]=next(j for j in reversed(stems) if all(x is None or j[0]!=x[0] for x in ns));stems.remove(ns[k])
        u=rng.choice(extra)
        while True:
            s=rng.sample('123456789',4)
            if int(s[t])+int(s[u])<=9:break
        yield dict(i=i,names=ns,t=t,u=u,digits=s,add=s)
def inputs(p,m):
    ns=p['names'];dd=p['digits'];i=p['i']
    q={'direct':questions(p,'sum')[0]['base0']}
    rows=[f'{n} has code {v}.' for n,v in zip(ns,dd)]
    for j,k in zip('ab',[p['t'],p['u']]):
        ask=f"What is the code for {ns[k]}?"
        q[j]=' '.join(rows+[ask])+' Reply with just the digit.'
        if m=='smol':q[j+'first']=' '.join([ask]+rows)+' Reply with just the digit.'
    q['digits']=f"What is {dd[p['t']]} plus {dd[p['u']]}? Reply with just the digit."
    return [dict(i=i,edit=k,prompt=v) for k,v in q.items()]
def capture():
    for p in bank():yield inputs(p,sys.argv[2])
if __name__=='__main__':
    data=list(bank());assert len(data)==48
    Path('repair-pages.json').write_text(json.dumps(data,indent=1))
