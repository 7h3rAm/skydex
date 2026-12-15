import numpy as np, pandas as pd, os
G=6.674e-11; MS=1.989e30
def load(sid):
    fn=f'epochrv/{sid}.csv'
    if not os.path.exists(fn) or os.path.getsize(fn)<200: return None
    d=pd.read_csv(fn)
    d=d[(d.rv_validity_flag.astype(str).str.lower()=='true') & np.isfinite(d.radial_velocity) & np.isfinite(d.radial_velocity_error)]
    c=d[d.outlier_status==0]
    if len(c)>=6: d=c
    # obs_time_rv is BJD-2455197.5 (Gaia TCB days)
    return d.obs_time_rv.values.astype(float), d.radial_velocity.values.astype(float), d.radial_velocity_error.values.astype(float), d
def sinfit(t,v,e,P,nph=200):
    w=1/e**2; best=None
    chi0=np.sum(w*(v-np.sum(w*v)/np.sum(w))**2)
    # linear LSQ: v = g + a cos + b sin
    ph=2*np.pi*t/P
    A=np.vstack([np.ones_like(t),np.cos(ph),np.sin(ph)]).T
    Aw=A*np.sqrt(w)[:,None]; vw=v*np.sqrt(w)
    x,*_=np.linalg.lstsq(Aw,vw,rcond=None)
    chi=np.sum(w*(v-A@x)**2)
    K=np.hypot(x[1],x[2]); phi=np.arctan2(x[2],x[1])
    return K,chi0,chi,x
def fM(P,K): return P*86400*(K*1e3)**3/(2*np.pi*G)/MS
def analyze(sid,P,nboot=200,seed=0):
    r=load(sid)
    if r is None: return None
    t,v,e,d=r
    n=len(t)
    if n<6: return dict(source_id=sid,n_rv=n)
    K,chi0,chi,x=sinfit(t,v,e,P)
    dof=max(n-3,1); s=max(1,np.sqrt(chi/dof))  # inflate errors if fit poor
    rng=np.random.default_rng(seed); Ks=[]
    for i in range(nboot):
        j=rng.integers(0,n,n)
        if len(np.unique(j))<4: continue
        Ks.append(sinfit(t[j],v[j],e[j],P)[0])
    Ks=np.array(Ks)
    sK=np.std(Ks)
    f=fM(P,K); f16=fM(P,np.percentile(Ks,16)); 
    return dict(source_id=sid,n_rv=n,K=K,sigK=sK,K16=np.percentile(Ks,16),dchi2=chi0-chi,chi2_red=chi/dof,fM=f,fM16=f16,
                rv_range=np.ptp(v),med_err=np.median(e),gamma=x[0])
def Kpred(P,M1,q,inc=90):
    M2=q*M1; a3=G*(M1+M2)*MS*(P*86400)**2/(4*np.pi**2)
    return (2*np.pi*G*MS/(P*86400))**(1/3)*M2*np.sin(np.radians(inc))/(M1+M2)**(2/3)/1e3
def pgrid(t,v,e,P0,frac=0.003,n=None):
    T=np.ptp(t); df=1/T/20; f0=1/P0
    fs=np.arange(f0*(1-frac),f0*(1+frac),df)
    out=np.array([sinfit(t,v,e,1/f)[1]-sinfit(t,v,e,1/f)[2] for f in fs])
    i=np.argmax(out); return 1/fs[i], out[i], fs, out
def pgrid(t,v,e,P0,frac=0.003,n=None):
    # vectorised: weighted 3-param LSQ at all trial frequencies at once
    T=np.ptp(t); df=1/T/20; f0=1/P0
    fs=np.arange(f0*(1-frac),f0*(1+frac),df)
    w=1/e**2; ph=2*np.pi*np.outer(fs,t); C=np.cos(ph); S=np.sin(ph)
    W=w.sum(); sc=(C*w).sum(1); ss=(S*w).sum(1); scc=(C*C*w).sum(1); sss=(S*S*w).sum(1); scs=(C*S*w).sum(1)
    sv=(w*v).sum(); svc=(C*w*v).sum(1); svs=(S*w*v).sum(1)
    M=np.zeros((len(fs),3,3)); M[:,0,0]=W; M[:,0,1]=M[:,1,0]=sc; M[:,0,2]=M[:,2,0]=ss; M[:,1,1]=scc; M[:,2,2]=sss; M[:,1,2]=M[:,2,1]=scs
    b=np.stack([np.full(len(fs),sv),svc,svs],1)
    x=np.linalg.solve(M,b[...,None])[...,0]
    chi0=np.sum(w*(v-sv/W)**2)
    red=(x*b).sum(1)-sv**2/W   # chi2 reduction
    i=np.argmax(red); return 1/fs[i], red[i], fs, red
