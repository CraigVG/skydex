import csv,statistics
from pathlib import Path
data=list(csv.DictReader(Path(__file__).with_name('ztf_r.csv').open()))
for day in [58833,58836]:
   rows=sorted((float(r['mjd']),float(r['rel'])) for r in data if int(float(r['mjd']))==day)
   print(day,len(rows),round((rows[-1][0]-rows[0][0])*1440,2),'minutes')
   print('first and last 10 medians',*[statistics.median(y for x,y in sub) for sub in [rows[:10],rows[-10:]]])
