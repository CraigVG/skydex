"""Gaia-only search, followed by fixed-frequency checks on ground data. NumPy, SciPy, Astropy."""
from pathlib import Path
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar

rows = np.genfromtxt(Path(__file__).with_name('photometry.csv'),delimiter=',',names=True,dtype=None,encoding='utf8')
def series(key):
    r = rows[rows['sample']==key]
    return r['bmjd_tdb']-58000,r['mag'],r['error'],r['group']

def fit(data,f):
    t,y,e,g = data
    angles = 2*np.pi*f*t
    fixed = (g[:,None]==np.unique(g)).astype(float)
    X = np.column_stack((fixed,np.cos(angles),np.sin(angles)))/e[:,None]
    b = np.linalg.lstsq(X,y/e,rcond=None)[0]
    residual = y/e-X@b
    chi = residual@residual
    amp = np.linalg.norm(b[-2:])
    v = b[-2:]/amp
    variance = (v@np.linalg.inv(X.T@X)[-2:,-2:]@v)*max(1,chi/(len(t)-len(b)))
    return chi,amp,np.sqrt(variance),X

G = series('G')
t,y,e,_ = G
ls = LombScargle(t,y-np.median(y),e)
step = 1/(6*np.ptp(t))
peaks = []
for lo in range(1,251,25):
    f = np.arange(lo,lo+25,step)
    power = ls.power(f,method='fast',assume_regular_frequency=True)
    peaks.extend((power[j],f[j]) for j in np.argpartition(power,-18)[-18:])
best = []
for _,seed in sorted(peaks,reverse=True):
    if any(abs(seed-f)<3*step for chi,f in best):
        continue
    ans = minimize_scalar(lambda x:fit(G,seed+x*step)[0],bounds=(-1.5,1.5),method='bounded')
    best.append((ans.fun,seed+ans.x*step))
    if len(best)==14:break
chi,f = min(best)
print('Period (minutes)',1440/f,'span (yr)',np.ptp(rows['bmjd_tdb'])/365.25)
for key in ['G','tight_g','PS']:
    data = series(key)
    t,y,e,g = data
    chi,amp,err,X = fit(data,f)
    print(key,'N',len(t),'semi-amplitude (mag)',amp,err)
    if key=='G':continue
    # Sign-flip residuals in whole nights. Refit nuisance offsets in both models.
    short = X[:,:-2]
    res = y/e-short@np.linalg.lstsq(short,y/e,rcond=None)[0]
    ix = np.unique(np.floor(t),return_inverse=True)[1]
    rng = np.random.default_rng(86)
    trial = res[:,None]*rng.choice([-1.,1.],size=(ix.max()+1,9999))[ix]
    def rss(A):
        return (trial**2).sum(0)-((np.linalg.qr(A)[0].T@trial)**2).sum(0)
    print('Night controls at Gaia frequency, exceedances of 9999',sum(rss(short)/rss(X)>=(res@res)/chi))
