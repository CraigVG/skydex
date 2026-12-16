import csv,math
from pathlib import Path
def load(name):return csv.DictReader(Path(__file__).with_name(name).open())
row=next(load('motion.csv'))
mags={r['band']:float(r['mag_AB']) for r in load('photometry.csv')}
mu=math.hypot(float(row['j_pmra']),float(row['j_pmdec']))
print('mu (mas/yr)',mu,'g-r',mags['g']-mags['r'],'H_r',mags['r']+5*math.log10(mu/1000)+5)
print('DECam nights',row['nights'],'Euclid prediction error (arcsec)',row['euclid_miss_as'])
