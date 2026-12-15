import numpy as np, sys
sys.path.insert(0,'..')
from ccf import *
from synth import *
from fit import sinfit
P=22.2078
E=[e for e in np.load('E_lead.npy',allow_pickle=True)]
good=[e for e in E if e['valid']]
t=np.array([e['t'] for e in good]); v=np.array([e['rv'] for e in good]); 
K,c0,c1,x=sinfit(t,v,np.full(len(t),6.),P)
model=lambda tt: x[0]+x[1]*np.cos(2*np.pi*tt/P)+x[2]*np.sin(2*np.pi*tt/P)
gam=x[0]; print('gamma',gam,'K',K)
def build(Elist, inj=None):
    S=[];W=[]
    for e in Elist:
        f=e['fn'].copy(); er=e['en'].copy()
        if inj is not None:
            frac,xr,tmpl=inj; v2=gam-(model(e['t'])-gam)*xr
            f=(f+frac*(1-shift(tmpl,v2)))/(1+frac)  # add companion continuum+lines, renormalise
        S.append(f); W.append(1/er**2)
    S=np.array(S); W=np.array(W)
    # giant rest-frame template via weighted mean of shifted spectra
    R=np.array([shift(s,-model(e['t'])) for s,e in zip(S,Elist)]); RW=np.array([shift(w,-model(e['t'])) for w,e in zip(W,Elist)])
    m=np.isfinite(R)&np.isfinite(RW); Rz=np.where(m,R,0); RWz=np.where(m,RW,0)
    T=np.sum(Rz*RWz,0)/np.maximum(np.sum(RWz,0),1e-9)
    res=[]
    for s,w,e in zip(S,W,Elist):
        res.append((s-shift(T,model(e['t'])), w))
    return res
def search(res,Elist,tmpl,xs,dgs=np.arange(-60,61,4)):
    M=np.zeros((len(xs),len(dgs)))
    for i,xr in enumerate(xs):
        for j,dg in enumerate(dgs):
            num=0;den=0
            for (r,w),e in zip(res,Elist):
                v2=gam+dg-(model(e['t'])-gam)*xr
                tt=shift(tmpl,v2); m=np.isfinite(r)&np.isfinite(tt)&np.isfinite(w)
                num+=np.sum(w[m]*(-r[m])*tt[m]); den+=np.sum(w[m]*tt[m]**2)
            M[i,j]=num/np.sqrt(den)   # S/N-like (sigma units if errors right)
    return M
if __name__=='__main__':
    hot=linetmpl(PASCHEN+CAT,[60]*7,[0.35,0.35,0.3,0.35,0.15,0.15,0.15])  # A-star: Paschen + weak CaT, broad
    cool=linetmpl(CAT,[25,30,30],[0.4,0.5,0.5])
    xs=np.array([-1.0,-0.6,-0.4,-0.3,-0.2,0.1,0.2,0.3,0.4,0.6,1.0])  # x=M1/M2 ; negative = unphysical in-phase (null)
    res=build(good)
    for name,tm in [('hot',hot),('cool',cool)]:
        M=search(res,good,tm,xs)
        print(name,'max S/N per x:',{round(a,2):round(M[i].max(),1) for i,a in enumerate(xs)})
    for frac in [0.05,0.10,0.20]:
        resI=build(good,inj=(frac,0.21,hot))
        M=search(resI,good,hot,xs)
        print('inject hot frac',frac,'x=0.21 -> S/N at x=0.2:',round(M[list(xs).index(0.2)].max(),1),' best x',xs[np.unravel_index(M.argmax(),M.shape)[0]])
