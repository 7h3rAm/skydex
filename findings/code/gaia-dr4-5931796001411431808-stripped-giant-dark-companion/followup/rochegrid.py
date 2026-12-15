import numpy as np
from scipy.optimize import brentq
from roche import surface, lightcurve
G=6.674e-11; MS=1.989e30; RS=6.957e8
P=22.2078*86400
def veq(q,fill):
    Pp,nrm,gm,dA,r=surface(q,fill,nt=40,nphi=80)
    nt,nphi=r.shape; th=(np.arange(nt)+0.5)/nt*np.pi
    V=np.sum(r**3/3*np.sin(th)[:,None])*(np.pi/nt)*(2*np.pi/nphi); return (3*V/(4*np.pi))**(1/3)
Aobs,eA=0.1075,0.003; dmin_obs=0.032  # G flux semi-amplitude of P/2 term, and minima difference (deeper at giant-behind conj)
rows=[]
for R in [9.3,9.86,10.4]:
  for f in [1.21,1.30,1.39]:
    for M1 in np.arange(0.2,1.61,0.1):
      for inc in np.arange(40,90.1,5):
        s=np.sin(np.radians(inc))
        M2=brentq(lambda m:(m*s)**3/(M1+m)**2-f,1e-3,500); q=M2/M1
        a=(G*(M1+M2)*MS*P**2/(4*np.pi**2))**(1/3)/RS; x=R/a
        vL=veq(q,1.0)
        if x>vL*1.0: rows.append((R,f,M1,inc,M2,q,x/vL,np.nan,np.nan)); continue
        fill=brentq(lambda fl: veq(q,fl)-x,0.05,1.0,xtol=1e-3)
        ph,F=lightcurve(q,fill,inc,phases=np.linspace(0,1,32,endpoint=False))
        A=np.vstack([np.ones_like(ph),np.cos(2*np.pi*ph),np.sin(2*np.pi*ph),np.cos(4*np.pi*ph),np.sin(4*np.pi*ph)]).T
        c,*_=np.linalg.lstsq(A,F,rcond=None)
        rows.append((R,f,M1,inc,M2,q,x/vL,np.hypot(c[3],c[4]),F[0]-F[16]))
r=np.array(rows); np.save('rochegrid.npy',r)
ok=np.isfinite(r[:,7])
sig=np.hypot(eA,0.15*r[:,7])   # 15% model systematic
chi=((r[:,7]-Aobs)/sig)**2
good=ok&(chi<4)
print('models',len(r),'Roche-allowed',ok.sum(),'amplitude-consistent (2 sigma incl. 15% model sys):',good.sum())
if good.sum():
    g=r[good]; print('M1 range %.1f-%.1f, i range %d-%d, M2 range %.2f-%.2f, q %.1f-%.1f, R/RL %.2f-%.2f'%(g[:,2].min(),g[:,2].max(),g[:,3].min(),g[:,3].max(),g[:,4].min(),g[:,4].max(),g[:,5].min(),g[:,5].max(),g[:,6].min(),g[:,6].max()))
    print('minima diff model range %.3f-%.3f (obs %.3f)'%(g[:,8].min(),g[:,8].max(),dmin_obs))
    for row in g[np.argsort(chi[good])][:8]: print('  R=%.2f f=%.2f M1=%.1f i=%d M2=%.2f q=%.1f R/RL=%.2f A2=%.3f dmin=%.3f'%tuple(row))
