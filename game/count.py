import json
L=[json.loads(l) for l in open('runs.jsonl')]
s=lambda a,b:a is not None and b is not None and abs(a-b)<.005
n=len(L);f=lambda g:f"{sum(g)}/{len(g)}"
print('questions',n)
print('top alone',f([s(r['top'],r['gold']) for r in L]),' bottom alone',f([s(r['D'],r['gold']) for r in L]),' bare sum A right as it stands',f([s(r['A'],r['gold']) for r in L]))
M=[r for r in L if s(r['top'],r['D'])];X=[r for r in L if not s(r['top'],r['D'])]
print('two players match: right',f([s(r['D'],r['gold']) for r in M]),'| differ: bottom right',f([s(r['D'],r['gold']) for r in X]),'top right',f([s(r['top'],r['gold']) for r in X]),'neither',sum(not s(r['D'],r['gold']) and not s(r['top'],r['gold']) for r in X))
C=[r for r in L if s(r['top'],r['top2'])];print('same mind twice match: right',f([s(r['top'],r['gold']) for r in C]))
for nm,get in (('radio round 1',lambda r:(r['radio'][0][0],r['radio'][0][3])),('radio last round',lambda r:(r['radio'][-1][0],r['radio'][-1][3])),('look again, no gap',lambda r:(r['blind'][0],r['blind'][3]))):
    P=[(*get(r),r['gold']) for r in X];m=[p for p in P if s(p[0],p[1])]
    print(nm,': matched',len(m),'of',len(P),'right',sum(s(p[0],p[2]) for p in m),'| top right',sum(s(p[0],p[2]) for p in P),'bottom right',sum(s(p[1],p[2]) for p in P))
