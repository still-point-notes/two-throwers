from pathlib import Path
import hashlib
DIGEST={'qwen':'f0a42bb979ca62b5e61f3bf924ab4b6a40aa091825ee7dcb4039949980ab81a8','smol':'48ab3034d0dd401fbc721eb1df3217902fee7dab9078992d66431f09b7750201','large':'f521a15453fd7f820e8467f4a307c99e44f5ab9cc24273d2fe67cd7cb1288f05'}
H='<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n<|im_start|>user\n'
T='<|im_end|>\n<|im_start|>assistant\n'
def wrap(s):return H+s+T
def setup(m,path,threads=1):
    import llama_cpp as c
    assert c.__version__=='0.3.38'
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==DIGEST[m]
    return c.Llama(model_path=str(path),n_ctx=384,n_batch=256,n_threads=threads,n_threads_batch=threads,seed=334073,verbose=False)
