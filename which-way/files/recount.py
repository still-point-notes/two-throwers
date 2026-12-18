# Recount from the raw replies held in Which-Way.html. Nothing but the pair, the raw reply and the wording is trusted.
import re,json
t=open("Which-Way.html",encoding="utf8").read()
d=json.JSONDecoder().raw_decode(t[t.index("const d=")+8:])[0]
F="BHXD"                       # wordings that ask for the larger, so take the other
def got(w,a,b,raw):
    r=raw.strip()
    if r not in(a,b): return None
    return (b if r==a else a) if w in F else r
bad=0;n=0;pairs={}
R={}
for s in d["r"]:
  for m in("05","15"):
    for w,items in d["r"][s][m].items():
      for i,a in items.items():
        for o,row in enumerate(a):
          g=got(w,row[0],row[1],row[2]); ans=min(row[:2],key=int); n+=1
          bad+= (g or None)!=(row[3] or None) or ans!=row[4]
          if not(row[0] in row[5] and row[1] in row[5]): bad+=1
          R[s,m,w,i,o]=(g,ans); pairs.setdefault(s,set()).add(frozenset(row[:2]))
print("replies",n,"disagree with the page's scoring",bad, "ways",{k:v for k,v in d["ways"].items()})
print("pairs",{s:len(v) for s,v in pairs.items()},"shared between stages",[(a,b,len(pairs[a]&pairs[b])) for a in pairs for b in pairs if a<b])
T=lambda s,m,w:sum(g==a for k,(g,a) in R.items() if k[:3]==(s,m,w))
for s in("screen","confirm","test"):
  print(s,sorted([(T(s,"05",w)+T(s,"15",w),w,T(s,"05",w),T(s,"15",w)) for w in d["r"][s]["05"]],reverse=True))
x=lambda s,m:[(R[s,m,"X",k[3],k[4]],R[s,m,"D",k[3],k[4]]) for k in R if k[:3]==(s,m,"X")]
for s in("confirm","test"):
  for m in("05","15"):
    c={}
    for (p,a),(q,_) in x(s,m):
      k="same" if p and p==q else "differ" if p and q else "only max" if p else "only sort" if q else "neither"
      v=c.setdefault(k,[0,0,0]);v[0]+=1;v[1]+=p==a;v[2]+=q==a
    print(s,m,"cases [n,max right,sort right]",c)
for m in("05","15"):
  L=d["lot"][m]["draws"]; y=[c["choices"] for c in L]
  print("lottery",m,len(y),"agree",sum(None not in c and c[0]==c[1] for c in y),"outside: max",sum(c[0] is None for c in y),"sort",sum(c[1] is None for c in y),"differ",sum(None not in c and c[0]!=c[1] for c in y))
