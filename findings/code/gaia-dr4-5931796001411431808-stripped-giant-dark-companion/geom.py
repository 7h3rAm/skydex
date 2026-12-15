import numpy as np
from scipy.optimize import brentq
G=6.674e-11; MS=1.989e30; RS=6.957e8
def eggleton(q): # q = M1/M2, returns RL/a for star 1
    return 0.49*q**(2/3)/(0.6*q**(2/3)+np.log(1+q**(1/3)))
for sid,P,f,A,R,Rerr in [(5931796001411431808,22.2078,1.299,0.1075,9.70,0.6),(6769626438624892288,22.0175,0.671,0.0828,10.64,0.8)]:
    print('==',sid,'P',P,'f',f,'flux semi-amp',A,'R',R)
    for M1 in [0.4,0.7,1.0,1.3]:
        sols=[]
        for inc in np.arange(30,90.1,1):
            s3=np.sin(np.radians(inc))**3
            M2=brentq(lambda m: (m*np.sin(np.radians(inc)))**3/(M1+m)**2-f,1e-3,500)
            a=(G*(M1+M2)*MS*(P*86400)**2/(4*np.pi**2))**(1/3)/RS
            q=M2/M1; Aell=1.54*(R/a)**3*q*np.sin(np.radians(inc))**2
            fill=R/(eggleton(M1/M2)*a)
            sols.append((inc,M2,a,Aell,fill))
        sols=np.array(sols)
        ok=sols[(sols[:,4]<=1.0)]
        # inclinations reproducing observed amplitude within +-30% (model uncertainty)
        m=ok[np.abs(ok[:,3]/A-1)<0.3]
        print('  M1=%.1f  i=90: M2=%.2f a=%.1f Rsun fill=%.2f Aell_pred=%.3f | amp-consistent & R<=RL: %s'%(M1,sols[-1,1],sols[-1,2],sols[-1,4],sols[-1,3],
              ('i=%d-%d deg, M2=%.2f-%.2f'%(m[:,0].min(),m[:,0].max(),m[:,1].min(),m[:,1].max())) if len(m) else 'none'))
