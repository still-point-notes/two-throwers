import sys
from pages import items,questions
def capture():
    for bank in ['old','new']:
        if bank=='new' and sys.argv[2]=='large':continue
        for p in items(bank,48):
            rr=[]
            for t in (['lookup'] if bank=='old' else ['lookup','sum']):
                forms,_=questions(p,t)
                stem,q=forms['base0'].rsplit('. What is the code for ',1)
                suffix='___ plus the code for ___' if t=='sum' else '___'
                blank=stem+'. What is the code for '+suffix+'? Reply with just the digit.'
                rr.append(dict(bank=bank,i=p['i'],task=t,edit='blank',prompt=blank))
                if bank=='old':rr.append(dict(bank=bank,i=p['i'],task=t,edit='drop',prompt=forms['drop']))
            yield rr
