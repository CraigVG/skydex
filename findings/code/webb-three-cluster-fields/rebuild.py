"""Recompute visit PSF totals, uncertainties, and the February-to-August change."""
from pathlib import Path
from collections import defaultdict
from statistics import median,stdev
from math import sqrt,hypot
import csv
here=Path(__file__).resolve().parent
def rows(name):
    with (here/name).open() as f:return list(csv.DictReader(f))
def run():
    groups=defaultdict(list)
    for r in rows('exposures.csv'):
        if r['total_njy']:groups[r['visit'],r['filter']].append(r)
    fade=[]
    for r in rows('photometry.csv'):
        if r['method']!='PSF':continue
        q=groups[r['visit'],r['filter']]
        f=[float(t['total_njy']) for t in q]
        sky=median(float(t['sky_njy']) for t in q if t['sky_njy'])
        total=median(f);se=max(sky,stdev(f) if len(f)>1 else 0)/sqrt(len(f))
        assert abs(total-float(r['total_njy']))<.001 and abs(se-float(r['error_njy']))<.001
        if '0416' in r['field'] and r['filter']=='F277W':fade.append((r['date'],total,se))
        print(r['visit'],r['filter'],round(total,3),round(se,3))
    jan,feb,aug=sorted(fade)
    print('F277W February minus August in sigma',round((feb[1]-aug[1])/hypot(feb[2],aug[2]),2))
if __name__=='__main__':run()
