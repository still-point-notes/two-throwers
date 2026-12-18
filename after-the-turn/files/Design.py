"""CC0 1.0. Python 3.12. Study definitions. Run in this directory."""
import random,json,hashlib
from pathlib import Path
from itertools import combinations
from collections import Counter
SHA='f0a42bb979ca62b5e61f3bf924ab4b6a40aa091825ee7dcb4039949980ab81a8'
H='<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n<|im_start|>user\n'
T='<|im_end|>\n<|im_start|>assistant\n'
B='Which number is bigger, {} or {}? Reply with just the number.'
Q='Which is higher, {} or {}? Give only the number.'
def stratum(a,b):
    if a//10==b//10:return 'same tens'
    if a%10==b%10:return 'same ones'
    return 'opposed' if a%10>b%10 else 'aligned'
def prepare():
    past=json.loads(Path('earlier.json').read_text())
    for f in ('previous.json','current.json'):
        for vals in json.loads(Path(f).read_text()).values():past+=vals
    old={tuple(sorted(t)) for t in past}
    assert len(old)==len(past)==256
    rng=random.Random(20261217329)
    g={s:[] for s in ('same tens','same ones','opposed','aligned')}
    for a,b in combinations(range(10,100),2):
        if (a,b) not in old:g[stratum(a,b)].append((a,b))
    for x in g.values():rng.shuffle(x)
    items=[]
    for stage in ('practice','core','extra'):
        picks=[(s,group.pop()) for s,group in g.items() for j in range(24)]
        rng.shuffle(picks)
        for s,pair in picks:
            x,y=pair[::rng.choice((-1,1))]
            items.append(dict(id=len(items)+1,stage=stage,stratum=s,x=x,y=y))
    new={tuple(sorted([i['x'],i['y']])) for i in items}
    assert len(new)==288 and new.isdisjoint(old)
    return items
def jobs():
    items=prepare()
    assert json.loads(Path('pairs.json').read_text())==items
    rng=random.Random(622390)
    out=[]
    for arm in ('B','H','true','false','neutral','repeat'):
        batch=[]
        for v in items:
            if arm=='repeat' and not (97<=v['id']<=112):continue
            if arm in ('true','false','neutral') and v['stage']!='core':continue
            for rev in (0,1):
                a,b=(v['x'],v['y'])[::1-2*rev]
                prompt=(Q if arm=='H' else B).format(a,b)
                if arm in ('true','false','neutral'):
                    hint={'true':str(max(a,b)),'false':str(min(a,b)),'neutral':'00'}[arm]
                    prompt=f'Earlier guess (unverified): {hint}.\n'+prompt
                batch.append(dict(id=v['id'],rev=rev,arm=arm,a=a,b=b,prompt=prompt))
        rng.shuffle(batch)
        out+=batch
    assert len(out)==1760
    return out
def check():
    assert __debug__
    for line in Path('plan.sha256').read_text().splitlines():
        sha,f=line.split()
        assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
if __name__=='__main__':
    Path('pairs.json').write_text(json.dumps(prepare(),indent=1)+'\n')
    print(Counter(x['arm'] for x in jobs()))
