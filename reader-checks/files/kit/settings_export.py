"""All settings computed from practice before any field prompts."""
from grade import *
def settings():
    check('doctor.sha256');check('doctor-test.sha256');check('extra.sha256');check('before-field.sha256')
    maps=load('prescriptions');assert maps==json.loads(json.dumps(clinic.prescribe()))
    rows=[]
    for t in tasks:
        a={m:clinic.read('practice',m) for m in models}
        raw={m:sorted(a[m][t,i,'base'][1] for i in range(1,25)) for m in models}
        shared=sorted(x for j in raw.values() for x in j)[14]
        for m in models:
            v=maps[m+'-'+t]
            b=v['base']
            rows.append(dict(model=m,task=t,format=v['form'],hold=int(v['hold']),base_joint=b['joint'],front_joint=v['front']['joint'],base_last=b['last'],base_kept=b['same'],control_pulse=raw[m][4],chosen_pulse=v[v['form']]['cut'],shared=shared,check='order' if b['last']>=12 or b['same']<18 else 'remove'))
    return rows
if __name__=='__main__':save('settings',settings())
