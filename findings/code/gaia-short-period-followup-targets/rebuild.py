from pathlib import Path
import csv
import numpy as np
root=Path(__file__).parent
catalog=list(csv.DictReader((root/'catalog.csv').open()))
data=list(csv.DictReader((root/'photometry.csv').open()))
for c in catalog:
    x=[r for r in data if r['source_id']==c['source_id']]
    assert len(x)==int(c['n'])
    t,g,e=np.array([[float(r[k]) for k in ('bmjd_tdb','g','error')] for r in x]).T
    t-=58000
    def fit(freq):
        arg=2*np.pi*t*freq
        M=np.column_stack([np.ones(len(t)),np.cos(arg),np.sin(arg)])/e[:,None]
        z=g/e
        b=np.linalg.lstsq(M,z,rcond=None)[0]
        return (np.sum((z-np.dot(M,b))**2),np.hypot(*b[1:]))
    f=1440/float(c['period_min'])
    grid=f+np.linspace(-.0008,.0008,801)
    best,amp,nu=min((*fit(x),x) for x in grid)
    print(c['source_id'],len(t),'minutes',round(1440/nu,5),'G semiamplitude (mag)',round(amp,4))
