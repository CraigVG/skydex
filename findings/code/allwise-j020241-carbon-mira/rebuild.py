"""NEOWISE period scan and independent SPHEREx sign test. Python 3 + NumPy."""
import csv
from itertools import combinations
from pathlib import Path
import numpy as np

def read(name):
    with Path(__file__).with_name(name).open() as f:
        return list(csv.DictReader(f))

def band_fit(t,y,period):
    w = 2*np.pi*t/period
    design = np.column_stack([np.ones(len(t)),np.sin(w),np.cos(w)])
    coef = np.linalg.lstsq(design,y,rcond=None)[0]
    return np.mean((y-design@coef)**2),coef

visits = read('visits.csv')
periods = np.arange(150.,1000.,.25)
ll = np.zeros(len(periods))
for band in ('W1','W2'):
    t,y = np.array([(float(v['mjd']),float(v['mag'])) for v in visits if v['band']==band]).T
    ll -= .5*len(t)*np.log([band_fit(t,y,p)[0] for p in periods])
p = periods[ll.argmax()]
alt = periods[np.argmax(np.where(abs(periods-413)<=15,ll,-np.inf))]
print('Period and competing alias (days)',p,alt,'log likelihood difference',ll.max()-ll[periods==alt][0])
print('Photometry at two SPHEREx visits, ordered by MJD')
fits = read('sws_fits.csv')
for epoch,lo,hi in [('E1',60900,61100),('E2',61100,1e6)]:
    rows = sorted((float(r['mjd']),float(r['wave']),float(r['f16'])) for r in read('spherex.csv')
                  if lo<=float(r['mjd'])<hi and int(r['det'])==4)
    pairs = [(a,b) for a,b in combinations(rows,2) if b[0]-a[0]>3 and abs(a[1]-b[1])<.004]
    print(epoch,'fading pairs',sum(b[2]<a[2] for a,b in pairs),'of',len(pairs))
    for period in (p,alt):
        _,coef = band_fit(t,y,period)
        phase = 2*np.pi*np.median([a[0] for a in rows])/period
        print(period,'W2 model slope sign',np.sign(coef[1]*np.cos(phase)-coef[2]*np.sin(phase)))
    values = {v['family']:float(v['chi2']) for v in fits if v['epoch']==epoch}
    print('Stored SWS fit comparison, delta chi squared',values['best_nonC']-values['best_carbon'])
