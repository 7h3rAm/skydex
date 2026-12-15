import numpy as np, pandas as pd
P=22.2078; phRV=0.047  # RV max phase (t/P mod 1)
p=pd.read_csv('../epochphot/5931796001411431808.csv'); p=p[np.isfinite(p.g_flux)&(p.g_flux>0)]
t=p.g_obs_time.values; f=p.g_flux.values/np.median(p.g_flux); e=np.sqrt((p.g_flux_error.values/np.median(p.g_flux))**2+0.003**2)
def fitF(t,f,e,nh=3):
    ph=2*np.pi*(t/P-phRV)  # phase zero at RV max
    cols=[np.ones_like(t)]
    for k in range(1,nh+1): cols+=[np.cos(k*ph),np.sin(k*ph)]
    A=np.vstack(cols).T; w=1/e**2
    x,*_=np.linalg.lstsq(A*np.sqrt(w)[:,None],f*np.sqrt(w),rcond=None)
    r=f-A@x; s2=max(np.sum(w*r**2)/(len(t)-A.shape[1]),1); cov=np.linalg.inv((A*w[:,None]).T@A)*s2
    return x,np.sqrt(np.diag(cov))
x,ex=fitF(t,f,e)
print('ALL (N=%d): a1c=%.4f±%.4f a1s=%.4f±%.4f | a2c=%.4f±%.4f a2s=%.4f±%.4f | a3c=%.4f a3s=%.4f'%(len(t),x[1],ex[1],x[2],ex[2],x[3],ex[3],x[4],ex[4],x[5],x[6]))
print('  (ellipsoidal: a2c<0 dominant i.e. flux max at RV quadrature -> cos2phi with phi=0 at RV max gives +? ; a1c sign gives unequal minima)')
edges=np.percentile(t,[0,33.3,66.7,100])
for i in range(3):
    m=(t>=edges[i])&(t<=edges[i+1])
    x,ex=fitF(t[m],f[m],e[m],nh=2)
    A2=np.hypot(x[3],x[4]); ph2=np.degrees(np.arctan2(x[4],x[3]))/2
    print('block %d t=%.0f-%.0f N=%d: A2=%.4f±%.4f phase(2phi) offset=%.1f deg-of-2phi -> %.3f P ; A1=%.4f±%.4f'%(i,edges[i],edges[i+1],m.sum(),A2,np.hypot(ex[3],ex[4])/1.41,2*ph2,ph2/360,np.hypot(x[1],x[2]),np.hypot(ex[1],ex[2])/1.41))
