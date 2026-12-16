"""Recover the image contrast, Gaia depths and ZTF seasonal change. Python 3 + NumPy."""
import csv
from pathlib import Path
import numpy as np

def read(name):
    with Path(__file__).with_name(name).open() as f:
        return list(csv.DictReader(f))

row = next(r for r in read('atlas1455.csv') if r['night']=='57487' and r['band']=='c')
print('J1455 Apr 9 ATLAS cyan, target and neighbour (mag, error)')
print(row['dm_diff_wd'],row['err_diff_wd'],row['dm_diff_nb'],row['err_diff_nb'])
for tag,col in [('1455','dg_mag'),('0558','delta_g'),('0514','delta_g'),('0738','delta_g')]:
    events = [r for r in read('gaia'+tag+'.csv') if r['event']=='True']
    visits = sorted(set(r['visit'] for r in events))
    depths = [np.mean([float(r[col]) for r in events if r['visit']==v]) for v in visits]
    print(tag,'Gaia N, visits, peak transit and peak visit (mag)',len(events),len(visits),
          max(float(r[col]) for r in events),max(depths))

t,y,e,w = np.array([[float(r[k]) for k in ('mjd','val','err','w')] for r in read('ztf0558.csv')]).T
rng = np.random.default_rng(4403)
def estimate(lo,hi):
    inside = (lo<=t)&(t<=hi)
    a,b = y[inside],w[inside]
    b = np.minimum(b,3*np.median(b))
    j = rng.integers(len(a),size=(2000,len(a)))
    return np.average(a,weights=b),np.average(a[j],axis=1,weights=b[j]),np.linalg.norm(e[inside]*b)/sum(b)
a,x,u = estimate(60930,61000)
b,z,v = estimate(58400,60100)
print('J0558 ZTF r fade and error (mag)',a-b,max(np.std(x-z),np.hypot(u,v)))

for row in read('localization.csv'):
    def num(k): return float(row[k])
    print(row['target'], row['survey'], row['phase'], 'loss (%), significance, offset (arcsec)',
          round(100*num('wd_flux')/num('ref_flux')),round(num('wd_flux')/num('error'),2),
          round(np.hypot(num('free_e'),num('free_n')),2))
