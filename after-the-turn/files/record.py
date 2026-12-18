"""Independent sequences, Qwen2 GGUF. Pinned Linux CPU backend only. CC0."""
from Design import *
import sys,ctypes as ct,contextlib,time
import llama_cpp as c
import llama_cpp._internals as internal
import numpy as np
check()
path=Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest()==SHA and c.__version__=='0.3.38'
lib=ct.CDLL(str(Path(c.__file__).parent/'lib/libggml-base.so'))
p=ct.c_void_p
def bind(n,r,*args):
    f=getattr(lib,'ggml_'+n);f.restype=r;f.argtypes=list(args);return f
name=bind('get_name',ct.c_char_p,p)
size=bind('nbytes',ct.c_size_t,p)
get=bind('backend_tensor_get',None,p,p,ct.c_size_t,ct.c_size_t)
names={f'l_out-{i}'.encode():i for i in range(24)}
capture=False
taps={};bad=[]
@c.ggml_backend_sched_eval_callback
def callback(t,ask,_):
    if not capture:return not ask
    idx=names.get(name(t))
    if ask:return idx is not None
    if idx is None:return True
    n=8 if idx==23 else nn
    u=np.empty((n,896),'f')
    if size(t)!=u.nbytes:
        bad.append((idx,n,size(t)));return True
    get(t,u.ctypes.data,0,u.nbytes)
    taps[idx]=u if idx==23 else u[pos]
    return True
ll=c.Llama(model_path=str(path),n_ctx=2048,n_batch=1024,n_ubatch=1024,n_threads=4,n_threads_batch=8,seed=29099,verbose=False)
assert ll.n_embd()==896
ll._ctx.close()
ll.context_params.n_seq_max=8
ll.context_params.cb_eval=callback
ctx=ll._stack.enter_context(contextlib.closing(internal.LlamaContext(model=ll._model,params=ll.context_params,verbose=False)))
b=ll._stack.enter_context(contextlib.closing(internal.LlamaBatch(n_tokens=1024,embd=0,n_seq_max=8)))
def enc(x):return ll.tokenize(x.encode(),add_bos=False,special=True)
digit=[enc(str(i))[0] for i in range(10)]
assert all(enc(str(j))==[digit[j//10],digit[j%10]] for j in range(10,100))
todo=jobs()
out=Path('answers.jsonl')
def read():
    global taps
    taps={};ctx.decode(b)
    assert not bad,bad
    raw=np.ctypeslib.as_array(ctx.get_logits(),shape=(8,ll.n_vocab()))
    assert np.isfinite(raw).all()
    if capture:
        assert len(taps)==24,sorted(taps)
        vec=np.stack([taps[i] for i in range(24)],axis=1)
        assert vec.shape==(8,24,896) and np.isfinite(vec).all()
    return raw.argmax(axis=1).tolist(),raw[:,digit].tolist(),vec if capture else None
try:
    prev=out.read_text().splitlines() if out.exists() else []
    assert len(prev)%8==0
    for n,line in enumerate(prev):
        r=json.loads(line);assert all(r[k]==v for k,v in todo[n].items())
        if r['arm'] in ['B','H','repeat']:assert Path(f'signals/{n//8:03d}.npy').exists()
    Path('signals').mkdir(exist_ok=True)
    start=time.time()
    with out.open('a') as f:
        for lo in range(len(prev),len(todo),8):
            group=todo[lo:lo+8]
            arm=group[0]['arm']
            assert all(t['arm']==arm for t in group)
            capture=arm in ('B','H','repeat')
            ctx.kv_cache_clear();b.reset()
            ids=[enc(H+t['prompt']+T) for t in group]
            assert len(set(map(len,ids)))==1
            for j,seq in enumerate(ids):b.add_sequence(seq,j,False)
            nn=b.batch.n_tokens;pos=np.cumsum(list(map(len,ids)))-1
            one,s1,v=read()
            b.reset()
            for i,j in enumerate(one):
                ix=b.batch.n_tokens
                b.add_sequence([j],i,False)
                b.batch.pos[ix]=len(ids[i])
            nn=8;pos=np.arange(8)
            two,s2,w=read()
            if capture:
                raw=np.stack([w[i] if t['a']//10==t['b']//10 else v[i] for i,t in enumerate(group)])
                np.save(f'signals/{lo//8:03d}.npy',raw)
            for i,t in enumerate(group):
                tok=[one[i],two[i]]
                words=[ll.detokenize([j],special=True).decode('utf-8',errors='replace') for j in tok]
                print(json.dumps(dict(**t,tokens=tok,words=words,answer=''.join(words),n=len(ids[i]),digit_scores=[s1[i],s2[i]]),ensure_ascii=False),file=f)
            f.flush()
            if lo==0 or (lo+8)%64==0 or lo+8==len(todo):print(arm,lo+8,'of',len(todo),round(time.time()-start,1),'sec',flush=True)
finally:
    capture=False;ll.close()
