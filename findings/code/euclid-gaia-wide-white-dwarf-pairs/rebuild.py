import csv,math
from pathlib import Path
rows=list(csv.DictReader(Path(__file__).with_name('catalog.csv').open()))
assert len(rows)==len({r['id'] for r in rows})==len({r['host'] for r in rows})==13
for r in rows:
    f=lambda k:float(r[k])
    sep=f('sep_as')*1000/f('parallax_mas')
    assert abs(sep-f('au'))<0.01
    diff=math.hypot(f('mu_e')-f('host_pm_e'),f('mu_n')-f('host_pm_n'))
    speed=4.74047*diff/f('parallax_mas')
    print(r['id'],round(sep),round(diff,2),round(speed,2))
for key in ['baseline_yr','au','E_shift','E_turn','E_shuffle']:
    vals=[float(r[key]) for r in rows]
    print(key,min(vals),max(vals))
print('Simon overlaps',sum(r['simon']=='True' for r in rows))
