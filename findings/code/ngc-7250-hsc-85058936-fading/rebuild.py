import math,csv
from pathlib import Path
rows=list(csv.DictReader(Path(__file__).with_name('visits.csv').open()))
for r in rows:
    f=float(r['flux'])
    print(r['visit'],'nJy',round(f,2),'error',round(float(r['err']),2),'AB' if f>3*float(r['err']) else 'no secure detection',round(31.4-2.5*math.log10(f),2) if f>3*float(r['err']) else '')
print('2013 November to 2015 October change (mag)',2.5*math.log10(float(rows[1]['flux'])/float(rows[3]['flux'])))
