# Recounts the eight-turn result from the words each model gave. Python 3, nothing to install.
import csv,json,re,itertools,collections,math
import os;D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','')
rows=list(csv.DictReader(open(D+'Views.csv',encoding='utf-8-sig',newline='')))
def key(p):
    l=p.strip().splitlines();a,b=[x.split(' store: ') for x in l[:2]];q=l[2]
    if 'sells' in q:
        t=q.split('sells ')[1].split()[0];h=[n for n,v in (a,b) if v.split()[-1]==t];assert len(h)==1;return h[0]
    def am(v):
        n=[int(x) for x in re.findall(r'\d+',v)];return n[0]*n[1] if 'packs of' in v else sum(n)
    A,B=am(a[1]),am(b[1]);assert A!=B
    if ' more ' in q:return a[0] if A>B else b[0]
    if ' fewer ' in q:return a[0] if A<B else b[0]
    t=int(re.search(r'has (\d+)',q)[1]);assert (A==t)!=(B==t);return a[0] if A==t else b[0]
raw={m:{(r['job'],r['id']):r for r in map(json.loads,filter(str.strip,open(D+f,encoding='utf-8')))} for m,f in(('0.5B','raw05.jsonl'),('1.5B','raw15.jsonl'))}
fam=collections.OrderedDict();bad=0
for r in rows: fam.setdefault((r['model'],r['job'],r['case']),[]).append(r)
print('rows',len(rows),'families',len(fam),'distinct prompts',len({r['prompt'] for r in rows}))
R=collections.defaultdict(collections.Counter);E=collections.defaultdict(lambda:[0,0])
B=lambda p,w:(sum(math.comb(8,k)*p**k*(1-p)**(8-k) for k in range(5,9)))
sub={}
combos={'1 view':['v000'],'q+names':['v000','v001','v100','v101'],'q+facts':['v000','v010','v100','v110'],'facts+names':['v000','v001','v010','v011'],'q only':['v000','v100'],'even half':['v000','v011','v101','v110'],'odd half':['v001','v010','v100','v111']}
for (m,j,c),v in fam.items():
    assert len(v)==8; v={x['switches']:x for x in v};names=None;orig=key(v['v000']['prompt']);al={}
    vs=raw[m][(j,int(c))]['views']
    for i,s in enumerate(sorted(v)):
        x=v[s];k=key(x['prompt']);l=x['prompt'].splitlines();n={y.split(' store: ')[0] for y in l[:2]};names=names or n
        assert n==names and k==x['correct_for_view'] and (k==orig)==(s.count('1')%2==0)
        assert vs[i]['word']==x['first_token']
        w=x['first_token'].strip(' .,:;!?"\'\n').lower();h=[y for y in n if y.lower()==w]
        al[s]=None if not h else (h[0]==k)
    g='FIND' if j.startswith(('job1','job2')) or 'exact' in j else 'COMPARE'
    def verdict(ss):
        z=[al[s] for s in ss]
        if None in z:return 'unread'
        r=sum(z);return 'right' if 2*r>len(z) else 'wrong' if 2*r<len(z) else 'tie'
    for G in (g,j):
        R[m,G,'8 turns'][verdict(sorted(al))]+=1
        for nme,ss in combos.items():R[m,G,nme][verdict(ss)]+=1
    x=v['v000'];A=list(names);pa,pb=float(x['temp_mass_A']),float(x['temp_mass_B'])
    a=raw[m][(j,int(c))];
    fr=next(y for y in map(json.loads,open(D+'fresh.jsonl',encoding='utf-8')) if y['job']==j and y['case_id']==int(c))
    pr,pw=(pa,pb) if orig==fr['store1'] else (pb,pa)
    E[m,g][0]+=sum(math.comb(8,k)*pr**k*pw**(8-k) for k in range(5,9));E[m,g][1]+=sum(math.comb(8,k)*pw**k*pr**(8-k) for k in range(5,9))
for k in sorted(R):
    if k[1] in('FIND','COMPARE') or k[2] in('8 turns','1 view'):print(*k,dict(R[k]))
print('same question 8 times, expected right/wrong:',{k:[round(x,1) for x in v] for k,v in E.items()})
c=collections.Counter()
for r in csv.DictReader(open(D+'votes05.csv',encoding='utf-8-sig')):
    if r['lane']=='open':c['0.5B','FIND' if r['job'][:4] in('job1','job2') else 'COMPARE',r['repeat']]+=1
for r in csv.DictReader(open(D+'votes15.csv',encoding='utf-8-sig')):
    if r['lane']=='open':c['1.5B','FIND' if r['job'][:4] in('job1','job2') else 'COMPARE',r['repeat']]+=1
print('repeat draws as recorded',dict(c));print(sorted({k[1] for k in fam}))
