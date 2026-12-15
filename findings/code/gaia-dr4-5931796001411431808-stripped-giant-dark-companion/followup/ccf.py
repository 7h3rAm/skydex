import numpy as np, pandas as pd
from rvsload import load_epochs
C=299792.458
lg=np.linspace(np.log(846.5),np.log(869.5),4000); dv=(lg[1]-lg[0])*C  # ~1.5 km/s/pix
def tolog(w,f,fe):
    m=np.isfinite(f)&np.isfinite(fe)&(fe>0)
    fi=np.interp(lg,np.log(w[m]),f[m],left=np.nan,right=np.nan); ei=np.interp(lg,np.log(w[m]),fe[m],left=np.nan,right=np.nan)
    return fi,ei
def norm(fi):
    # continuum ~ running 95th pct approximated by quadratic fit to upper envelope
    x=np.arange(len(fi)); m=np.isfinite(fi)
    p=np.polyfit(x[m],fi[m],2)
    for it in range(5):
        r=fi-np.polyval(p,x); s=np.nanstd(r[m]); mm=m&(r>-0.5*s); p=np.polyfit(x[mm],fi[mm],2)
    return fi/np.polyval(p,x)
def shift(arr,v):  # shift log spectrum by velocity v (positive = redshift)
    return np.interp(lg-v/C,lg,arr,left=np.nan,right=np.nan)
def ccf(f,e,tmpl,vs):
    # template tmpl is 1-normalised line depth (positive in lines); f normalised
    d=1-f; w=1/e**2
    out=[]
    for v in vs:
        t=shift(tmpl,v); m=np.isfinite(d)&np.isfinite(t)&np.isfinite(w)
        out.append(np.sum(w[m]*d[m]*t[m])/np.sqrt(np.sum(w[m]*t[m]**2)))
    return np.array(out)
def prep(sid_dir,rvfile,meanfile=None):
    E=load_epochs(sid_dir,rvfile)
    for e in E:
        fi,ei=tolog(e['w'],e['f'],e['fe']); c=np.nanmedian(fi)
        e['fn']=norm(fi); e['en']=ei/np.polyval(np.polyfit(np.arange(len(fi))[np.isfinite(fi)],fi[np.isfinite(fi)],2),np.arange(len(fi)))
    return E
