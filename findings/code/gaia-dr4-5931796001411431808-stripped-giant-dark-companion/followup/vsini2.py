import numpy as np
from vsini import *
c=Table.read('control_giants_sel.ecsv'); CP={}
for sid in c['source_id']:
    P_=prepE(load_epochs(f'ctrl/{sid}',f'ctrl/{sid}_rv.csv'))
    if len(P_)>=8: CP[sid]=(P_,np.median([e['rv'] for e in P_]))
stacks={sid:stack(Pc,lambda e,m=med: m) for sid,(Pc,med) in CP.items()}
def template(excl): return np.nanmedian(np.array([stacks[s][0] for s in stacks if s!=excl]),0)
grid=[0,10,15,20,25,30,35,40,50]
for mode,jit in [('medianRV',0.0),('medianRV',6.0),('medianRV',9.7),('epochRV',0.0)]:
    row=[]
    for inj in grid:
        ms=[]
        for sid,(Pc,med) in CP.items():
            vf=(lambda e,m=med: m) if mode=='medianRV' else (lambda e: e['rv'])
            S,d=stack(Pc,vf,inj_vsini=inj,jitter=jit); ms.append(fitv(S,d,template(sid))[0])
        row.append((np.median(ms),np.percentile(ms,16),np.percentile(ms,84)))
    print(mode,'jitter',jit,' '.join('%d->%.1f[%.0f,%.0f]'%(g,*r) for g,r in zip(grid,row)))
