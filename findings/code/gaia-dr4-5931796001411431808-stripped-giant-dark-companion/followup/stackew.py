import numpy as np, pandas as pd, sys
sys.path.insert(0,'..')
from rvsload import load_epochs
from ccf import lg, tolog, norm, shift, C
from synth import linetmpl, PASCHEN, CAT
from fit import sinfit
from astropy.table import Table
W=np.exp(lg)
def stack(E, vfun, inj=None):
    num=np.zeros_like(lg); den=np.zeros_like(lg)
    for e in E:
        if not e['valid']: continue
        fi,ei=tolog(e['w'],e['f'],e['fe'])
        if np.sum(np.isfinite(fi))<500: continue
        fn=norm(fi); en=ei/np.nanmedian(fi)
        if inj is not None:
            frac,tm,v2=inj; fn=(fn+frac*(1-shift(tm,v2(e['t']))))/(1+frac)
        r=shift(fn,-vfun(e)); w=shift(1/en**2,-vfun(e))
        m=np.isfinite(r)&np.isfinite(w); num[m]+=r[m]*w[m]; den[m]+=w[m]
    s=num/np.where(den>0,den,np.nan)
    return s/np.nanpercentile(s,90)   # pseudo-continuum renorm
def indices(s):
    def ew(a,b): m=(W>a)&(W<b); return np.nansum(1-s[m])*np.mean(np.diff(W))
    cont=lambda a,b: np.nanmedian(s[(W>a)&(W<b)])
    ca=ew(849.6,850.5)+ew(853.9,855.0)+ew(865.9,867.0)
    pa14=cont(858.6,859.3)*0.5+cont(860.4,861.1)*0.5-np.nanmean(s[(W>859.5)&(W<860.2)])
    return ca,pa14
if __name__=='__main__':
    P=22.2078
    E=load_epochs('rvs_epoch','../epochrv/5931796001411431808.csv')
    g=[e for e in E if e['valid']]
    K,_,_,x=sinfit(np.array([e['t'] for e in g]),np.array([e['rv'] for e in g]),np.full(len(g),6.),P)
    model=lambda t: x[0]+x[1]*np.cos(2*np.pi*t/P)+x[2]*np.sin(2*np.pi*t/P)
    S=stack(E,lambda e: model(e['t'])); res={'lead_orbitcorr':indices(S)}
    S0=stack(E,lambda e: -125.51); res['lead_constRV(smeared)']=indices(S0)
    np.save('lead_stack.npy',S)
    hot=linetmpl(PASCHEN+CAT,[60]*7,[0.35,0.35,0.3,0.35,0.15,0.15,0.15])
    for frac in [0.1,0.2,0.3]:
        Si=stack(E,lambda e: model(e['t']),inj=(frac,hot,lambda t: x[0]-(model(t)-x[0])*0.21))
        res[f'lead+inj_hot{frac}']=indices(Si)
    for k,v in res.items(): print(k,'CaT EW=%.3f nm  Pa14 index=%.4f'%v)
    c=Table.read('control_giants_sel.ecsv'); rows=[]
    for sid in c['source_id']:
        try:
            Ec=load_epochs(f'ctrl/{sid}',f'ctrl/{sid}_rv.csv'); gv=[e['rv'] for e in Ec if e['valid']]
            if len(gv)<8: continue
            med=np.median(gv); Sc=stack(Ec,lambda e: med); ca,pa=indices(Sc); rows.append((sid,len(gv),ca,pa))
        except Exception as ex: print(sid,'err',ex)
    r=np.array([(a[2],a[3]) for a in rows]); print('controls N=%d CaT EW median %.3f, std %.3f (min %.3f max %.3f); Pa14 median %.4f std %.4f'%(len(r),np.median(r[:,0]),np.std(r[:,0]),r[:,0].min(),r[:,0].max(),np.median(r[:,1]),np.std(r[:,1])))
    pd.DataFrame(rows,columns=['source_id','n','CaT_EW','Pa14']).to_csv('control_indices.csv',index=False)
    zl=(res['lead_orbitcorr'][0]-np.median(r[:,0]))/np.std(r[:,0]); zp=(res['lead_orbitcorr'][1]-np.median(r[:,1]))/np.std(r[:,1])
    print('lead z(CaT)=%.2f z(Pa14)=%.2f'%(zl,zp))
