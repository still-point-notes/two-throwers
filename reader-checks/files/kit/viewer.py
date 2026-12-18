"""Compile results into a single offline HTML reading room. Python 3.12."""
from pathlib import Path
from html import escape
from prepare import load,read
import json,re
def rich(s):return re.sub(r'\*\*(.*?)\*\*',r'<b>\1</b>',escape(s))
def html(md):
    parts=[];nav=[];j=0
    for para in md.split('\n\n'):
        a=para.strip()
        if not a or a.startswith('# '):continue
        if a.startswith('## '):
            j+=1
            parts.append(f'<h2 id="sec{j}">'+rich(a[3:])+'</h2>')
            nav.append(f'<option value="sec{j}">'+rich(a[3:])+'</option>')
        elif a.startswith('|'):
            t=[]
            for i,r in enumerate(a.splitlines()):
                if i==1:continue
                tag='th' if i==0 else 'td'
                t.append('<tr>'+''.join(f'<{tag}>'+rich(v.strip())+f'</{tag}>' for v in r.split('|')[1:-1])+'</tr>')
            parts.append('<div class="scroller" tabindex="0"><table><thead>'+t[0]+'</thead><tbody>'+''.join(t[1:])+'</tbody></table></div>')
        else:parts.append('<p>'+rich(a)+'</p>')
    return ''.join(parts),''.join(nav)
def mirror_rows():
    bank={}
    for m in ['qwen','smol']:
        bank[m]={'hist':[],'new':[]}
        pairs={'hist':{int(r['i']):[r['a'],r['b']] for r in read('numbers-angle-'+m) if r['method']=='BX'},
               'new':{p['i']:[p['a'],p['b']] for p in load('ladder-pages')}}
        for p in read('mirror-scores-'+m):
            b=p['bank'];i=int(p['i']);f,r=map(float,(p['f'],p['aligned']));key=int(p['truth'])
            row=dict(i=i,group=p['group'],options=pairs[b][i],key=key,f=f,r=r)
            def correct(x):return int((x<0)==key) if x else -1
            assert correct(f+r)==int(p['avg']) and correct(f)==int(p['forward']) and correct(r)==int(p['reverse'])
            if p.get('priorsupport'):
                row['h']=[float(p[k+'support'])*(1 if f+r>0 else -1) for k in ['prior','other']]
                assert list(map(correct,row['h']))==[int(p[k]) for k in ['prior','other']]
            bank[m][b].append(row)
    return json.dumps(bank,separators=(',',':')).replace('<',r'\u003c')
def build():
    d={}
    bank=load('new');legs=load('sealed')
    for id in ['new-lookup-qwen','new-lookup-smol','new-sum-qwen','new-sum-smol','old-lookup-qwen','old-lookup-large','old-lookup-smol']:
        b,t,m=id.split('-')
        data=read('matrix-'+id)
        v={int(r['i']):float(r['two']) for r in read('voices-'+b+'-'+t)} if m=='smol' else {}
        x=[]
        for r in data:
            i=int(r['i']);p=(legs if b=='old' else bank)[i-1]
            q=p['names'][p['t']]+(' + '+p['names'][p['u']] if t=='sum' else '')
            x.append(dict(i=i,bad=int(r['bad']),stable=int(r['stable']),choice=r['a'],back=r['b'],key=r['key'],count=int(r['survive']),gap=float(r['gap']),orders=json.loads(r['orders']),ask=q,page=list(zip(p['names'],p['digits' if t=='lookup' else 'add'])),risk=v.get(i)))
        if id=='new-lookup-qwen':d['enlarged']=[r for r in x if r['stable']]
        d[id]=x[:48]
    md=Path('Reader-Checks.md').read_text()
    block,nav=html(md)
    src=Path('explorer.tpl').read_text().replace('%%DATA%%',json.dumps(d,separators=(',',':')).replace('<','\\u003c')).replace('%%DOC%%',block).replace('%%NAV%%',nav)
    style=Path('mirror-css.tpl').read_text()
    mirror=Path('mirror-view.tpl').read_text()
    opts='<option value="mirror">Babylonian step · explore</option>'
    js=Path('mirror-js.tpl').read_text().replace('%%MIRROR_ROWS%%',mirror_rows())
    src=src.replace('</style>',style+'</style>').replace('Study results</option>','Study results</option>'+opts).replace('<article>',mirror+'<article>').replace('</script></html>',';'+js+'</script></html>')
    Path('Reader-Checks.html').write_text(src)
if __name__=='__main__':build()
