import csv,math,datetime as dt
from pathlib import Path
def rows(name):return list(csv.DictReader(Path(__file__).with_name(name).open()))
catalog=rows('catalog.csv')
obs=rows('astrometry.csv')
assert len({r['object'] for r in catalog})==len(catalog)
assert set(r['object'] for r in obs)==set(r['object'] for r in catalog)
for r in catalog:
    t=[x for x in obs if x['object']==r['object']]
    assert len(t)==int(r['positions'])
    assert all(0<=float(x['ra_deg'])<360 and -90<=float(x['dec_deg'])<=90 for x in t)
    assert len({(x['site'],x['time_utc'],x['ra_deg'],x['dec_deg']) for x in t})==len(t)
    times=sorted(x['time_utc'] for x in t)
    q=float(r['a_au'])*(1-float(r['e']))
    print(r['object'],len(t),times[0],times[-1],'q (au)',round(q,4),r['status'])
print(len(catalog),'objects',len(obs),'positions')
