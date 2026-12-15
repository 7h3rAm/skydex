import numpy as np
from scipy.optimize import brentq
# Roche-model ellipsoidal light curve (synchronous, circular), primary star 1 at origin, companion at x=1 (units of a)
def potential(r,l,m,n,q):  # q=M2/M1, direction cosines l (to companion), m, n (pole)
    x=r*l; y=r*m; z=r*n
    return 1/r + q*(1/np.sqrt((x-1)**2+y**2+z**2) - x) + 0.5*(1+q)*(x**2+y**2)
def L1(q):
    f=lambda x: -1/x**2 + q*(1/(1-x)**2 - 1) + (1+q)*x
    return brentq(f,1e-4,1-1e-4)
def surface(q,fill,nt=60,nphi=120):
    # fill: equivalent "polar" radius scaling: we set potential such that r_pole(Omega) = fill*r_pole(Omega_L1)
    xl=L1(q); OmL=potential(xl,1,0,0,q)
    th=(np.arange(nt)+0.5)/nt*np.pi; ph=(np.arange(nphi)+0.5)/nphi*2*np.pi
    TH,PH=np.meshgrid(th,ph,indexing='ij')
    l=np.sin(TH)*np.cos(PH); m=np.sin(TH)*np.sin(PH); n=np.cos(TH)
    rpL=brentq(lambda r: potential(r,0,0,1,q)-OmL,1e-4,xl)
    Om=potential(fill*rpL,0,0,1,q)
    # solve r for each direction by vectorised bisection
    lo=np.full(TH.shape,1e-4); hi=np.full(TH.shape,xl*1.0 if fill>=0.999 else xl)
    for it in range(50):
        mid=0.5*(lo+hi); f=potential(mid,l,m,n,q)-Om   # potential decreases outward
        lo=np.where(f>0,mid,lo); hi=np.where(f>0,hi,mid)
    r=0.5*(lo+hi)
    # gradient (numerical) for gravity & normals
    P=np.stack([r*l,r*m,r*n],-1); eps=1e-5
    def pot_xyz(x,y,z): 
        rr=np.sqrt(x**2+y**2+z**2); return 1/rr+q*(1/np.sqrt((x-1)**2+y**2+z**2)-x)+0.5*(1+q)*(x**2+y**2)
    g=np.stack([(pot_xyz(P[...,0]+eps,P[...,1],P[...,2])-pot_xyz(P[...,0]-eps,P[...,1],P[...,2]))/(2*eps),
                (pot_xyz(P[...,0],P[...,1]+eps,P[...,2])-pot_xyz(P[...,0],P[...,1]-eps,P[...,2]))/(2*eps),
                (pot_xyz(P[...,0],P[...,1],P[...,2]+eps)-pot_xyz(P[...,0],P[...,1],P[...,2]-eps))/(2*eps)],-1)
    gm=np.linalg.norm(g,axis=-1); nrm=-g/gm[...,None]   # outward normal
    dA=r**2*np.sin(TH)*(np.pi/nt)*(2*np.pi/nphi)/np.maximum(np.sum(nrm*np.stack([l,m,n],-1),-1),0.05)
    return P,nrm,gm,dA,r
def lightcurve(q,fill,inc,Teff=4800,beta=0.08,u=0.65,lam=640e-9,phases=np.linspace(0,1,64,endpoint=False)):
    P,nrm,gm,dA,r=surface(q,fill)
    T=Teff*(gm/np.average(gm,weights=dA))**beta
    h=6.626e-34;c=3e8;k=1.381e-23; I0=1/(np.exp(h*c/(lam*k*T))-1)
    i=np.radians(inc); F=[]
    for p in phases:  # phase 0: companion in front (primary at superior conj? ) -> observer direction
        a=2*np.pi*p
        # observer vector in corotating frame: phase 0 = observer along -x (companion between? no): choose obs=( -cos a sin i, sin a sin i, cos i)
        o=np.array([-np.cos(a)*np.sin(i), np.sin(a)*np.sin(i), np.cos(i)])
        mu=np.sum(nrm*o,-1); vis=mu>0
        F.append(np.sum((I0*(1-u*(1-mu))*mu*dA)[vis]))
    F=np.array(F); return phases,F/F.mean()
if __name__=='__main__':
    for q,fill,inc in [(1,1.0,90),(4.8,1.0,85),(4.8,0.9,85),(2.5,0.63,90)]:
        ph,F=lightcurve(q,fill,inc); A=np.vstack([np.ones_like(ph),np.cos(2*np.pi*ph),np.sin(2*np.pi*ph),np.cos(4*np.pi*ph),np.sin(4*np.pi*ph)]).T
        x,*_=np.linalg.lstsq(A,F,rcond=None); print(q,fill,inc,'A2=%.4f A1=%.4f  min(ph0)=%.4f min(ph0.5)=%.4f'%(np.hypot(x[3],x[4]),np.hypot(x[1],x[2]),F[0],F[32]))
