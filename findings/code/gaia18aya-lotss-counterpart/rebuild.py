from pathlib import Path
import csv,math
rows=list(csv.DictReader(Path(__file__).with_name('positions.csv').open()))
a,b=float(rows[0]['ra']),float(rows[0]['dec'])
for r in rows:
   dx=(float(r['ra'])-a)*3600*math.cos(math.radians(b))
   dy=(float(r['dec'])-b)*3600
   print(r['source'],dx,dy,math.hypot(dx,dy),'arcsec')
