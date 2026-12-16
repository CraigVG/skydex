from pathlib import Path
import csv,math,statistics,collections
rows=list(csv.DictReader(Path(__file__).with_name("measurements.csv").open()))

t=[float(r['mjd'])*24 for r in rows]
def slope(field):
   y=[3600*float(r[field]) for r in rows]
   return sum((a-statistics.mean(t))*(b-statistics.mean(y)) for a,b in zip(t,y))/sum((a-statistics.mean(t))**2 for a in t)
rate=math.hypot(slope('ra')*math.cos(math.radians(statistics.mean(float(r['dec']) for r in rows))),slope('dec'))
print(len(rows),max(t)-min(t),'hours',rate,'arcsec per hour')
print('median template S/N',statistics.median(float(r['template_snr']) for r in rows))
