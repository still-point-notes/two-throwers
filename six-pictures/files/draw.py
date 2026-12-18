"""Original vector plates. Python standard library. No external media."""
import math as M,csv,json,sys
from pathlib import Path
from html import escape as esc
from collections import Counter
P='#fbfaf5';B='#1766B2';O='#CF5418';G='#586B78';K='#102F42';L='#CCD6D7';BB='#D3E7F6';OO='#F8DFCE';F='Arial, Liberation Sans, sans-serif';S='Georgia, Liberation Serif, serif';MATH='DejaVu Sans, sans-serif'
def ee(x):return esc(str(x))
def n(x):return f'{x:.3f}'.rstrip('0').rstrip('.')
def out(s):svg.append(s)
def shape(tag,attr,c,fill,w,ext=''):
    out(f'<{tag} {attr} stroke="{c}" fill="{fill}" stroke-width="{w}" {ext}/>')
def line(a,b,c,d,col=G,w=2,ext=''):shape('line',f'x1="{n(a)}" y1="{n(b)}" x2="{n(c)}" y2="{n(d)}"',col,'none',w,ext)
def path(txt,col=K,fill='none',w=2,ext=''):shape('path',f'd="{txt}"',col,fill,w,ext)
def rect(x,y,w,h,fill=P,stroke='none',sw=1,r=0):shape('rect',f'x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{r}"',stroke,fill,sw)
def circle(x,y,r,c,stroke='none',w=0,ex=''):shape('circle',f'cx="{n(x)}" cy="{n(y)}" r="{n(r)}"',stroke,c,w,ex)
def dot(x,y,r,c,desc):
    out(f'<g class="observation"><title>{ee(desc)}</title>');circle(x,y,r,c);out('</g>')
def txt(x,y,s,size=23,color=K,anc='start',weight=400,font=F,extra=''):
    out(f'<text x="{n(x)}" y="{n(y)}" fill="{color}" font-size="{size}" text-anchor="{anc}" font-family="{font}" font-weight="{weight}" {extra}>{ee(s)}</text>')
def cap(x,y,s,col=G,anc='start'):txt(x,y,s,17,col,anc,700,F,'letter-spacing="2"')
def start(k,title,subject,desc,h=748,legend=False):
    global svg,ID,height
    ID=k;height=h
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img" aria-labelledby="ti de" stroke-linejoin="round"><title id="ti">{ee(title)}</title><desc id="de">{ee(desc)}</desc>']
    rect(0,0,1200,h);cap(57,45,str(k).zfill(2)+'   /   '+subject);txt(55,105,title,50,K,weight=400,font=S)
    if legend:
        for x,c,s in [(878,B,'Right'),(1019,O,'Wrong')]:
            circle(x,83,9,c);txt(x+20,91,s,23,K)
    line(56,132,1144,132,L,1.5)
def end(name):
    out('</svg>');Path(f'{ID:02d}-{name}.svg').write_text('\n'.join(svg))
