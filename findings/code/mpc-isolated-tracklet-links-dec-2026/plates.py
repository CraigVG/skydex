"""Display two PS1 3π r warps on one tangent plane. Not a new orbit fit.

Requires requests, Astropy, NumPy and Pillow. Source: STScI PS1 Image Cutout
Service, skycell 1790.019. Archive file suffixes identify exposures, not
midpoints. The search centers come from the 20 Dec MPC orbit for 2013 XS45
propagated to F51 with light time and offset by the median residual of the
three P109rbA positions. These positions guide the display only. No pixel
from either visit entered the link proposal. The chart uses MPC data only.
"""
import io
from pathlib import Path

import numpy as np
import requests
from astropy.io import fits
from astropy.time import Time, TimeDelta
from astropy.wcs import WCS
from PIL import Image

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parents[1] / 'assets' / ROOT.name
FRAMES = [('61569', 109.3835529, 20.4760654), ('62723', 109.3813555, 20.4783397)]
WIDTH = 16  # arcsec
SIZE = 512
server = 'https://ps1images.stsci.edu/cgi-bin/fitscut.cgi'
session = requests.Session()
session.trust_env = False
session.headers['User-Agent'] = 'python-requests'


def stamp(suffix, ra, dec):
    filename = f'/rings.v3.skycell/1790/019/rings.v3.skycell.1790.019.wrp.r.56638_{suffix}.fits'
    url = f'{server}?red={filename}&ra={ra:.7f}&dec={dec:.7f}&size=160&format=fits'
    response = session.get(url, timeout=40)
    response.raise_for_status()
    with fits.open(io.BytesIO(response.content)) as hdus:
        h, a = hdus[0].header, hdus[0].data.astype(float)
    assert h['FPA.TELESCOPE'] == 'PS1' and h['FPA.FILTER'].startswith('r.')
    start = Time(h['MJD-OBS'], format='mjd', scale=h['TIMESYS'].lower())
    mid = (start + TimeDelta(h['EXPTIME']/2, format='sec')).utc
    src = WCS(h)
    grid = WCS(naxis=2)
    grid.wcs.crpix = [(SIZE + 1)/2]*2
    grid.wcs.crval = np.mean([x[1:] for x in FRAMES], axis=0)
    grid.wcs.ctype = ['RA---TAN', 'DEC--TAN']
    grid.wcs.cdelt = np.array([-1, 1]) * WIDTH / SIZE / 3600
    # North is positive y in the WCS, top is row zero in the saved WebP.
    row, col = np.indices((SIZE, SIZE))
    x, y = src.world_to_pixel_values(*grid.pixel_to_world_values(col, SIZE-1-row))
    ix, iy = np.floor(x).astype(int), np.floor(y).astype(int)
    assert min(ix.min(), iy.min()) >= 0 and max(ix.max(), iy.max()) < 159
    fx, fy = x-ix, y-iy
    med = np.nanmedian(a)
    assert np.isfinite(a[iy, ix]).all()
    # Locate the brightest smoothed pixel within 1.25 arcsec of the search
    # center. Compare with the same sky position in the other exposure.
    offsets = np.arange(-6, 7)
    weights = np.exp(-0.5*(offsets/1.8)**2)
    weights /= weights.sum()
    smooth = np.nan_to_num(a-med)  # masked pixels outside the plate contribute zero weight
    for axis in (0, 1):
        smooth = np.apply_along_axis(lambda z: np.convolve(z, weights, 'same'), axis, smooth)
    # Display the same Gaussian-smoothed field used for the peak test.
    # No inpainting. Omit pixels near any mask from the scatter and peak test.
    valid = np.isfinite(a)
    support = valid.astype(float)
    for axis in (0, 1):
        support = np.apply_along_axis(lambda z: np.convolve(z, weights, 'same'), axis, support)
    print("Minimum valid weight", support[iy, ix].min())
    assert support[iy, ix].min() > 0.95
    smooth /= np.maximum(support, 0.01)
    background = smooth[support > 0.999]
    sc = np.median(np.abs(background-np.median(background)))*1.4826
    b = ((1-fy)*((1-fx)*smooth[iy, ix]+fx*smooth[iy, ix+1])
         + fy*((1-fx)*smooth[iy+1, ix]+fx*smooth[iy+1, ix+1]))
    assert np.isfinite(b).all() and sc > 0
    rendered = np.clip(65+19*(b-np.median(background))/sc, 0, 255).astype('uint8')
    Image.fromarray(rendered).save(OUT/f'ps1-{suffix}.webp', quality=87, method=6)
    cx, cy = src.world_to_pixel_values(ra, dec)
    yy, xx = np.indices(a.shape)
    peak = np.nanargmax(np.where((np.hypot(xx-cx, yy-cy) < 5) & (support > 0.999), smooth, np.nan))
    py, px = np.unravel_index(peak, a.shape)
    sky = src.pixel_to_world(px, py)
    gx, gy = grid.world_to_pixel(sky)
    print(suffix, mid.isot, 'UTC, crosshair', round(float((gx+.5)/SIZE), 3),
          round(float(1-(gy+.5)/SIZE), 3), 'peak / field scatter', round(smooth[py, px]/sc, 2))
    return sky, src, smooth/sc


if __name__ == '__main__':
    visits = [stamp(*args) for args in FRAMES]
    print('Peak separation (arcsec)', round(visits[0][0].separation(visits[1][0]).arcsec, 2))
    for i, (sky, _, _) in enumerate(visits):
        _, other, image = visits[1-i]
        x, y = other.world_to_pixel(sky)
        print('Same sky pixel in other visit / field scatter', round(image[round(float(y)), round(float(x))], 2))
