import csv,math
from pathlib import Path
import numpy as np
def read(name):return list(csv.DictReader(Path(__file__).with_name(name).open()))
r=read('orbit.csv')[0]
p=float(r['P_days'])
s=read('velocities.csv')
assert len(set(v['night'] for v in s))==9
def fit(rows):
    phases=np.array([(float(v['t_bary'])%p)/p*2*math.pi for v in rows])
    y=np.array([float(v['rv']) for v in rows])
    err=np.array([float(v['sigma']) for v in rows])
    ins=sorted(set(v['inst'] for v in rows))
    A=np.array([[float(v['inst']==j) for j in ins] for v in rows])
    W=np.column_stack((A,np.sin(phases),np.cos(phases)))
    def ls(x):return np.linalg.lstsq(x/err[:,None],y/err,rcond=None)[0]
    print(len(rows),'nights, circular K km/s',np.linalg.norm(ls(W)[-2:]),'constant vs sinusoid chi-square',*[np.sum(((y-x@ls(x))/err)**2) for x in [A,W]])
fit(s[:-1]);fit(s)
print('added night minus full Gaia prediction (km/s)',float(s[-1]['rv'])-float(r['prediction_kms']))
