from pathlib import Path
import csv,math,statistics,collections
rows=list(csv.DictReader(Path(__file__).with_name("measurements.csv").open()))

assert len({(r['object'],r['obsTime']) for r in rows})==len(rows)
for name in sorted(set(r['object'] for r in rows)):
   subset=sorted([r for r in rows if r['object']==name],key=lambda r:r['obsTime'])
   a,b=subset[0],subset[-1]
   x=math.radians(float(b['ra'])-float(a['ra']))
   d,e=map(math.radians,[float(a['dec']),float(b['dec'])])
   delta=math.hypot(math.sin((e-d)/2),math.sqrt(math.cos(d)*math.cos(e))*math.sin(x/2))
   print(name,len(subset),a['obsTime'],b['obsTime'],round(7200*math.degrees(math.asin(delta)),3),'arcsec')

from datetime import datetime
for h in csv.DictReader(Path(__file__).with_name('history.csv').open()):
   new=max(r['obsTime'] for r in rows if r['object']==h['object'])
   for dt in [h['last'],new]:
      print(h['object'],round((datetime.fromisoformat(dt.replace('Z','+00:00'))-datetime.fromisoformat(h['first'].replace('Z','+00:00'))).total_seconds()/86400,2),'days')
