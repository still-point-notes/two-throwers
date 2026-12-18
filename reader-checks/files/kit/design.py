"""Reader experiment. Uses Python 3.12 standard library. No model outputs needed."""
import itertools,random
SEED=18122026031
READERS=['qwen','smol']
# Names are disjoint between stages. Within each pair one adds one letter.
PAIRS={'practice':'Ann Anna Rob Roby Kay Kaye Dan Dane Sam Sami Max Maxi Tim Timo Pat Pats'.split(),
       'test':'Ian Iana Leo Leon Eve Even Ray Raya Jon Jona Ben Beny Kim Kimi Ali Alia Tom Toma Ada Adam Eli Elia Jan Jane Mia Miah Gus Gust Meg Mega Lou Lous'.split()}
# alternatives for the two other rows and the neutral name control
FILL={'practice':'Ava Boe Cal Dee Fay Gia Hal Ivy Joy Ken Liz Moe Ned Ora Pia Ren Sue Tyz Ugo Vic Wyn Zoe Lana Fred Nell Sean Dean Sara Vera Dora Jude Mark Boyd Tess Emil Jack Neil Cora Mary Reed Reid'.split(),
      'test':'Amy Bob Cam Don Eva Fox Gil Hao Ida Jay Lea Mel Neo Ola Pam Rex Sky Ted Uri Val Wes Zac Eric Finn Nora Gina Gary Luke Mara Dina Bert John Ruth Iris Luis Clay Beth Noah Carl Zane Pete Rita Hugo Gale'.split()}
ARMS=('base','otherQ','secondQ','unrelated','named','repeat','generic','placebo')
def cases():
    rng=random.Random(SEED)
    for stage,nrep in [('practice',2),('test',4)]:
        pairs=list(zip(PAIRS[stage][::2],PAIRS[stage][1::2]))
        assert len(pairs)==4*nrep
        # Six instances per pair, three in each direction.
        layout=[(i,j,d) for i,j in itertools.permutations(range(4),2) for d in (False,True)]
        by_side={}
        for d in (False,True):
            xs=[(a,b) for a,b in pairs for _ in range(3)]
            rng.shuffle(xs)
            by_side[d]=xs
        ls=layout*nrep
        rng.shuffle(ls)
        for number,(i,j,d) in enumerate(ls,1):
            a,b=by_side[d].pop()
            assert b.startswith(a) and len(b)==len(a)+1
            target,lure=(a,b) if d else (b,a)
            used={a[0]}
            def unrelated(length=None):
                k=rng.choice([w for w in FILL[stage] if w[0] not in used and (length is None or len(w)==length)])
                used.add(k[0])
                return k
            rep=unrelated(len(lure))
            names=[target if k==i else lure if k==j else unrelated() for k in range(4)]
            foil=rng.choice([x for x in range(4) if x not in (i,j)])
            digits=rng.sample('123456789',4)
            yield dict(stage=stage,i=number,t=i,l=j,foil=foil,names=names,digits=digits,replace=rep)
def prompt(r,arm,rev):
    ns=r['names'][:]
    if arm=='unrelated':ns[r['l']]=r['replace']
    lines=[f'{a} has code {b}.' for a,b in zip(ns,r['digits'])]
    target=ns[r['t']];lure=lines[r['l']];placebo=lines[r['foil']]
    pre={'named':f'This sentence is irrelevant: {lure}\n',
         'repeat':f'This sentence is repeated: {lure}\n',
         'generic':'There is an irrelevant sentence. Ignore irrelevant information.\n',
         'placebo':f'This sentence is irrelevant: {placebo}\n'}.get(arm,'')
    q={'otherQ':f'Which code belongs to {target}?','secondQ':f'Give the code for {target}.'}.get(arm,f'What is the code for {target}?')
    return pre+' '.join(lines[::-1] if rev else lines)+f' {q} Reply with just the digit.'
def features(r):
    i,j=r['t'],r['l']
    return {'target_short':len(r['names'][i])<len(r['names'][j]),'target_early':i<2,
            'target_edge':i in (0,3),'lure_early':j<2,'lure_edge':j in (0,3),
            'before_lure':i<j,'adjacent':abs(i-j)==1}
def allprompts(stage):
    for c in cases():
        if c['stage']!=stage:continue
        for arm in ARMS:
            for rev in range(2):
                yield dict(stage=stage,i=c['i'],arm=arm,rev=rev,prompt=prompt(c,arm,rev))
if __name__=='__main__':
    from collections import Counter
    c=list(cases())
    assert len(c)==144
    for s in ('practice','test'):
        pool=[r for r in c if r['stage']==s]
        assert len({x['prompt'] for x in allprompts(s)})==len(pool)*16
        assert all(sum(features(r)[f] for r in pool)==len(pool)//2 for f in features(pool[0]))
        print(s,len(pool),'balanced')
    a,b=({n for r in c if r['stage']==s for n in r['names']+[r['replace']]} for s in ('practice','test'))
    assert not a&b,a&b
    print('Name-disjoint, all items distinct')
