"""CC0. Additional replication and clean-context control."""
from Design import *
def requests():
    check()
    old=json.loads(Path('earlier.json').read_text())
    for f in ['previous.json','current.json']:
        for p in json.loads(Path(f).read_text()).values():old+=p
    old.extend((d['x'],d['y']) for d in prepare())
    seen={tuple(sorted(v)) for v in old}
    assert len(seen)==544
    rng=random.Random(20261217330)
    bags={s:[] for s in ('same tens','same ones','opposed','aligned')}
    for a,b in combinations(range(10,100),2):
        if (a,b) not in seen:bags[stratum(a,b)].append((a,b))
    pairs=[p[::rng.choice((-1,1))] for group in bags.values() for p in rng.sample(group,48)]
    rng.shuffle(pairs)
    assert len(set(tuple(sorted(p)) for p in pairs)-seen)==192
    j=[r for r in jobs() if r['arm']=='B' and 97<=r['id']<=192]
    rng.shuffle(j)
    k=[dict(id=i,rev=o,arm='replicate',a=a,b=b,prompt=B.format(a,b)) for i,p in enumerate(pairs,289) for o in (0,1) for a,b in [p[::1-2*o]]]
    rng.shuffle(k)
    return j+k
