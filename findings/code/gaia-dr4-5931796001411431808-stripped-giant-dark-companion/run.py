import numpy as np, pandas as pd, sys
from astropy.table import Table
from fit import *
P0=Table.read('parent_vcc_mmmr3gt0p5.ecsv').to_pandas()
nss=Table.read('vcc_nss.ecsv').to_pandas(); eb=Table.read('vcc_eb.ecsv').to_pandas()
ids=[int(x) for x in open(sys.argv[1]).read().split()]
mode=sys.argv[2] if len(sys.argv)>2 else 'real'
rows=[]
rng=np.random.default_rng(42)
for sid in ids:
    s=P0[P0.source_id==sid]
    if len(s)==0: continue
    s=s.iloc[0]
    r=load(sid)
    if r is None: continue
    t,v,e,d=r
    if len(t)<6: rows.append(dict(source_id=sid,n_rv=len(t))); continue
    Pv=float(s.period); sP=float(s.period_error) if np.isfinite(s.period_error) else 1e-4*Pv
    def one(t,v,e,Pc):
        frac=max(5*sP,2e-4*Pc)/Pc
        Pb,dc,_,_=pgrid(t,v,e,Pc,frac)
        K,chi0,chi,x=sinfit(t,v,e,Pb)
        # bootstrap
        Ks=[]
        for i in range(200):
            j=rng.integers(0,len(t),len(t))
            if len(np.unique(j))<4: continue
            Ks.append(sinfit(t[j],v[j],e[j],Pb)[0])
        Ks=np.array(Ks)
        return Pb,K,np.std(Ks),np.percentile(Ks,16),chi0-chi,chi/max(len(t)-3,1)
    if mode=='real': trials=[(t,Pv)]
    elif mode=='wrongP': trials=[(t,Pv*1.37+0.11)]
    elif mode=='shuffle': trials=[(rng.permutation(t),Pv) for k in range(10)]
    for tt,Pc in trials:
        Pb,K,sK,K16,dc,cr=one(tt,v,e,Pc)
        M1=float(s.mass_flame) if np.isfinite(s.mass_flame) else 1.0
        Kp=Kpred(Pb,M1,float(s.mmmr3))
        rows.append(dict(source_id=sid,mode=mode,G=s.phot_g_mean_mag,bp_rp=s.bp_rp,plx=s.parallax,ruwe=s.ruwe,ipd_mp=s.ipd_frac_multi_peak,
            sb2=s.rv_assumed_sb2,P_vcc=Pv,P_rv=Pb,mmmr=s.mmmr,mmmr3=s.mmmr3,M1=M1,mass_flame=s.mass_flame,radius_flame=s.radius_flame,teff=s.teff_gspphot,
            n_rv=len(tt),K=K,sigK=sK,K16=K16,dchi2=dc,chi2r=cr,fM=fM(Pb,K),fM16=fM(Pb,K16),Kpred=Kp,
            in_nss=sid in set(nss.source_id), nss_type=';'.join(nss[nss.source_id==sid].solution_type.astype(str)),
            in_eb=sid in set(eb.source_id), eb_model=';'.join(eb[eb.source_id==sid].model_type.astype(str))))
o=pd.DataFrame(rows)
if 'K' in o:
    o['C1']=(o.dchi2>=30)&(o.K/o.sigK>=5)
    o['C2']=(o.fM>=0.5)&(o.fM16>=0.3)
    o['C3']=o.K>=0.6*o.Kpred
    o['C4']=(o.sb2.astype(str).str.lower()!='true')&(~o.nss_type.str.contains('SB2'))
    o['C5']=(o.ruwe<1.4)&(o.ipd_mp<=5)
    o['pass']=o.C1&o.C2&o.C3&o.C4&o.C5
o.to_csv(f'results_{sys.argv[1].replace(".txt","")}_{mode}.csv',index=False)
print(mode, len(o), 'fitted', o.K.notna().sum() if 'K' in o else 0)
if 'K' in o: print(o[['C1','C2','C3','C4','C5','pass']].sum())
