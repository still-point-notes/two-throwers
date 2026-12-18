from pages import perms,questions
from rebuild import bank
import sys
def series(p,task):
    n=p['names'];t=n[p['t']];z=n[p['u']]
    if task=='direct':
        forms=[f'What is the code for {t} plus the code for {z}?',f'What is the sum of the codes for {t} and {z}?',f'Add the codes for {t} and {z}.']
    else:
        s=t if task=='a' else z
        forms=[f'What is the code for {s}?',f'Which code belongs to {s}?',f'Give the code for {s}.']
    lines=[f'{u} has code {v}.' for u,v in zip(n,p['digits'])]
    def q(k,f=0,front=False):
        a=[lines[int(j)] for j in k]
        a.insert(0 if front else 4,forms[f])
        return ' '.join(a)+' Reply with just the digit.'
    return {k:q(k,front=task!='direct') for k in perms},{str(f)+k:q(k,f) for f in range(3) for k in ['0123','3210']}
def capture():
    for p in bank():
        for t in ('a','b','direct'):
            d=series(p,t)[sys.argv[2]!='smol']
            yield [dict(i=p['i'],task=t,edit=k,prompt=v) for k,v in d.items()]
