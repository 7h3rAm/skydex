import subprocess, io, pandas as pd, numpy as np, sys
from concurrent.futures import ThreadPoolExecutor
from astropy.table import Table
sys.path.insert(0,'..')
from q import q
c=Table.read('control_giants_sel.ecsv'); ids=list(c['source_id'])+[5931796001411431808]
pos=q(f"select source_id, ra, dec, phot_g_mean_mag, bp_rp, teff, logg, mh, ebpminrp from gaiadr4.gaia_source where source_id in ({','.join(map(str,ids))})").to_pandas()
def viz(cat,ra,dec,r=1.5):
    u=f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source={cat}&-c={ra}%20{dec}&-c.rs={r}&-out.max=1&-out.all&-sort=_r"
    t=subprocess.run(['curl','-s','--max-time','60',u],capture_output=True,text=True).stdout
    L=[l for l in t.split('\n') if l and not l.startswith('#')]
    if len(L)<4: return None
    return dict(zip([h.strip() for h in L[0].split('\t')],[x.strip() for x in L[3].split('\t')]))
def one(row):
    out=dict(source_id=row.source_id)
    for cat,pre in [('II/341/vphasp','vp_'),('II/379/smssdr4','sm_')]:
        d=viz(cat,row.ra,row.dec)
        if d: out.update({pre+k:v for k,v in d.items()})
    return out
with ThreadPoolExecutor(8) as ex: rows=list(ex.map(one,[r for _,r in pos.iterrows()]))
P=pos.merge(pd.DataFrame(rows),on='source_id'); P.to_csv('phot_lead_controls.csv',index=False)
print(P.shape); print([c for c in P.columns if c.startswith('vp_') or c.startswith('sm_')][:80])
