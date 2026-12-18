import itertools,json,random
from pathlib import Path
from design import PAIRS,FILL
old=json.loads(Path('sealed.json').read_text())
def generate():
    used={v for d in (PAIRS,FILL) for a in d.values() for v in a}|{v for p in old for v in p['names']}
    rng=random.Random(818273091)
    roots=[a+b+c for a in 'BCDFGHJKLMNPRSTVWZ' for b in 'aeiou' for c in 'bdklmnprstvxz' if a+b+c not in used and a+b+c+'a' not in used]
    rng.shuffle(roots)
    fill=roots[720:]
    pages=[]
    for block in range(15):
        layouts=list(itertools.product(itertools.permutations(range(4),2),[True,False]))*2
        rng.shuffle(layouts)
        for (t,l),short in layouts:
            i=len(pages)+1;root=roots[i-1];names=[None]*4
            names[t],names[l]=[root,root+'a'][::(1 if short else -1)]
            extra=[j for j in range(4) if j not in (t,l)]
            for j in extra:
                names[j]=rng.choice([x for x in fill if all(not y or x[0]!=y[0] for y in names)])
            digits=rng.sample('123456789',4);p=dict(i=i,names=names,digits=digits,t=t)
            if i<=48:
                ds=digits
                while True:
                    good=[j for j in extra if int(ds[j])+int(ds[t])<=9]
                    if good:break
                    ds=rng.sample('123456789',4)
                p.update(add=ds,u=rng.choice(good))
            pages.append(p)
    return pages
perms=[''.join(p) for p in itertools.permutations('0123')]
def items(bank,n):
    for p in (old if bank=='old' else generate())[:n]:
        yield p
def questions(p,task):
    names=p['names'];a=names[p['t']];add=task=='sum'
    if add:
        b=names[p['u']]
        forms=[f'What is the code for {a} plus the code for {b}?',f'What is the sum of the codes for {a} and {b}?',f'Add the codes for {a} and {b}.']
    else:forms=[f'What is the code for {a}?',f'Which code belongs to {a}?',f'Give the code for {a}.']
    rows=[f'{n} has code {d}.' for n,d in zip(names,p['add' if add else 'digits'])]
    def q(order,f=0,front=False):
        lines=[rows[int(j)] for j in order]
        lines.insert(0 if front else len(lines),forms[f])
        return ' '.join(lines)+' Reply with just the digit.'
    keys=[p['t']]+([p['u']] if add else [])
    near,=[j for j in range(4) if j not in keys and names[j][0]==a[0]]
    ctrl=next(j for j in range(4) if j not in keys+[near])
    alt=dict(drop=q('0123'.replace(str(near),'')),ctrl=q('0123'.replace(str(ctrl),'')))
    for k,o in enumerate(['0123','3210']):
        for f,name in enumerate(['base','otherQ','secondQ']):alt[name+str(k)]=q(o,f)
        alt['front'+str(k)]=q(o,front=True)
    return alt,{s:q(s) for s in perms}
if __name__=='__main__':
    with open('new.json','x') as f:json.dump(generate()[:480],f,indent=1)
