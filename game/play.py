import json,random,urllib.request,math,re,ast,operator,time,sys
R=random.Random(1712)
def qs():
    r=R.randint;o=[]
    for _ in range(4):
        a,b=r(12,29),r(13,37);c=r(40,a*b-30);o.append((f"A baker makes {a} trays with {b} rolls on each tray, then sells {c} rolls. How many rolls are left?",a*b-c))
        n,k=r(130,480),r(31,56);n+=n%k==0;o.append((f"{n} people are going to a concert by bus. Each bus holds {k} people. How many buses do they need?",-(-n//k)))
        n,k=r(130,480),r(11,19);n+=n%k==0;o.append((f"June has {n} records and packs them in crates of {k}. How many crates can she fill completely?",n//k))
        n,k=r(130,480),r(11,19);n+=n%k==0;o.append((f"Rue shares {n} stickers equally among {k} kids, giving each as many as possible. How many stickers are left over?",n%k))
        a,b,c=r(3,15),r(8,30),r(4,17);o.append((f"Cove is {a} years older than twice June's age. June is {b}. How old will Cove be in {c} years?",2*b+a+c))
        d,m=r(4,9),r(17,43);o.append((f"A straight fence is {d*m} feet long, with a post every {d} feet and a post at both ends. How many posts are there?",m+1))
        p,q,n=r(4,30)*5,r(1,8)*10,r(3,8);x=p*(100-q)*n/100;o.append((f"A jacket costs {p} dollars. It is {q} percent off. How many dollars do {n} of these jackets cost?",x))
        a,d,s=r(13,38),r(11,24),r(2,6);o.append((f"Day walks {a} minutes to work and {a} minutes home. In a month with {d} work days, Day stayed home on {s} of them. How many minutes did Day walk?",2*a*(d-s)))
        a,b,d=r(30,80),r(30,80),r(12,60);c=r(5,28);o.append((f"Wren has {a} red beads and {b} blue beads. Her brother has {d} green beads. Wren gives away {c} red beads. How many beads does Wren have now?",a+b-c))
        x=r(23,90);s=r(11,2*x-9);o.append((f"Neil doubled his money, then spent {s} dollars. He has {2*x-s} dollars left. How many dollars did he start with?",x))
    return o
N0=0
def ask(msgs,key,typ,temp=0,seed=1):
    global N0;N0+=1
    body={'model':'qwen3:4b','messages':msgs,'stream':False,'think':False,'keep_alive':'20m','format':{'type':'object','properties':{key:{'type':typ}},'required':[key]},'options':{'temperature':temp,'seed':seed,'num_predict':90}}
    q=urllib.request.Request('http://127.0.0.1:11434/api/chat',json.dumps(body).encode(),{'Content-Type':'application/json'})
    t=json.load(urllib.request.urlopen(q,timeout=300))['message']['content']
    try:return json.loads(t)[key]
    except Exception:return None
O={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv,ast.FloorDiv:operator.floordiv,ast.Mod:operator.mod}
def calc(e):
    def v(n):
        if isinstance(n,ast.Constant) and isinstance(n.value,(int,float)):return n.value
        if isinstance(n,ast.BinOp) and type(n.op) in O:return O[type(n.op)](v(n.left),v(n.right))
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub):return -v(n.operand)
        raise ValueError
    try:return round(v(ast.parse(str(e).replace('×','*').replace('÷','/').split('=')[0].strip(),mode='eval').body),4)
    except Exception:return None
U=lambda t:{'role':'user','content':t}
def top(q,note='',temp=0,seed=1):return ask([U(f"{q}\n{note}Answer at once with only the final number.")],'answer','number',temp,seed)
def bottom(q,note=''):
    e=ask([U(f"{q}\n{note}Do not solve it. Turn it into one bare arithmetic expression using only numbers, + - * / and brackets.")],'expression','string');a=calc(e)
    if a is None:return e,a,None
    return e,a,ask([U(f"{q}\nA calculator worked out {e} = {a}. Say the answer to the question as one number, fitting what the question really asks.")],'answer','number')
same=lambda a,b:a is not None and b is not None and abs(a-b)<.005
def note(me,other):
    if me is None or other is None:return "The other player did not land on the same answer. Look again.\n"
    g=other-me;return f"You said {me:g}. Another player, working a different way, landed {abs(g):g} {'higher' if g>0 else 'lower'}. Either of you may be wrong. Look again.\n"
def again(me):return f"You said {me}. Look again.\n"
if __name__=='__main__':
    L=qs()
    if len(sys.argv)>1:L=L[:int(sys.argv[1])]
    out=open('runs.jsonl' if len(sys.argv)<2 else 'try.jsonl','w');t0=time.time()
    for i,(q,g) in enumerate(L):
        t=top(q);e,a,d=bottom(q);r={'q':q,'gold':g,'top':t,'expr':e,'A':a,'D':d,'top2':top(q,temp=.8,seed=7),'radio':[]}
        if not same(t,d):
            x,y=t,d
            for _ in range(2):
                nx=top(q,note(x,y));ne,na,ny=bottom(q,note(y,x));r['radio'].append([nx,ne,na,ny]);x,y=nx,ny
                if same(x,y):break
            r['blind']=[top(q,again(t)),*bottom(q,again(d))]
        out.write(json.dumps(r)+'\n');out.flush();print(i,g,t,e,a,d,r['top2'],r['radio'],r.get('blind'),round(time.time()-t0),N0,flush=True)
