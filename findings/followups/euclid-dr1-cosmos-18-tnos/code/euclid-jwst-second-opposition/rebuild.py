import csv,datetime,math
from pathlib import Path
def rows(filename):return list(csv.DictReader(Path(__file__).with_name(filename).open()))
for item in rows('catalog.csv'):
    data=[r for r in rows('astrometry.csv') if r['name']==item['name']]
    times=sorted(datetime.datetime.fromisoformat(r['obsTime'].replace('Z','+00:00')) for r in data)
    assert len(data)==len(set((r['stn'],r['obsTime']) for r in data))
    assert all(0<=float(r['ra'])<360 and abs(float(r['dec']))<=90 for r in data)
    print(item['alias'],len(data),times[0],times[-1],round((times[-1]-times[0]).total_seconds()/86400,3),'days',item['submission'])
    for stn in sorted(set(r['stn'] for r in data)):
        print(stn,sum(r['stn']==stn for r in data))
