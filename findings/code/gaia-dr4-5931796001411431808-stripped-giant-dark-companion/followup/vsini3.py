import numpy as np
from vsini import *
from scipy.optimize import least_squares
c=Table.read('control_giants_sel.ecsv'); CP={}
for sid in c['source_id']:
    P_=prepE(load_epochs(f'ctrl/{sid}',f'ctrl/{sid}_rv.csv'))
    if len(P_)>=8: CP[sid]=(P_,np.median([e['rv'] for e in P_]))
T=np.nanmedian(np.array([stack(Pc,lambda e,m=med: m)[0] for sid,(Pc,med) in CP.items()]),0)
P=22.2078; L=prepE(load_epochs('rvs_epoch','../epochrv/5931796001411431808.csv'))
t=np.array([e['t'] for e in L]); v=np.array([e['rv'] for e in L])
K,_,_,x=sinfit(t,v,np.full(len(t),6.),P); model=lambda tt: x[0]+x[1]*np.cos(2*np.pi*tt/P)+x[2]*np.sin(2*np.pi*tt/P)
res=v-model(t); print('residuals sorted:',np.round(np.sort(res),1))
# eccentric fit
def kep(p,tt):
    g,K,e,w,tp,Pp=p; M=2*np.pi*(tt-tp)/Pp; E=M.copy()
    for _ in range(30): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return g+K*(np.cos(nu+w)+e*np.cos(w))
best=None
for tp0 in np.linspace(0,P,12):
    r=least_squares(lambda p: (kep(p,t)-v)/6.,[x[0],K,0.05,0.5,tp0,P],bounds=([-300,0,0,-10,-100,P-0.05],[100,300,0.6,10,100,P+0.05]))
    if best is None or r.cost<best.cost: best=r
print('eccentric fit: e=%.3f K=%.1f rms=%.1f (circ rms %.1f)'%(best.x[2],best.x[1],np.sqrt(np.mean((kep(best.x,t)-v)**2)),np.sqrt(np.mean(res**2))))
for clip in [99,25,15]:
    keep=[e for e,r in zip(L,res) if abs(r)<clip]
    S,d=stack(keep,lambda e: model(e['t'])); print('orbit-model stack, |res|<%d: N=%d raw broadening %.0f'%(clip,len(keep),fitv(S,d,T)[0]))
S,d=stack(L,lambda e: kep(best.x,e['t'])); print('eccentric-model stack raw %.0f'%fitv(S,d,T)[0])
S,d=stack(L,lambda e: e['rv']); print('epoch-RV stack raw %.0f'%fitv(S,d,T)[0])
# bootstrap the lead measurement (epochs resampled) for both methods
for name,vf in [('orbit',lambda e: model(e['t'])),('epochRV',lambda e: e['rv'])]:
    bs=[]
    for b in range(40):
        idx=rng.integers(0,len(L),len(L)); S,d=stack([L[i] for i in idx],vf); bs.append(fitv(S,d,T)[0])
    print(name,'bootstrap raw broadening median %.0f 16-84 %.0f-%.0f'%(np.median(bs),*np.percentile(bs,[16,84])))
