from pathlib import Path
import csv
def load(name):return list(csv.DictReader(Path(__file__).with_name(name).open()))
for star in ['WDJ0646','WDJ0954']:
    events=[r for r in load('gaia.csv') if r['star']==star and r['event']=='True']
    print(star,len(events),'transits, maximum G depth',max(float(r['dg']) for r in events))
    for r in load('differences.csv'):
        if r['star']==star and float(r['dm'])>0.10 and float(r['offset'])<0.5:
            print(r['exp'],r['ref'],r['band'],round(float(r['dm']),3),round(float(r['offset']),3))
