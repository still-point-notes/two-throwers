from pathlib import Path
from xml.etree import ElementTree as Et
import csv,json,math,re,hashlib,zipfile
from itertools import combinations
def gather():
    out=[];nav=[]
    for j,file in enumerate(sorted(Path('.').glob('0*.svg')),1):
        s=file.read_text();root=Et.fromstring(s);ns='{http://www.w3.org/2000/svg}'
        title=root.find(ns+'title').text
        if j in (1,2):
            points=[(float(g[1].attrib['cx']),float(g[1].attrib['cy']),g[1].attrib['fill']) for g in root.iter(ns+'g') if g.get('class')=='observation']
            assert len(points)==(192 if j==1 else 48)
            assert min(math.dist(a[:2],b[:2]) for a,b in combinations(points,2))>(16.5 if j==1 else 18.7)
            names=['qwen-orders','smol-orders'] if j==1 else ['fresh-receiver']
            for i,name in enumerate(names):
                d=list(csv.DictReader(open('data/'+name+'.csv')))
                gt=sorted([(round(73+44*float(r['survive']) if j==1 else 82+1036*float(r['weighted']),3),int(r['wrong'])) for r in d])
                assert gt==sorted((x,int(c=='#CF5418')) for x,y,c in points[i*96:(i+1)*96])
        if j==3:
            d=json.load(open('data/Rain.json'))
            assert all(sorted(x['first'].split('. '))==sorted(x['last'].split('. ')) for x in d)
        s=s.replace('id="ti"',f'id="t{j}"').replace('id="de"',f'id="d{j}"').replace('aria-labelledby="ti de"',f'aria-labelledby="t{j} d{j}"')
        out.append(f'<section id="fig{j}">'+s+'</section>')
        nav.append(f'<a href="#fig{j}">{j:02d} &nbsp; {title}</a>')
    assert len(out)==6
    body="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Six pictures · Readers and geometry</title>
<style>
*{box-sizing:border-box} body{margin:0;background:#e8eeed;color:#102F42;font:15px Arial,sans-serif}nav{position:sticky;top:0;overflow:auto;display:flex;background:#102f42;padding:0 max(10px, (100% - 1200px)/2);scrollbar-width:thin}a{flex:auto;text-align:center;color:white;text-decoration:none;white-space:nowrap;padding:18px 14px}a:hover,a:focus{background:#235475}section{max-width:1200px;margin:30px auto;scroll-margin-top:80px}svg{width:100%;height:auto;display:block}g.observation:hover circle{stroke:#172f43;stroke-width:3} @media print{@page{size:A4 landscape;margin:8mm}nav{display:none}section{break-inside:avoid;break-after:page;margin:0 auto;height:192mm}section:last-of-type{break-after:auto}svg{width:100%;height:100%}}
</style><nav aria-label="Plates">"""+''.join(nav)+'</nav><main>'+''.join(out)+'</main></html>'
    Path('../Six-Pictures.html').write_text(body)
    files=[f for f in Path('.').rglob('*') if f.is_file() and '__pycache__' not in str(f) and f.name!='SHA256SUMS']
    Path('SHA256SUMS').write_text(''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f)+'\n' for f in sorted(files)))
    with zipfile.ZipFile('../Pictures.zip','w',zipfile.ZIP_DEFLATED) as zip:
        for f in sorted(files+[Path('SHA256SUMS')]):zip.write(f,'Pictures/'+str(f))
        zip.write('../Six-Pictures.html','Six-Pictures.html')
    with zipfile.ZipFile('../Pictures.zip') as z:assert not z.testzip()
if __name__=='__main__':gather()
