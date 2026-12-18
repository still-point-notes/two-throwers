from ladders import cases,prompts
import sys,json
def capture():
    log={(r['i'],r['edit']):r for r in map(json.loads,open(sys.argv[2]+'-ladder.jsonl'))}
    assert len(log)==72*26
    for p in cases():
        i=p['i']
        def gap(k):
            a,b=log[i,k]['AB'];return a-b
        x=gap('0123')-gap('3210')
        if x==0:continue
        batch=[]
        for key,c in [('prior',int(x<0)),('other',int(x>0))]:
            v=[p['a'],p['b']][c]
            for q in prompts(p):
                if q['edit'] in ['0123','3210']:
                    batch.append(dict(i=i,task=q['task'],edit=key+q['edit'],prompt=f"A reader thought {v} was bigger. "+q['prompt']))
        yield batch
