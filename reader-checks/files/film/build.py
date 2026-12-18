"""Compile a deterministic, offline nine-scene film with no external assets."""
import itertools,math,json,csv
from pathlib import Path
import pulse_check as p
from fractions import Fraction as F
V=p.V
E=[(i,j) for i in p.N for j in p.adj[i] if i<j]
assert len(E)==96
layers=[list(range(6)),list(range(6,18)),list(range(18,24))]
assert [sum(i in g and j in k for i,j in E) for g,k in zip(layers,layers[1:])]==[24,24]
# Coordinates of the 24-cell itself. Cell i has six vertices in u · V[i] = 1.
U=[u for u in itertools.product(range(-1,2),repeat=4) if p.dot(u,u)==1]+[tuple(a/2 for a in u) for u in itertools.product([-1,1],repeat=4)]
edges=[(a,b) for a,b in itertools.combinations(U,2) if p.dot(a,b)==.5]
assert len(U)==24 and len(edges)==96
faces=[[u for u in U if p.dot(u,v)==1] for v in V]
assert all(len(g)==6 for g in faces)
assert all((len(set(faces[i])&set(faces[j]))==3)==((i,j) in E) for i,j in itertools.combinations(p.N,2))
def waves(w):
    x=[F(i==0) for i in p.N];y=x;out=[]
    for i in range(21):
        g=[sum(x[k] for k in row) for row in layers]
        assert sum(g)==1
        out.append(dict(g=list(map(float,g)),v=list(map(float,x))))
        a=[sum(x[k] for k in n)/8 for n in p.adj]
        x,y=([2*u-v+(b-u)/4 for u,v,b in zip(x,y,a)] if w else a),x
    return out
a,b=waves(False),waves(True)
assert a[2]['g']==[.375,.5,.125] and round(b[10]['g'][2],2)==.82
assert all(set([i for i in p.N if i not in g and 23-i not in g])==set(c) for g,c in [(p.good,[8,9,13,10,14,15]),(p.bad,[8,9,12,15,14,11])])
assert p.rank(p.stacked(p.matrices(True,6),p.good))==48
assert p.rank(p.stacked(p.matrices(True,6),p.bad))==46
assert len({tuple((s*j+k)%12 for j in range(12)) for s in (-1,1) for k in range(12)})==24
def dots(n):
    q=list(csv.DictReader(open('../plates/data/'+n+'.csv')))
    return [[float(d['weighted']) if n.startswith('fresh') else int(d['survive']),int(d['wrong']),int(d['i'])] for d in q]
m=list(itertools.permutations(range(4)))
D=dict(V=V,E=E,F=faces,edges=edges,good=p.good,bad=p.bad,diffuse=a,wave=b,S=dots('qwen-orders'),R=dots('fresh-receiver'),perm=m)
assert len(D['S'])==96 and len(D['R'])==48
# Six consecutive readings under the SAME quarter-strength recurrence as the movie.
old=p.eye(48)[24:]; now=p.eye(48)[:24]; blocks=[]
for k in range(6):
    blocks.append(now)
    step=[[56*now[i][j]+sum(now[m][j] for m in p.adj[i])-(32 if k==0 else 1024)*old[i][j] for j in range(48)] for i in p.N]
    old,now=now,step
assert [p.rank(p.stacked(blocks,s)) for s in (p.good,p.bad)]==[48,46]
txt=Path('film.tpl').read_text().replace('%%DATA%%',json.dumps(D,separators=(',',':')))
Path('../Through-Zero.html').write_text(txt)
