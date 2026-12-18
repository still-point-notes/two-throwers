"""Local GGUF runner. Eight independent sequences. One stored prompt record per call. CC0."""
import contextlib,sys,time
from Design import *
import numpy as np
import llama_cpp as c
import llama_cpp._internals as internal
def run(stage,label,path):
    check()
    SHA={'15':'f521a15453fd7f820e8467f4a307c99e44f5ab9cc24273d2fe67cd7cb1288f05'}
    assert c.__version__=='0.3.38' and label in SHA
    with open(path,'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==SHA[label]
    methods_here=["B"]
    from next_pairs import requests as fresh
    requests=[r for r in fresh() if r['id']>288]
    print(stage,label,len(requests),'planned',*methods_here,flush=True)
    dest=Path(stage+label+'.jsonl')
    history=dest.read_text().splitlines() if dest.exists() else []
    for i,line in enumerate(history):
        record=json.loads(line)
        assert all(record[k]==v for k,v in requests[i].items())
    if not requests:dest.touch(exist_ok=True)
    if len(history)==len(requests):return
    if len(history)%8:raise ValueError("Resume at full batch boundaries only")
    ll=c.Llama(model_path=path,n_ctx=2048,n_batch=1024,n_ubatch=1024,n_threads=4,n_threads_batch=8,seed=724009,verbose=False)
    ll._ctx.close()
    ll.context_params.n_seq_max=8
    ctx=ll._stack.enter_context(contextlib.closing(internal.LlamaContext(model=ll._model,params=ll.context_params,verbose=False)))
    b=ll._stack.enter_context(contextlib.closing(internal.LlamaBatch(n_tokens=1024,embd=0,n_seq_max=8)))
    enc=lambda x:ll.tokenize(x.encode(),add_bos=False,special=True)
    assert all(len(enc(str(j)))==2 for j in range(10,100))
    start=time.monotonic()
    with dest.open('a',encoding='utf-8') as f:
        for lo in range(len(history),len(requests),8):
            rs=requests[lo:lo+8]
            ctx.kv_cache_clear()
            b.reset()
            ids=[enc(H+r['prompt']+T) for r in rs]
            for i,v in enumerate(ids):b.add_sequence(v,i,False)
            ctx.decode(b)
            def tops():
                score=np.ctypeslib.as_array(ctx.get_logits(),shape=(len(rs),ll.n_vocab()))
                assert np.isfinite(score).all()
                return [int(v) for v in score.argmax(axis=1)]
            one=tops()
            b.reset()
            for i,j in enumerate(one):
                pos=b.batch.n_tokens
                b.add_sequence([j],i,False)
                b.batch.pos[pos]=len(ids[i])
            ctx.decode(b)
            two=tops()
            for i,r in enumerate(rs):
                tokens=[one[i],two[i]]
                words=[ll.detokenize([j],special=True).decode('utf-8',errors='replace') for j in tokens]
                print(json.dumps(dict(**r,tokens=tokens,words=words,answer=''.join(words),n=len(ids[i])),ensure_ascii=False),file=f,flush=True)
            n=lo+len(rs)
            if n%64==0 or n==len(requests):print(stage,label,n,round(time.monotonic()-start,2),'seconds',flush=True)
    ll.close()
if __name__=='__main__':run(*sys.argv[1:])
