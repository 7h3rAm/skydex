import numpy as np, pandas as pd
def harm(t,y,w,P,nh=2):
    cols=[np.ones_like(t)]
    for k in range(1,nh+1): cols+= [np.cos(2*np.pi*k*t/P), np.sin(2*np.pi*k*t/P)]
    A=np.vstack(cols).T; x,*_=np.linalg.lstsq(A*np.sqrt(w)[:,None],y*np.sqrt(w),rcond=None)
    cov=np.linalg.inv((A*w[:,None]).T@A); r=y-A@x; s2=np.sum(w*r**2)/(len(t)-A.shape[1])
    return x,np.sqrt(np.diag(cov)*s2)
for sid,P in [(5931796001411431808,22.2078),(6769626438624892288,22.0175)]:
    p=pd.read_csv(f'epochphot/{sid}.csv'); out=[]
    for b in ['g','bp','rp']:
        q=p[np.isfinite(p[f'{b}_flux'])&(p[f'{b}_flux']>0)]
        t=q[f'{b}_obs_time'].values; f=q[f'{b}_flux'].values; fe=q[f'{b}_flux_error'].values
        y=f/np.median(f); ye=np.sqrt((fe/np.median(f))**2+0.003**2)
        h,he=harm(t,y,1/ye**2,P)
        out.append((b,len(t),np.hypot(h[3],h[4]),np.hypot(he[3],he[4])/1.414))
    print(sid,['%s n=%d A2=%.4f±%.4f'%o for o in out],' BP/RP A2 ratio=%.2f'%(out[1][2]/out[2][2]))
