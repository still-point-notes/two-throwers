from pathlib import Path
import json,csv
def read(s):return json.loads(Path(s+'.json').read_text())
r=read('results')
D=dict(both=read('both'),rep=read('recount'),r=r,noise=read('noise'),six=read('six'),relay=read('relay'))
c={}
for v in csv.DictReader(open('outcomes.csv')):
    if v['stage']!='core':continue
    i=int(v['id'])
    d=c.setdefault(i,dict(id=i,x=int(v['first']),y=int(v['second']),group=v['digit_group']))
    d[v['wording']]=[v[k] for k in ('forward','reverse','outcome')]
for l in Path('answers.jsonl').read_text().splitlines():
    t=json.loads(l)
    if t['id'] in c and t['arm']=='B' and t['rev']==0:c[t['id']]['prompt']=t['prompt']
assert len(c)==96
D['c']=list(c.values())
from html import escape
for v in D['c']:
    for key in ['B','true','false','neutral']:v[key]=[escape(word) for word in v[key]]
Path('After-the-Turn.html').write_text(Path('page.txt').read_text().replace('__DATA__',json.dumps(D,separators=(',',':')).replace('<',r'\u003c')))
