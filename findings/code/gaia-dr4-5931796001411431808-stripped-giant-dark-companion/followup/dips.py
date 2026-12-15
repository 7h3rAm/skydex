import numpy as np, glob, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import median_filter
RA,DEC=243.870731,-54.661153
T=[];Fl=[];maps=[]
for f in sorted(glob.glob('tess/*s0066*.fits'))+sorted(glob.glob('tess/*s0039*.fits'))+sorted(glob.glob('tess/*s0093*.fits')):
    h=fits.open(f); d=h[1].data; w=WCS(h[2].header)
    m=(d['QUALITY']==0)&np.isfinite(d['TIME']); t=d['TIME'][m]; F=d['FLUX'][m]
    F=F-np.percentile(F.reshape(len(F),-1),20,axis=1)[:,None,None]
    x0,y0=w.all_world2pix(RA,DEC,0); ix,iy=int(round(float(x0))),int(round(float(y0)))
    ap=F[:,iy-1:iy+2,ix-1:ix+2].sum((1,2))
    k=int(1.0/np.median(np.diff(t)))|1
    det=ap/median_filter(ap,size=k,mode='nearest')
    T.append(t);Fl.append(det)
    print(f.split('/')[-1][:14],'cadence',round(np.median(np.diff(t))*1440,1),'min')
t=np.concatenate(T); y=np.concatenate(Fl); ok=np.isfinite(y); t=t[ok]; y=y[ok]
# BLS-lite: box of 0.15 d over periods 1-5 d
best=[]
for P in np.arange(1.0,5.0,0.0005):
    ph=(t/P)%1; nb=int(P/0.1); idx=(ph*nb).astype(int)
    s=np.bincount(idx,weights=1-y,minlength=nb); n=np.bincount(idx,minlength=nb)
    dep=s/np.maximum(n,1); j=np.argmax(dep*np.sqrt(n)); best.append((dep[j]*np.sqrt(n[j]),P,dep[j],j/nb))
best.sort(reverse=True); print('top dip periods:',[(round(b[1],4),round(b[2],4),round(b[3],3)) for b in best[:5]])
