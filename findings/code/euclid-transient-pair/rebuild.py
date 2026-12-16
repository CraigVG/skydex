from pathlib import Path
import csv
root=Path(__file__).parent
for row in csv.DictReader((root/'changes.csv').open()):
    if row['band']!='VIS':continue
    d=float(row['dm'])
    print(row['id'],row['case'],'days',round(float(row['dt']),3),'mag',round(d,3),'flux ratio',round(10**(-0.4*d),3))
frame=next(csv.DictReader((root/'n395.csv').open()))
print('DECam N395 offset (arcsec)',float(frame['offset_mas'])/1000,'hours before VIS',frame['mid_hours'])
