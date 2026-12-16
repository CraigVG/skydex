"""Flux ratios with propagated diagonal errors. The SIR wavelength column is in angstroms."""
import csv
from pathlib import Path
import numpy as np

root = Path(__file__).parent
for obj in csv.DictReader((root/'catalog.csv').open()):
    data = np.genfromtxt(root/('sir_'+obj['euclid_id']+'.csv'),delimiter=',',names=True)
    lam = data['WAVELENGTH']/10000
    valid = ((data['MASK'].astype(int)&~2)==0)&(data['NDITH']>0)&(data['VAR']>0)&np.isfinite(data['SIGNAL'])
    def band(lo,hi):
        all_pixels = (lam>=lo)&(lam<=hi)
        good = valid&all_pixels
        assert good.sum()>=.6*all_pixels.sum()
        return data['SIGNAL'][good].mean(),np.sqrt(data['VAR'][good].sum())/good.sum()
    print(obj['catwise'])
    for label,window,reference in [('CH4-J',(1.315,1.340),(1.260,1.285)),
                                   ('H2O-H',(1.480,1.520),(1.560,1.600)),
                                   ('CH4-H',(1.635,1.675),(1.560,1.600))]:
        a,sa = band(*window)
        b,sb = band(*reference)
        assert b>3*sb
        print(label,a/b,np.hypot(sa/b,a*sb/b**2))
