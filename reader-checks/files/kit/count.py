from pages import *
from collections import defaultdict
import sys
extra=len(sys.argv)>1
N=720 if extra else 480
res=defaultdict(dict)
for name in (['screen','extend'] if extra else ['screen']):
    for line in open('qwen-'+name+'.jsonl'):
        r=json.loads(line);res[r['i']][r['edit']]=r['top'][1].strip()
assert len(res)==N and all(len(a)==3 for a in res.values())
ids=[];w=0
for p in items('new',N):
    x=res[p['i']]
    if x['base0']==x['base1'] and x['base0'] in p['digits']:
        ids.append(p['i']);w+=x['base0']!=p['digits'][p['t']]
print(N,len(ids),w)
if w<15 and not extra:
    Path('initial-count.json').write_text(json.dumps(dict(n=N,steady=len(ids),wrong=w)))
    Path('new.json').write_text(json.dumps(generate(),indent=1))
    sys.exit(15)
Path('count.json').write_text(json.dumps(dict(n=N,steadyIDs=ids,wrong=w)))
