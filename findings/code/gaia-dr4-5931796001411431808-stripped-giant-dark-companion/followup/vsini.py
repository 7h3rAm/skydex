import numpy as np, sys, glob
sys.path.insert(0,'..')
from rvsload import load_epochs
from ccf import lg, tolog, norm, shift, C
from fit import sinfit
from astropy.table import Table
W=np.exp(lg); dv=(lg[1]-lg[0])*C
rng=np.random.default_rng(1)
def prepE(E):
    out=[]
    for e in E:
        if not e['valid']: continue
        fi,ei=tolog(e['w'],e['f'],e['fe'])
        if np.sum(np.isfinite(fi))<500: continue
        out.append(dict(t=e['t'],rv=e['rv'],fn=norm(fi),w=1/(ei/np.nanmedian(fi))**2))
    return out
def rotkern(vsini,eps=0.6):
    if vsini<1: return np.array([1.0])
    n=int(np.ceil(vsini/dv)); x=np.arange(-n,n+1)*dv/vsini; x=x[abs(x)<1]
    k=(2*(1-eps)*np.sqrt(1-x**2)+np.pi*eps/2*(1-x**2)); return k/k.sum()
def broaden(f,vsini):
    k=rotkern(vsini); g=np.where(np.isfinite(f),1-f,0); return 1-np.convolve(g,k,mode='same')
def stack(P,vfun,inj_vsini=0,jitter=0):
    num=np.zeros_like(lg); den=np.zeros_like(lg)
    for e in P:
        f=e['fn']
        if inj_vsini>0: f=broaden(f,inj_vsini)
        v=vfun(e)+(rng.normal(0,jitter) if jitter>0 else 0)
        r=shift(f,-v); w=shift(e['w'],-v); m=np.isfinite(r)&np.isfinite(w)
        num[m]+=r[m]*w[m]; den[m]+=w[m]
    s=num/np.where(den>0,den,np.nan); return s/np.nanpercentile(s,90), den
mask=((W>848.5)&(W<851.5))|((W>853)&(W<856))|((W>864.5)&(W<868))
def fitv(S,den,T,grid=np.arange(0,61,1.0)):
    chi=[]
    for v in grid:
        Tb=broaden(T,v); m=mask&np.isfinite(S)&np.isfinite(Tb)&(den>0)
        A=np.vstack([np.ones(m.sum()),(W[m]-858)/10,1-Tb[m]]).T   # continuum level, slope, depth scale
        x,*_=np.linalg.lstsq(A*np.sqrt(den[m])[:,None],S[m]*np.sqrt(den[m]),rcond=None)
        chi.append(np.sum(den[m]*(S[m]-A@x)**2))
    chi=np.array(chi); i=np.argmin(chi)
    return grid[i], chi
if __name__=='__main__':
    c=Table.read('control_giants_sel.ecsv'); CP={}
    for sid in c['source_id']:
        E=load_epochs(f'ctrl/{sid}',f'ctrl/{sid}_rv.csv'); P=prepE(E)
        if len(P)>=8: CP[sid]=(P,np.median([e['rv'] for e in P]))
    # lead
    P=22.2078; L=prepE(load_epochs('rvs_epoch','../epochrv/5931796001411431808.csv'))
    t=np.array([e['t'] for e in L]); v=np.array([e['rv'] for e in L]); ev=np.full(len(t),6.)
    K,_,_,x=sinfit(t,v,ev,P); model=lambda tt: x[0]+x[1]*np.cos(2*np.pi*tt/P)+x[2]*np.sin(2*np.pi*tt/P)
    res=v-model(t); jit=np.sqrt(max(np.mean(res**2)-np.median([6.0])**2,0)); print('lead N epochs',len(L),'RV residual rms',np.sqrt(np.mean(res**2)).round(1),'-> extra jitter beyond typical error',round(jit,1))
    # control stacks & template
    stacks={sid:stack(Pc,lambda e,m=med: m) for sid,(Pc,med) in CP.items()}
    def template(excl): 
        A=np.array([stacks[s][0] for s in stacks if s!=excl]); return np.nanmedian(A,0)
    T_all=template(None)
    Sl,dl=stack(L,lambda e: model(e['t'])); vl,chil=fitv(Sl,dl,T_all)
    # also: stack lead with per-epoch measured RVs (no orbit-model jitter, but noise-aligned)
    Sm,dm=stack(L,lambda e: e['rv']); vm,_=fitv(Sm,dm,T_all)
    print('lead measured broadening (raw, orbit-model stack): %.0f km/s ; (epoch-RV stack): %.0f'%(vl,vm))
    # control calibration: measured raw broadening vs injected, with lead-like jitter (orbit residual rms ~ total, since controls use exact median RV)
    tot_jit=np.sqrt(np.mean(res**2))
    out={}
    for inj in [0,10,15,20,25,30,40]:
        ms=[]
        for sid,(Pc,med) in CP.items():
            S,d=stack(Pc,lambda e,m=med: m,inj_vsini=inj,jitter=tot_jit*0.7)
            ms.append(fitv(S,d,template(sid))[0])
        out[inj]=np.array(ms); print('inject vsini=%2d (+jitter %.1f): measured raw median %.1f, 16-84%% %.1f-%.1f'%(inj,tot_jit*0.7,np.median(ms),*np.percentile(ms,[16,84])))
    np.save('vsini_calib.npy',out,allow_pickle=True)
