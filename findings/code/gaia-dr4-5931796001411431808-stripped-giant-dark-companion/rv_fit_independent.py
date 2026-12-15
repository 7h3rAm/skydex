"""Independent circular-orbit fit of Gaia DR4 epoch RVs (rv_validity_flag true, outlier_status 0).
Usage: python3 rv_fit_independent.py gaia_dr4_epoch_rv.csv
Fits gamma, K, P, T0 with an extra jitter term chosen so that chi2_red = 1; prints a blind
1-200 d periodogram, f(M) with Monte-Carlo percentiles, and split-half K values.
Obs times are Gaia TCB days since J2010.0."""
import sys, numpy as np, pandas as pd
from scipy.optimize import least_squares
f=sys.argv[1]
d=pd.read_csv(f)
d=d[(d.rv_validity_flag.astype(str).str.lower()=='true')&np.isfinite(d.radial_velocity)&(d.outlier_status==0)]
t=d.obs_time_rv.values  # Gaia time: days since J2010.0 (BJD-2455197.5)
v=d.radial_velocity.values; e=d.radial_velocity_error.values
print('N epochs',len(v),' span %.0f d'%(t.max()-t.min()))
# blind periodogram 1-200 d (circular), weighted
T=t.max()-t.min(); fr=np.arange(1/200,1/1.0,1/(20*T))
w=1/e**2; best=[]
X0=np.ones_like(t)
chi0=np.sum(w*(v-np.average(v,weights=w))**2)
dchi=np.empty(fr.size)
for i,nu in enumerate(fr):
    A=np.vstack([X0,np.cos(2*np.pi*nu*t),np.sin(2*np.pi*nu*t)]).T*np.sqrt(w)[:,None]
    c,res,*_=np.linalg.lstsq(A,v*np.sqrt(w),rcond=None)
    dchi[i]=chi0-np.sum((A@c-v*np.sqrt(w))**2)
o=np.argsort(dchi)[::-1]
P1=1/fr[o[0]]; 
# second-best peak away from first
far=[k for k in o if abs(1/fr[k]-P1)/P1>0.05][0]
print('blind best P %.4f d (dchi2 %.0f); next distinct peak P %.3f d (dchi2 %.0f)'%(P1,dchi[o[0]],1/fr[far],dchi[far]))
def model(p,t): g,K,P,T0,=p; return g+K*np.cos(2*np.pi*(t-T0)/P)
def res(p,s): return (model(p,t)-v)/np.sqrt(e**2+s**2)
p0=[np.mean(v),80,P1,t[np.argmax(v)]]
for s in [0.0]:
    r=least_squares(res,p0,args=(s,))
# fit jitter: find s with chi2_red=1
from scipy.optimize import brentq
def chired(s):
    r=least_squares(res,p0,args=(s,)); return np.sum(r.fun**2)/(len(v)-4)-1
r0=least_squares(res,p0,args=(0,)); print('chi2_red no jitter %.2f, rms resid %.1f km/s, median err %.1f'%(np.sum(r0.fun**2)/(len(v)-4),np.std(model(r0.x,t)-v),np.median(e)))
s=brentq(chired,0,50) if chired(0)>0 else 0
r=least_squares(res,p0,args=(s,))
J=r.jac; cov=np.linalg.inv(J.T@J); pe=np.sqrt(np.diag(cov))
g,K,P,T0=r.x; K=abs(K)
G=1.32712440018e11 # km^3/s^2 per Msun -> f = P K^3/(2 pi G)
fM=P*86400*K**3/(2*np.pi*G)
# MC for f(M)
rng=np.random.default_rng(1); sm=rng.multivariate_normal(r.x,cov,20000)
fs=np.abs(sm[:,2])*86400*np.abs(sm[:,1])**3/(2*np.pi*G)
print('jitter s=%.1f km/s  gamma=%.1f±%.1f  K=%.1f±%.1f  P=%.4f±%.4f d'%(s,g,pe[0],K,pe[1],P,pe[2]))
print('f(M)=%.2f Msun  (16-84%%: %.2f-%.2f; 2.5%%: %.2f)'%(fM,*np.percentile(fs,[16,84]),np.percentile(fs,2.5)))
# jackknife half splits
for name,m in [('first half',t<np.median(t)),('second half',t>=np.median(t))]:
    def rr(p): return (p[0]+p[1]*np.cos(2*np.pi*(t[m]-p[2])/P)-v[m])/np.sqrt(e[m]**2+s**2)
    q=least_squares(rr,[g,K,T0]); print(' %s: N=%d K=%.1f'%(name,m.sum(),abs(q.x[1])))
ph=((t-T0)/P)%1
pd.DataFrame({'phase':ph,'rv':v,'err':np.sqrt(e**2+s**2)}).sort_values('phase').to_csv('rv_phase.csv',index=False,float_format='%.4f')
