import numpy as np
from scipy.optimize import brentq
from roche import lightcurve
from rochegrid import veq
K1=82.6; Aobs=0.1075
rows=[]
for s in [0.145,0.20,0.254,0.32,0.42]:
  for q in [1.5,2,2.5,3,4,5,6,8,10]:
    xa=s*q/(1+q); vL=veq(q,1.0)
    if xa>vL: rows.append((s,q,np.nan,xa/vL,np.nan)); continue
    fill=brentq(lambda fl: veq(q,fl)-xa,0.05,1.0,xtol=1e-3)
    for inc in [50,60,70,80,90]:
        ph,F=lightcurve(q,fill,inc,phases=np.linspace(0,1,32,endpoint=False))
        A=np.vstack([np.ones_like(ph),np.cos(4*np.pi*ph),np.sin(4*np.pi*ph)]).T; c,*_=np.linalg.lstsq(A,F,rcond=None)
        rows.append((s,q,inc,xa/vL,np.hypot(c[1],c[2])))
r=np.array(rows); np.save('qgrid.npy',r)
for s in np.unique(r[:,0]):
    print('vsini/K1=%.3f (vsini=%.0f km/s):'%(s,s*K1))
    for q in np.unique(r[:,1]):
        m=(r[:,0]==s)&(r[:,1]==q)
        a=r[m]
        if np.isnan(a[0,2]): print('   q=%4.1f  R/a exceeds Roche lobe (R/RL=%.2f)'%(q,a[0,3])); continue
        print('   q=%4.1f R/RL=%.2f  A2(i=50..90)= %s'%(q,a[0,3],' '.join('%.3f'%x for x in a[:,4])))
