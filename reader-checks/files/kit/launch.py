from pathlib import Path
import sys,json
from pages import *
m,stage=sys.argv[2:4]
def capture():
    bank='old' if stage=='old24' else 'new'
    N=len(json.loads(Path('new.json').read_text()))
    if stage=='extend':N=720
    if stage=='full':
        steady=set(json.loads(Path('count.json').read_text())['steadyIDs'])
    for p in items(bank,48 if stage in ['old24','paired','sum24','lookup24'] else N):
        i=p['i']
        if stage=='extend' and i<=480:continue
        if stage=='full' and i>48 and i not in steady:continue
        for task in (['lookup','sum'] if stage=='paired' else ['sum'] if stage=='sum24' else ['lookup']):
            a,ps=questions(p,task)
            if stage in ['old24','sum24','lookup24','full']:x=ps
            elif stage in ['screen','extend']:x={k:a[k] for k in ['base0','base1','drop']}
            else:
                x={k:v for k,v in a.items() if m=='smol' or not k.startswith('front')}
                if m=='qwen' and task=='lookup':x={k:v for k,v in x.items() if k not in ['base0','base1','drop']}
            yield [dict(i=i,task=task,edit=k,prompt=v) for k,v in x.items()]
