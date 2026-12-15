import numpy as np, pandas as pd, sys
from fit import load, sinfit
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def harm(t,y,w,P,nh=2):
    cols=[np.ones_like(t)]
    for k in range(1,nh+1): cols+= [np.cos(2*np.pi*k*t/P), np.sin(2*np.pi*k*t/P)]
    A=np.vstack(cols).T; x,*_=np.linalg.lstsq(A*np.sqrt(w)[:,None],y*np.sqrt(w),rcond=None)
    # parameter errors
    cov=np.linalg.inv((A*w[:,None]).T@A); r=y-A@x; s2=np.sum(w*r**2)/(len(t)-A.shape[1])
    return x,np.sqrt(np.diag(cov)*s2),A
fig,axs=plt.subplots(2,2,figsize=(10,7))
for col,(sid,P) in enumerate([(5931796001411431808,22.2078),(6769626438624892288,22.0175)]):
    t,v,e,d=load(sid)
    K,c0,c,x=sinfit(t,v,e,P)
    # RV max phase: v=g+a cos+b sin -> max at phi=atan2(b,a)/(2pi)
    phRVmax=(np.arctan2(x[2],x[1])/(2*np.pi))%1
    p=pd.read_csv(f'epochphot/{sid}.csv'); p=p[np.isfinite(p.g_mag)&np.isfinite(p.g_flux_error)]
    tp=p.g_obs_time.values; m=p.g_mag.values; me=1.0857*p.g_flux_error.values/p.g_flux.values
    me=np.sqrt(me**2+0.003**2)
    h,he,A=harm(tp,m,1/me**2,P,2)
    a1=np.hypot(h[1],h[2]); a2=np.hypot(h[3],h[4])
    # brightness max = mag minimum of 2nd harmonic: mag term a2c cos(2phi)+a2s sin(2phi), minimum at 2phi = atan2(b,a)+pi
    ph2min=((np.arctan2(h[4],h[3])+np.pi)/(2*np.pi*2))%0.5
    dphi=((ph2min-phRVmax+0.25)%0.5)-0.25
    print(sid,'nphot',len(tp),'A1(P) mag=%.4f±%.4f  A2(P/2) mag=%.4f±%.4f'%(a1,np.hypot(he[1],he[2])/1.414,a2,np.hypot(he[3],he[4])/1.414),
          'phase(RV max)=%.3f, phase(light max from P/2 term)=%.3f  offset mod 0.5 = %.3f (ellipsoidal expects 0)'%(phRVmax,ph2min,dphi))
    # null: random phase offset distribution trivial uniform in [-0.25,0.25]
    phr=(t/P)%1; php=(tp/P)%1
    axs[0,col].errorbar(phr,v,e,fmt='o'); pp=np.linspace(0,1,200); axs[0,col].plot(pp,x[0]+x[1]*np.cos(2*np.pi*pp)+x[2]*np.sin(2*np.pi*pp)); axs[0,col].set_title(f'Gaia DR4 {sid} P={P} d'); axs[0,col].set_ylabel('RV km/s')
    axs[1,col].plot(php,m,'.',ms=3); axs[1,col].invert_yaxis(); axs[1,col].set_ylabel('G mag'); axs[1,col].set_xlabel('phase (t/P mod 1)')
    for a in axs[:,col]: a.axvline(phRVmax,ls=':',c='r'); a.axvline((phRVmax+0.5)%1,ls=':',c='b')
plt.tight_layout(); plt.savefig('phasecheck.png',dpi=90)
