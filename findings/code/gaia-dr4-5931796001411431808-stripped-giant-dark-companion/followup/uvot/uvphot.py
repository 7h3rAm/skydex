import numpy as np, glob
from astropy.io import fits
from astropy.wcs import WCS
ZP={'um2':16.85,'uw2':17.38,'uuu':18.34}
targets={'lead':(243.870731,-54.661153),'neighbourEB_G12.9':(243.86274,-54.65563)}
for f in sorted(glob.glob('*_sk.img.gz')):
    filt=f.split('_')[0][-3:]
    with fits.open(f) as h:
        for ext in h[1:]:
            d=ext.data; w=WCS(ext.header); T=ext.header.get('EXPOSURE',np.nan)
            if d is None: continue
            yy,xx=np.indices(d.shape)
            for name,(ra,dec) in targets.items():
                x,y=w.all_world2pix(ra,dec,0)
                if not (20<x<d.shape[1]-20 and 20<y<d.shape[0]-20): print(f,ext.name,name,'off-image'); continue
                pix=abs(ext.header.get('CDELT1',1/3600*0.5))*3600 if 'CDELT1' in ext.header else 1.0
                r=np.hypot(xx-x,yy-y)*pix
                ap=r<5; an=(r>15)&(r<30)
                bkg=np.median(d[an]); src=np.sum(d[ap])-bkg*ap.sum(); err=np.sqrt(np.sum(d[ap])+ap.sum()**2*np.var(d[an])/an.sum())
                rate=src/T; erate=err/T; snr=src/err
                mag=ZP[filt]-2.5*np.log10(rate) if rate>0 else np.nan; lim=ZP[filt]-2.5*np.log10(3*erate)
                print(f'{f[:20]} {filt} ext={ext.name} T={T:.0f}s pix={pix:.2f}" {name:18s} net counts={src:7.1f}±{err:5.1f} (S/N {snr:5.1f})  mag={mag:6.2f}  3sigma limit={lim:.2f}')
