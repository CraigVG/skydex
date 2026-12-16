import csv,math
from pathlib import Path
d=Path(__file__).parent
r=next(csv.DictReader((d/'astrometry.csv').open()))
get=lambda name:float(r[name])
t=(get('mjd_euclid')-get('mjd_catwise'))/365.25
e=(get('ra_euc')-get('ra_pm'))*math.cos(math.radians(get('dec_euc')))*3600
n=(get('dec_euc')-get('dec_pm'))*3600
f={row['band']:float(row['flux_uJy']) for row in csv.DictReader((d/'flux.csv').open())}
print('east and north mas/yr',round(e*1000/t),round(n*1000/t))
print('arcseconds and years',round(math.hypot(e,n),2),round(t,2))
print('J-H AB, W1-W2 Vega',round(-2.5*math.log10(f['j']/f['h']),2),round(get('w1mpro_pm')-get('w2mpro_pm'),2))
