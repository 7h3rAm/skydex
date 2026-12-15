import numpy as np, glob
from astropy.io import fits
from astropy.wcs import WCS
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
P=22.2078; RA,DEC=243.870731,-54.661153
# Gaia ephemeris: RV max at phase 0.047 of (t_gaia/P), t_gaia = BJD-2455197.5 ; TESS time = BJD-2457000
phRVmax=0.047
def gaia_model(t_tess):
    tg=t_tess+2457000-2455197.5; ph=(tg/P-phRVmax)%1
    return -np.cos(4*np.pi*ph)   # ellipsoidal: max at RV quadratures (ph=0,0.5)
fig,axs=plt.subplots(7,1,figsize=(9,14)); out=[]
for k,f in enumerate(sorted(glob.glob('tess/*.fits'),key=lambda s:int(s.split('-s0')[1][:3]))):
    h=fits.open(f); d=h[1].data; w=WCS(h[2].header)
    t=d['TIME']; F=d['FLUX']; q=d['QUALITY']
    m=(q==0)&np.isfinite(t)&np.all(np.isfinite(F.reshape(len(F),-1)),1); t=t[m]; F=F[m]
    x0,y0=w.all_world2pix(RA,DEC,0); ix,iy=int(round(float(x0))),int(round(float(y0)))
    # background: per-frame 20th percentile of cutout
    bkg=np.percentile(F.reshape(len(F),-1),20,axis=1)
    Fb=F-bkg[:,None,None]
    # per-pixel regression on [1, t, t^2, gaia_model] -> amplitude map
    tm=gaia_model(t); tn=(t-t.mean())/np.ptp(t)
    A=np.vstack([np.ones_like(t),tn,tn**2,tm]).T
    coef,*_=np.linalg.lstsq(A,Fb.reshape(len(t),-1),rcond=None)
    amp=coef[3].reshape(F.shape[1:]); 
    pk=np.unravel_index(np.argmax(amp),amp.shape)  # (row=y,col=x)
    ap=Fb[:,iy-1:iy+1+1,ix-1:ix+1+1].sum((1,2)) if True else None
    # aperture 3x3 centred; fit
    c2,*_=np.linalg.lstsq(A,ap,rcond=None); resid=ap-A[:,:3]@c2[:3]
    rel=c2[3]/np.median(ap)
    # free-phase fit of P/2 term
    B=np.vstack([np.ones_like(t),tn,tn**2,np.cos(4*np.pi*(t+2457000-2455197.5)/P),np.sin(4*np.pi*(t+2457000-2455197.5)/P)]).T
    c3,*_=np.linalg.lstsq(B,ap,rcond=None)
    phmax=((np.arctan2(c3[4],c3[3]))/(4*np.pi))%0.5   # phase of flux max in units of P (mod 0.5)
    off=((phmax-phRVmax+0.25)%0.5)-0.25
    sec=f.split('-s0')[1][:3]
    print(f'S{sec}: n={len(t)} target pix ({ix},{iy}) amp-map peak at (x={pk[1]},y={pk[0]}) ; 3x3 ap rel. amp of Gaia-phased ellipsoid = {rel:.4f}; free-phase flux-max offset from RV quadrature = {off:+.3f} P')
    out.append((sec,ix,iy,pk[1],pk[0],rel,off))
    axs[k].plot(t,ap/np.median(ap),'.',ms=1); axs[k].plot(t,(A@c2)/np.median(ap),'r-'); axs[k].set_title(f'S{sec}',fontsize=8)
plt.tight_layout(); plt.savefig('tess_lc.png',dpi=70)
