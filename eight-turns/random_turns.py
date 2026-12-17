# The turned questions with the same randomness as the repeats. Each reply is turned back before counting.
import csv,os,collections
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','')
sign=[(-1)**bin(i).count('1') for i in range(8)]   # views 000 to 111: an odd number of changes flips the answer
for f,name in(('votes05.csv','0.5B'),('votes15.csv','1.5B')):
    for col in('eight_views','random_turns'):
        c=collections.Counter()
        for r in csv.DictReader(open(D+f,encoding='utf-8-sig',newline='')):
            if r['lane']!='open' or r['job'][:4] not in('job1','job2'):continue
            s=r[col];assert len(s)==8
            if set(s)-set('AB'):c['no clear answer']+=1;continue
            v=sum(k if x=='A' else -k for x,k in zip(s,sign))*(1 if r['A']==r['correct'] else -1)
            c['right' if v>0 else 'wrong' if v<0 else 'no clear answer']+=1
        print(name,'single most likely word' if col=='eight_views' else 'same randomness as the repeats',dict(sorted(c.items())))
