"""Reproduce the J1019+6713 H-beta test offline with NumPy and Matplotlib."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

base = Path(__file__).resolve().parent
g = json.loads((base/'geometry.json').read_text())
wave = g['rest_A'] * (1 + g['redshift'])
blocks = []
signals, errors, controls = [], [], []
for frame, info in g['frames'].items():
    x, y, flux, sigma = np.loadtxt(base/(frame+'.csv'), skiprows=1, delimiter=',').T
    # Five line peaks shared between detectors. Each detector gets a local
    # sky plane and an independent linear continuum for every trace.
    lines, nuisance = [], [np.ones_like(x), (x-x.mean())/20, (y-y.mean())/10]
    for name in 'ABCDG':
        cx, cy, dx, dy = info['trace'][name]
        dl = (x-cx)/dx
        off = y-cy-dl*dy-0.75
        throughput = np.interp(wave+dl, g['cal_A'], np.clip(g['response'], .05, 5),
                               left=g['response'][0], right=.05)
        profile = throughput * np.exp(-.5*(off/(1.6 if name=='G' else .78))**2)
        lines.append(profile*np.exp(-.5*(dl/85)**2))
        nuisance.extend([profile, profile*dl/250])
        if name == 'A':
            # A alone, broader in both directions, displaced in wavelength and across the trace.
            controls.append(np.column_stack([
                100*throughput*np.exp(-.5*((off-shift)/.98)**2-.5*((dl-20)/100)**2)
                for shift in (-.5, 0, .5)]))
    blocks.append(np.column_stack(lines+nuisance))
    signals.append(flux)
    errors.append(sigma)

n = len(signals[0])
data, err = np.concatenate(signals), np.concatenate(errors)
X = np.zeros((len(data), 31))
X[:n, :18] = blocks[0]
X[n:, :5] = blocks[1][:, :5]
X[n:, 18:] = blocks[1][:, 5:]
w = 1/err
def fit(matrix, y, weights):
    return np.linalg.lstsq(matrix*weights[:, None], y*weights, rcond=1e-9)[0]
for step in range(4):
    params = fit(X, data, w)
    residual = (data-X.dot(params))/err
    w = np.sqrt(np.minimum(1, 4/np.maximum(abs(residual), .001)))/err
sigma = np.sqrt(np.diag(np.linalg.pinv((X*w[:, None]).T.dot(X*w[:, None]))))
sigma *= max(1, 1.4826*np.median(abs(residual-np.median(residual))))
single = np.array([fit(m, y, v)[:5] for m,y,v in zip(blocks, signals, (w[:n], w[n:]))])
injected = np.array([fit(X, y, w)[:5] for y in np.vstack(controls).T])
ratio = params[2]/params[0]
leak = injected[:, 2]/injected[:, 0]
print('Predicted wavelength (Angstrom)', wave)
print('A B C D G joint line peaks', params[:5], 'formal errors', sigma[:5])
print('Detector fits', single, 'C/A', ratio, 'A-only C/A', leak)
assert 3.2 < ratio < 3.4 and max(leak)<.36
assert min(single[:, 2])>0 and max(single[:, 4])<0
s = np.genfromtxt(base/'spectrum.csv', names=True, delimiter=',')
fig, (ax, b) = plt.subplots(2, 1, figsize=(7.6, 5.6), layout='constrained')
for key, col in [('A','#23659c'), ('C','#be5527')]:
    y = s['flam_'+key]
    use = (s['wl_A']>=15600)&(s['wl_A']<=17100)
    show = (s['wl_A']>=15100)&(s['wl_A']<=18900)
    ax.plot(s['wl_A'][show]/1e4, y[show]/np.nanmedian(y[use]), color=col, label=key, lw=1.8)
ax.axvline(wave/1e4,ls='--',color='0.3',label='Predicted Hβ')
ax.set(xlabel='Observed wavelength (μm)', ylabel='Relative flux density',title='Euclid NISP  /  blended continuum')
ax.legend(ncol=3,frameon=False,fontsize=9)
j = np.arange(5)
b.axhline(0,color='.6',lw=.9)
b.errorbar(j,params[:5],yerr=sigma[:5],fmt='o',color='#183854',capsize=3,label='Joint fit ± formal error')
for shift,values,lab,color in zip([-.17,.17],single,['DET14','DET42'],['#cd6639','#15907b']):
    b.scatter(j+shift,values,label=lab,color=color,marker='x')
b.set(xticks=j,xticklabels=list('ABCDG'),ylabel='Line peak (fit units)',title='Five-source fit at the predicted wavelength')
b.legend(fontsize=8,frameon=False,ncol=3,loc='upper left',bbox_to_anchor=(0,-.10))
fig.savefig('figure.png',dpi=145)

# The centre of this 10.1 arcsec VIS field is the nominal system position.
from PIL import Image
vis = np.loadtxt(base/'vis.csv', delimiter=',')
v = np.arcsinh(np.maximum(0, vis[::-1]-np.median(vis))/.012)
im = Image.fromarray(np.uint8(255*np.clip(v/np.max(v),0,1)))
im.resize((512,512),Image.Resampling.BICUBIC).save('vis.webp',quality=88)
