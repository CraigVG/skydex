import csv,statistics
from pathlib import Path
from collections import defaultdict
def load(name):return csv.DictReader(Path(__file__).with_name(name).open())
t=defaultdict(dict)
for r in load('templates.csv'):t[r['name']][r['wavelength_um']]=float(r['relative_flux'])
s=defaultdict(list)
for r in load('spectra.csv'):s[r['source'],r['dither']].append((r['wavelength_um'],float(r['flux']),float(r['sigma'])))
for src in load('catalog.csv'):
    types=[]
    for (id,d),obs in s.items():
        if id!=src['object_id'] or len(obs)<2:continue
        fits=[]
        for name,template in t.items():
            if not any(template[w] for w,y,e in obs):continue
            a=sum(y*template[w]/e**2 for w,y,e in obs)/sum((template[w]/e)**2 for w,y,e in obs)
            fits.append((sum(((y-a*template[w])/e)**2 for w,y,e in obs)/(len(obs)-1),name))
        chi,best=min(fits)
        print(id,d,len(obs),best,round(chi,2),min(f for f in fits if not f[1].startswith('T')))
        if len(obs)==81:types.append(float(best[1:]))
    assert len(types)==2
    print(src['object_id'],'median full-coverage T subtype',statistics.median(types))
