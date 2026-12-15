import numpy as np
from ccf import lg, C
def linetmpl(lines, widths_kms, depths):
    w=np.exp(lg); t=np.zeros_like(lg)
    for l,s,d in zip(lines,widths_kms,depths):
        t+= d*np.exp(-0.5*((w-l)/(l*s/C))**2)
    return t
CAT=[850.035,854.444,866.452]
# Paschen lines (vacuum, nm) in RVS window: Pa16 850.24, Pa15 854.69, Pa14 859.84, Pa13 866.74 (approx)
PASCHEN=[850.24,854.69,859.84,866.74]
