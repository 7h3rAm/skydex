import subprocess
from concurrent.futures import ThreadPoolExecutor
ra,dec=243.870731,-54.661153
cats=[('J/A+A/588/A103/cat2rxs','2RXS ROSAT'),('IX/58/2sxps','Swift 2SXPS'),('IX/69/xmm4d13s','XMM 4XMM-DR13'),('B/chandra/chandra','Chandra'),('J/A+A/682/A34/erass1-m','eRASS1 main'),
('VIII/81B/sumss212','SUMSS'),('J/other/PASA/38.58/gausscut','RACS-low DR1'),('VIII/100/gleamegc','GLEAM'),('III/283/madera','RAVE DR6'),('J/MNRAS/506/150/stars','GALAH DR3'),('V/164/dr10_lrs','LAMOST'),('II/335/galex_ais','GALEX AIS'),('II/341/vphasp','VPHAS+'),('B/vsx/vsx','VSX'),('II/366/catalog','ASAS-SN vars'),('J/MNRAS/486/1907/table2','ATLAS vars?')]
def run(c):
    cat,lab=c; out=[]
    for r in (30,600):
        u=f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source={cat}&-c={ra}%20{dec}&-c.rs={r}&-out.max=200&-out=_r"
        t=subprocess.run(['curl','-s','--max-time','60',u],capture_output=True,text=True).stdout
        L=[l for l in t.split('\n') if l and not l.startswith('#')]
        n=max(len(L)-3,0); unk='Unknown' in t or 'not found' in t.lower() or len(t)<50
        out.append('ERR/nocat' if unk and n==0 else n)
    return f'{lab:14s} {cat:28s} within30"={out[0]}  within10\'={out[1]}'
with ThreadPoolExecutor(8) as ex:
    for s in ex.map(run,cats): print(s)
