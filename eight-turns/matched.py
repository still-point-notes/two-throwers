# Equal number of answers: turning against repeating, worked out from the recorded odds (temperature 0.8)
import csv,math,json,collections
import os;D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','')
F={(y['job'],str(y['case_id'])):y for y in map(json.loads,open(D+'fresh.jsonl',encoding='utf-8'))}
fam=collections.defaultdict(list)
for r in csv.DictReader(open(D+'Views.csv',encoding='utf-8-sig',newline='')):
    a=F[r['job'],r['case']]['store1'];x,y=float(r['temp_mass_A']),float(r['temp_mass_B'])
    fam[r['model'],r['job'],r['case']].append((x,y) if r['correct_for_view']==a else (y,x))
def dist(ps):   # chance of k right and 8-k wrong, all readable
    d=[1.0]
    for r,w in ps:
        n=[0]*(len(d)+1)
        for k,v in enumerate(d):n[k]+=v*w;n[k+1]+=v*r
        d=n
    return d
def cut(T,n):   # strongest majorities first
    R=W=0
    for m in(8,7,6,5):
        r,w=T[m],T[8-m];f=min(1,max(0,(n-R-W)/(r+w))) if r+w else 0;R+=f*r;W+=f*w
    return R,R+W
for m in('0.5B','1.5B'):
    for g in('FIND','COMPARE'):
        T=[0]*9;S=[0]*9
        for (mm,j,c),ps in fam.items():
            if mm!=m or (j[:4] in('job1','job2'))!=(g=='FIND'):continue
            for k,v in enumerate(dist(ps)):T[k]+=v
            for p in ps:
                for k,v in enumerate(dist([p]*8)):S[k]+=v/8
        n=min(sum(T)-T[4],sum(S)-S[4])
        print(m,g,'answers each %.2f'%n,'turning right %.2f'%cut(T,n)[0],'repeating right %.2f'%cut(S,n)[0])
