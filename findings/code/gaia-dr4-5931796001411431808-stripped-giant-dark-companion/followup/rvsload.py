import numpy as np, pandas as pd, glob
def load_epochs(d, rvfile):
    rv=pd.read_csv(rvfile)
    out=[]
    for f in glob.glob(d+'/*.csv'):
        s=pd.read_csv(f); tid=s.transit_id.iloc[0]
        r=rv[rv.transit_id==tid]
        if len(r)==0: continue
        r=r.iloc[0]
        w=s.wavelength.values; fl=s.flux.values; fe=s.flux_error.values
        out.append(dict(tid=tid,t=r.obs_time_rv,rv=r.radial_velocity,rve=r.radial_velocity_error,valid=str(r.rv_validity_flag)=='True',w=w,f=fl,fe=fe))
    return sorted(out,key=lambda x:x['t'])