def data(name):return list(csv.DictReader(open('data/'+name+'.csv')))
def deck():
    start(1,'The shuffle','MEASURED    /    96 PAGES PER READER','One dot per lookup page. On Qwen most wrong answers survive fewer permutations. SmolLM2 shows more overlap. The two axes use the same scale.',913,True)
    for ix,(m,title) in enumerate([('qwen','Qwen 0.5B'),('smol','SmolLM2 360M')]):
        base=453+ix*345;a=data(m+'-orders');assert len(a)==96
        txt(58,base-263,title,27,weight=700)
        w=sum(int(r['wrong']) for r in a)
        txt(956,base-263,f'{96-w} right',21,B,'end',700);txt(1140,base-263,f'{w} wrong',21,O,'end',700)
        line(73,base,1129,base,K,1.8)
        for j in range(25):
            x=73+44*j;line(x,base,x,base+7,G,1.3);txt(x,base+34,j,19,G,'middle')
            if j%4==0:line(x,base-231,x,base-2,L,1,'stroke-dasharray="3 5"')
            group=sorted((r for r in a if int(r['survive'])==j),key=lambda r:(r['wrong'],int(r['i'])))
            for y,r in enumerate(group):dot(x,base-15-y*19,8.25,[B,O][int(r['wrong'])],f"Page {r['i']} · {j} of 24 · "+['right','wrong'][int(r['wrong'])])
    txt(601,881,'Orders that kept the original answer  /  24',24,K,'middle',700);end('Shuffle')
    a=data('fresh-receiver');assert len(a)==48
    start(2,'The second reader','MEASURED    /    48 LOOKUP PAGES','Each point is SmolLM2’s answer to one page. Horizontal position is the exact weighted share of Qwen replies disagreeing with it. Points stack vertically to prevent overlap.',672,True)
    txt(56,186,'SmolLM2 360M',26,weight=700);txt(956,186,'22 right',21,B,'end',700);txt(1140,186,'26 wrong',21,O,'end',700)
    base=549;line(82,base,1118,base,K,2)
    for i in range(11):
        x=82+1036*i/10;line(x,base-330,x,base,L,1.4,'stroke-dasharray="4 5"');line(x,base,x,base+8,K,1.5)
        txt(x,base+36,('0' if i==0 else '1' if i==10 else str(i/10)),20,G,'middle')
    coords=[]
    for r in sorted(a,key=lambda r:(float(r['weighted']),r['wrong'])):
        x=82+1036*float(r['weighted']);y=base-17
        while any((x-X)**2+(y-Y)**2<21**2 for X,Y in coords):y-=21
        coords.append((x,y)); assert y>196,(x,y)
        dot(x,y,9.35,[B,O][int(r['wrong'])],f"Page {r['i']} · {float(r['weighted']):.5f} · "+['right','wrong'][int(r['wrong'])])
    txt(600,636,'Weighted disagreement  /  Qwen 0.5B + 1.5B',24,K,'middle',700);end('Second-reader')
    z=json.load(open('data/Rain.json'));assert len(z)==96
    sample=next(v for v in z if v['i']==4)
    start(3,'The last record','MEASURED    /    SMOLLM2 360M    /    RAIN · PAGE 04','Mia’s code is 6. In this page, moving a duplicate record for Miah from the beginning to the end changes the answer from 6 to 4. The bottom bars show all 96 pages.',822,True)
    line(600,162,600,782,L,1.5)
    for k,field in enumerate(['first','last']):
        x=60+570*k;col=[B,O][k];ans=sample[field+'_answer'];assert ans==['6','4'][k]
        cap(x,184,['DUPLICATE FIRST','DUPLICATE LAST'][k]); parts=sample[field].split(' What is the code for Mia?')[0].split('. ')
        for j,rec in enumerate(parts):
            dy=202+46*j;dup=j==5*k
            if dup:rect(x,dy,505,44,OO,'none',r=5)
            if j==(4 if k==0 else 3):rect(x,dy,505,44,BB,'none',r=5)
            if 'has code' in rec:
                name,num=rec.rstrip('.').split(' has code ');txt(x+16,dy+30,name,23,K,weight=700 if name in ['Mia','Miah'] else 400)
                if dup:cap(x+126,dy+29,'COPY',O)
                txt(x+478,dy+30,num,25,K,'end',700)
                if ans==num and (dup or name=='Mia'):circle(x+470,dy+21,19,'none',col,2.25)
            else:txt(x+16,dy+30,'Rain fell on the lake.',23,G,font=S,extra='font-style="italic"')
        line(x,500,x+505,500,L);txt(x+10,547,'Mia’s code?',29,K,weight=700)
        circle(x+470,536,29,col);txt(x+470,547,ans,31,'white','middle',700)
        cap(x,638,'LOOKALIKE ANSWERS');hits=sum(s[field+'_answer']==s['look'] for s in z);assert hits==[53,95][k]
        txt(x,698,str(hits),53,O,weight=700);txt(x+72,698,'/ 96',29,G)
        for h in range(96):rect(x+h%32*15.85,723+M.floor(h/32)*16,12.65,12.65,O if h<hits else '#D7DDDC',r=2)
    end('Last-record')
if __name__=='__main__':deck()
