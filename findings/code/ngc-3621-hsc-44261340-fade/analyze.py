"""Rebuild the HSC 44261340 F814W comparison from registered stamps and native-frame fits."""
import csv, json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

base = Path(__file__).resolve().parent
with (base/'frames.csv').open() as f:
    rows = list(csv.DictReader(f))
check = json.loads((base/'checks.json').read_text())
epochs = [r for r in check['epochs'] if 'F814W' in r['filter']]
assert len(rows) == len({r['frame'] for r in rows}) == 8 and len(epochs) == 2
mag = []
fig, axes = plt.subplots(1, 2, figsize=(8, 4.4), layout='constrained')
for ax, ep in zip(axes, epochs):
    sample = [r for r in rows if r['date'] == ep['date']]
    assert len(sample) == 4 and min(float(r['edge_px']) for r in sample) > 20
    a, e, zp = np.array([[float(r[k]) for k in ('rate','rate_err','zp')] for r in sample]).T
    rate = np.average(a, weights=e**-2)
    # Preserve the original floor from the scatter of separate exposures.
    err = max(1/np.sqrt(np.sum(e**-2)), np.std(a)/np.sqrt(len(a)))
    assert abs(rate-ep['rate']) < 1e-6 and abs(err-ep['err']) < 1e-6
    mag.append(zp[0]-2.5*np.log10(rate))
    assert abs(mag[-1]-ep['m_ab']) < .0001
    print(ep['date'], 'electrons/s', rate, '+/-', err, 'two halves', a[:2].mean(), a[2:].mean())
    # The grid has 0.04 arcsec samples, north up and east left with origin='lower'.
    year = ep['date'][:4]
    z = np.loadtxt(base/(year+'.csv'), delimiter=',')
    if year == '2003':
        low, high = np.percentile(z, [8,99.5])
    norm = np.clip((z-low)/(high-low), 0, 1)
    # Identical stretch at both epochs. Resizing only sets the display scale.
    im = Image.fromarray(np.rint(255*norm[::-1]).astype('uint8'))
    im.resize((512,512),Image.Resampling.BICUBIC).save(year+'.webp',quality=88)
    ax.imshow(norm, origin='lower', cmap='gray', vmin=0, vmax=1, extent=(-2.02,2.02,-2.02,2.02))
    for side in [-1,1]:
        ax.plot([.22*side,.43*side],[0,0],lw=1.8,color='#ffb954')
    ax.plot([-1.78,-.78],[-1.73,-1.73],lw=2.1,color='white')
    ax.text(-1.28,-1.59,'1″',ha='center',color='white')
    ax.set(xticks=[],yticks=[],title=ep['date']+'   ·   F814W')
    ax.set_xlabel(f'{rate:.3f} ± {err:.3f} electrons/s')
fade = mag[1]-mag[0]
conservative = fade - 2.5*np.log10(1+3*err/rate)
clean = check['profiles']['all_DQ_zero']
dq = clean['late']['mag']-clean['pre']['mag']
ap = np.median([v['phot'][0]['mag'] for v in check['aperture'] if v['date']==epochs[0]['date']])
print('Profile fade, late +3 errors, clean pixels, aperture offset (mag)',fade,conservative,dq,mag[0]-ap)
assert tuple(round(float(x),2) for x in (fade,conservative,dq,mag[0]-ap))==(3.81,3.16,3.65,.42)
fig.savefig('figure.png',dpi=130)
