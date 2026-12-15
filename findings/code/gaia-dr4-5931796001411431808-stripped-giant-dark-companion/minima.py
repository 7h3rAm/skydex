import numpy as np, pandas as pd
from colamp import harm
for sid,P,phRV in [(5931796001411431808,22.2078,0.047),(6769626438624892288,22.0175,0.184)]:
    p=pd.read_csv(f'epochphot/{sid}.csv')
    for b in ['g','bp','rp']:
        q=p[np.isfinite(p[f'{b}_flux'])&(p[f'{b}_flux']>0)]
        t=q[f'{b}_obs_time'].values; f=q[f'{b}_flux'].values/np.median(q[f'{b}_flux']); fe=np.sqrt((q[f'{b}_flux_error'].values/np.median(q[f'{b}_flux']))**2+0.003**2)
        h,he=harm(t,f,1/fe**2,P,nh=4)
        ph=np.linspace(0,1,2001); m=h[0]+sum(h[2*k-1]*np.cos(2*np.pi*k*ph)+h[2*k]*np.sin(2*np.pi*k*ph) for k in range(1,5))
        # conjunctions: RV max at phRV -> conjunctions at phRV+0.25, phRV+0.75
        c1=(phRV+0.25)%1; c2=(phRV+0.75)%1
        v1=m[np.argmin(abs(ph-c1))]; v2=m[np.argmin(abs(ph-c2))]
        # phase coverage near each conjunction
        php=(t/P)%1; n1=np.sum(abs(((php-c1+0.5)%1)-0.5)<0.05); n2=np.sum(abs(((php-c2+0.5)%1)-0.5)<0.05)
        print(sid,b,'flux at conj1(after RV max, giant receding->companion behind?)=%.3f n=%d  conj2=%.3f n=%d  diff=%.3f, A1 err=%.3f'%(v1,n1,v2,n2,v1-v2,he[1]))
