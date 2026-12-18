"""Capture unrestricted first token, runner-up and logit gap on independent prompts."""
from pathlib import Path
import json, random, hashlib
from itertools import combinations
def check(file):
    for l in Path(file).read_text().splitlines():
        h,f=l.split(); assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h

SHA='f0a42bb979ca62b5e61f3bf924ab4b6a40aa091825ee7dcb4039949980ab81a8'
H='<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n<|im_start|>user\n'
T='<|im_end|>\n<|im_start|>assistant\n'

from itertools import groupby
import sys,time,contextlib
import llama_cpp as c
import llama_cpp._internals as internal
import numpy as np
import csv,math
check('lock.sha256')
check('angles.sha256')
check('mirror.sha256')
assert c.__version__=='0.3.38'
path=Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest()==dict(qwen=SHA,large='f521a15453fd7f820e8467f4a307c99e44f5ab9cc24273d2fe67cd7cb1288f05',smol='48ab3034d0dd401fbc721eb1df3217902fee7dab9078992d66431f09b7750201')[sys.argv[2]]
ll=c.Llama(model_path=str(path),n_ctx=4096,n_batch=2048,n_ubatch=2048,n_threads=4,n_threads_batch=8,seed=334073,verbose=False)
ll._ctx.close()
ll.context_params.n_seq_max=32
ll.context_params.kv_unified=True
ctx=ll._stack.enter_context(contextlib.closing(internal.LlamaContext(model=ll._model,params=ll.context_params,verbose=False)))
b=ll._stack.enter_context(contextlib.closing(internal.LlamaBatch(n_tokens=2048,embd=0,n_seq_max=32)))
def enc(s):return ll.tokenize(s.encode(),add_bos=False,special=True)
from mirror import capture
stage='hint'
name=sys.argv[2]
def detok(tid):
    return ll.detokenize([int(tid)],special=True).decode('utf-8',errors='replace')
def run():
    dig=[enc(j) for j in 'AB']
    assert all(len(d)==1 for d in dig)
    idx=[d[0] for d in dig]
    start=time.monotonic()
    count=0;shared=0;total=0
    with open(name+'-'+stage+'.jsonl','x') as out:
        for rows in capture():
            ids=[enc(H+r['prompt']+T) for r in rows]
            prefixes={}; leaves={}
            for j,tokens in enumerate(ids):
                for k in range(1,len(tokens)+1):
                    prefixes.setdefault(tuple(tokens[:k]),[]).append(j)
                leaves[tuple(tokens)]=j
            assert len(leaves)==len(rows)
            shared+=len(prefixes);total+=sum(map(len,ids))
            batch=b.batch;b.reset();ctx.kv_cache_clear()
            assert len(prefixes)<2048
            outidx=[]
            for n,(key,slots) in enumerate(prefixes.items()):
                batch.token[n]=key[-1]
                batch.pos[n]=len(key)-1
                batch.n_seq_id[n]=len(slots)
                for k,slot in enumerate(slots):batch.seq_id[n][k]=slot
                batch.logits[n]=int(key in leaves)
                if key in leaves:outidx.append(leaves[key])
            assert outidx==list(range(len(rows)))
            batch.n_tokens=len(prefixes)
            ctx.decode(b)
            scores=np.ctypeslib.as_array(ctx.get_logits(),shape=(len(rows),ll.n_vocab()))
            assert np.isfinite(scores).all()
            for row,tokens,v in zip(rows,ids,scores):
                best=np.argpartition(v,-2)[-2:]
                a,z=sorted(map(int,best),key=lambda i:(-float(v[i]),i))
                assert int(v.argmax())==a
                obj=dict(**row,tokens=len(tokens),top=[a,detok(a),float(v[a])],second=[z,detok(z),float(v[z])],AB=[float(v[k]) for k in idx])
                print(json.dumps(obj,allow_nan=False,separators=(',',':')),file=out)
            out.flush()
            count+=1
            if count==1 or count%8==0:print(name,count,stage,shared,total,round(time.monotonic()-start,2),flush=True)
try:run()
finally:ll.close()
