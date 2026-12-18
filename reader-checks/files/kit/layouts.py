import sys
from pages import generate,perms
from rebuild import bank
def cols(p,k):
    names=p['names'];d=p['digits']
    rows=[f'{names[int(j)]} has code {d[int(j)]}.' for j in k]
    q=f"What is the code for {names[p['t']]}?"
    return [' '.join(rows[:i]+[q]+rows[i:])+' Reply with just the digit.' for i in [0,2,4]]
def capture():
    mode=sys.argv[3]
    if mode=='confirm':
        for p in bank():
            yield [dict(i=p['i'],edit='first',prompt=cols(p,'0123')[0])]
    else:
        pos=['first24','middle24'].index(mode)
        for p in generate()[:48]:
            yield [dict(i=p['i'],edit=k,prompt=cols(p,k)[pos]) for k in perms]
