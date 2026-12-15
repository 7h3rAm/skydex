import numpy as np
from sb2 import *
cool_rot=linetmpl(CAT,[45,50,50],[0.3,0.4,0.4])
xs=np.array([-0.4,-0.2,0.15,0.2,0.3,0.5])
res=build(good); M=search(res,good,cool_rot,xs); print('real data, rotating cool template: max S/N per x',{a:round(M[i].max(),1) for i,a in enumerate(xs)})
for frac in [0.15,0.25,0.4]:
    for xr in [0.2,0.5]:
        resI=build(good,inj=(frac,xr,cool_rot)); M=search(resI,good,cool_rot,xs)
        print(f'inject cool rotating companion F2/F1={frac} x=M1/M2={xr}: S/N at true x = {M[list(xs).index(xr)].max():.1f}; max over unphysical x<0 = {M[xs<0].max():.1f}')
