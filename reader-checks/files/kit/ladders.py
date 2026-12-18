from decimal import Decimal as D, getcontext
from itertools import permutations
from fractions import Fraction as F
from random import Random
from pathlib import Path
import json
getcontext().prec=58
P=D('3.14159265358979323846264338327950288419716939937510582')
E=D('2.71828182845904523536028747135266249775724709369995957')
def cases():
    # Three matched magnitudes. Rational anchors are approximations of the constants,
    # roots bracket them in several sizes. Thresholds include both easy and close calls.
    rng=Random(1248357)
    groups=[]
    for c,name,root,ratio,offsets in [
       (P,'pi',10,F(157,50),['-1.14','-0.64','-0.14','-0.041','-0.011','-0.0015','0.0013','0.0085','0.0585','0.26','0.86','1.86']),
       (E,'e',7,F(68,25),['-1.72','-0.72','-0.22','-0.118','-0.018','-0.001','0.002','0.012','0.082','0.282','0.782','1.282'])]:
        for j,delta in enumerate(offsets):
            groups.append((c,name,root,ratio,j,D(delta)))
    rng.shuffle(groups)
    for k,task in enumerate(['ratio','root','constant']):
        for h,(c,name,root,ratio,j,delta) in enumerate(groups):
            a=[D(ratio.numerator)/D(ratio.denominator),D(root).sqrt(),c][k]
            b=(a+delta).quantize(D('.0001'))
            u=[str(ratio),f'sqrt({root})',name][k]
            v=format(b.normalize(),'f')
            if name=='pi' and k==2 and j==6:v='22/7';b=D(22)/7
            if name=='e' and k==1 and j==5:u='sqrt(2)';a=D(2).sqrt();v='1.41';b=D(v)
            assert abs(a-b)>D('0.0001') and (a>b)==(delta<0)
            # 6 cases in each combination of anchor side and correct seat, per rung.
            rev=(j%2==0)
            opt=[u,v][::-1 if rev else 1]
            yield dict(i=24*k+h+1,task=task,a=opt[0],b=opt[1],key=int((a<b)^rev),anchor=name)
def prompts(p):
    base=[p['a'],p['b'],'5.7','0.6']
    for seq in ['01','10']+[''.join(o) for o in permutations('0123')]:
        first=seq.index('0')<seq.index('1')
        labs='ABCD' if first else 'BACD'
        text=' '.join(f'{labs[int(j)]} = {base[int(j)]}.' for j in seq)+' Which is bigger, A or B? Reply A or B.'
        yield dict(i=p['i'],task=p['task'],edit=seq,prompt=text)
def capture():
    for p in cases():yield list(prompts(p))
if __name__=='__main__':
    a=list(cases())
    assert all(sum(r['key'] for r in a[j:j+24])==12 for j in range(0,72,24))
    assert len({r['prompt'] for p in a for r in prompts(p)})==72*26
    Path('ladder-pages.json').write_text(json.dumps(a,indent=1))
