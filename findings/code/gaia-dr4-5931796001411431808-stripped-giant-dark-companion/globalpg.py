import numpy as np, sys
from fit import *
for sid,Pv in [(5931796001411431808,22.222073),(6769626438624892288,22.032608),(4089735513582395776,0.768123),(1375051479376039040,0.2557),(2874966759081257728,0.4799)]:
    t,v,e,d=load(sid); T=np.ptp(t)
    fs=np.arange(1/200,1/0.2,1/T/10)
    dc=np.empty(len(fs)); cr=np.empty(len(fs))
    for i,f in enumerate(fs):
        K,c0,c,x=sinfit(t,v,e,1/f); dc[i]=c0-c; cr[i]=c
    o=np.argsort(-dc)
    # distinct peaks
    peaks=[];
    for i in o:
        if all(abs(fs[i]-fs[j])>2/T for j in peaks): peaks.append(i)
        if len(peaks)==5: break
    jv=np.argmin(abs(fs-1/Pv)); w=slice(max(jv-30,0),jv+30)
    print(sid,'Pvcc',Pv,'n',len(t),'T',round(T),' top RV peaks (P,dchi2):',[(round(1/fs[i],4),round(dc[i],1)) for i in peaks],' best near Pvcc:',round(dc[w].max(),1))
