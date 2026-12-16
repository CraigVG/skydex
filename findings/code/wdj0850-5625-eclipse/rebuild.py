"""Print the inverse-variance timing solution and the displayed TESS profile. Standard library."""
import csv
from pathlib import Path
from statistics import mean,median,stdev
from math import sqrt

def rows(name):
    with Path(__file__).with_name(name).open() as f:
        return list(csv.DictReader(f))

solutions = rows('timing.csv')
w = [float(r['formal_error_days'])**-2 for r in solutions]
print('Period, formal error (days)',sum(float(r['period_days'])*v for r,v in zip(solutions,w))/sum(w),1/sqrt(sum(w)))
phot = [(float(r['minute']),float(r['deficit_tot'])) for r in rows('tess.csv')]
print('Minutes from predicted minimum, N, mean loss (electrons/s), standard error')
for m in range(-48,49,3):
    samples = [y for t,y in phot if m-1.5<=t<m+1.5]
    center = median(samples)
    scale = 1.4826*median(abs(y-center) for y in samples)
    kept = [y for y in samples if abs(y-center)<=4*max(1e-6,scale)]
    print(m,len(kept),mean(kept),stdev(kept)/sqrt(len(kept)))
