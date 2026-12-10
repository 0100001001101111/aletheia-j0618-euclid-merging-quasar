"""Morphology audit of J0618-4841 cutouts. Model: per band, two Moffat point sources sharing one PSF shape
(the point-source hypothesis), then (a) free individual widths, (b) + a third component at the intermediate
position. Reports positions, separation, flux ratio, widths, residual light near the intermediate object.
python -I morph_fit.py <vis.fits> <h.fits> <out_json> <out_png>"""
import sys, json
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt

POS = {'A': (94.6991869, -48.6929721), 'B': (94.6978058, -48.6931798), 'I': (94.698634, -48.692938)}
PIX = 0.1  # arcsec/pix


def moffat(X, Y, f, x0, y0, al, beta=2.5):
    r2 = (X - x0) ** 2 + (Y - y0) ** 2
    norm = (beta - 1) / (np.pi * al ** 2)
    return f * norm * (1 + r2 / al ** 2) ** (-beta)


def run(path, band, axrow, out):
    d = fits.getdata(path).astype(float); w = WCS(fits.getheader(path)); zp = fits.getheader(path)['MAGZERO']
    ny, nx = d.shape; Y, X = np.mgrid[0:ny, 0:nx]
    edge = np.concatenate([d[:8].ravel(), d[-8:].ravel(), d[:, :8].ravel(), d[:, -8:].ravel()])
    bg = np.median(edge); sd = 1.4826 * np.median(np.abs(edge - bg)); img = d - bg
    p = {k: w.world_to_pixel_values(*v) for k, v in POS.items()}
    fwhm2al = lambda fw, b=2.5: fw / (2 * np.sqrt(2 ** (1 / b) - 1))
    al0 = fwhm2al(1.8 if band == 'VIS' else 5.0)

    # model 1: shared PSF
    def m1(q):
        return q[7] + moffat(X, Y, q[0], q[1], q[2], q[6]) + moffat(X, Y, q[3], q[4], q[5], q[6])
    q0 = [img.sum() * .3, *p['A'], img.sum() * .6, *p['B'], al0, 0]
    r1 = least_squares(lambda q: ((m1(q) - img) / sd).ravel(), q0)
    # model 2: free widths
    def m2(q):
        return q[8] + moffat(X, Y, q[0], q[1], q[2], q[6]) + moffat(X, Y, q[3], q[4], q[5], q[7])
    r2 = least_squares(lambda q: ((m2(q) - img) / sd).ravel(), list(r1.x[:7]) + [r1.x[6], r1.x[7]])
    # model 3: shared PSF + third point source near I (position free within 0.5")
    def m3(q):
        return m1(q[:8]) + moffat(X, Y, q[8], q[9], q[10], q[6])
    lb = [-np.inf] * 8 + [-np.inf, p['I'][0] - 5, p['I'][1] - 5]; ub = [np.inf] * 8 + [np.inf, p['I'][0] + 5, p['I'][1] + 5]
    r3 = least_squares(lambda q: ((m3(q) - img) / sd).ravel(), list(r1.x) + [1e-3 * img.sum(), *p['I']], bounds=(lb, ub))
    res = {}
    for name, r, m in (('shared_psf', r1, m1), ('free_widths', r2, m2), ('shared_psf_plus_I', r3, m3)):
        chi2 = float(np.sum(r.fun ** 2)); k = len(r.x)
        res[name] = {'chi2': chi2, 'npar': k, 'bic': chi2 + k * np.log(img.size), 'params': [float(v) for v in r.x]}
    q = r1.x
    fA, fB = q[0], q[3]
    res['sep_arcsec'] = float(np.hypot(q[1] - q[4], q[2] - q[5]) * PIX)
    res['flux_ratio_A_over_B'] = float(fA / fB)
    res['mag_A'] = float(zp - 2.5 * np.log10(fA)); res['mag_B'] = float(zp - 2.5 * np.log10(fB))
    fw = lambda al, b=2.5: 2 * al * np.sqrt(2 ** (1 / b) - 1) * PIX
    res['shared_fwhm_arcsec'] = float(fw(q[6]))
    res['free_fwhm_A_B_arcsec'] = [float(fw(r2.x[6])), float(fw(r2.x[7]))]
    res['centroid_offsets_from_gaia_arcsec'] = {'A': float(np.hypot(q[1] - p['A'][0], q[2] - p['A'][1]) * PIX),
                                                 'B': float(np.hypot(q[4] - p['B'][0], q[5] - p['B'][1]) * PIX)}
    res['I_component'] = {'flux': float(r3.x[8]), 'x': float(r3.x[9]), 'y': float(r3.x[10]),
                          'mag': float(zp - 2.5 * np.log10(r3.x[8])) if r3.x[8] > 0 else None,
                          'delta_bic_vs_two_psf': float(res['shared_psf_plus_I']['bic'] - res['shared_psf']['bic']),
                          'offset_from_MER_I_arcsec': float(np.hypot(r3.x[9] - p['I'][0], r3.x[10] - p['I'][1]) * PIX)}
    resid = img - m1(r1.x)
    ap = (X - p['I'][0]) ** 2 + (Y - p['I'][1]) ** 2 <= 4 ** 2  # 0.4" radius aperture
    res['I_aperture_residual'] = {'sum': float(resid[ap].sum()), 'sigma': float(sd * np.sqrt(ap.sum())),
                                  'snr': float(resid[ap].sum() / (sd * np.sqrt(ap.sum())))}
    # residual light in annulus around B, NE side (visual halo) vs SW side
    rB = np.hypot(X - q[4], Y - q[5])
    ann = (rB > 4) & (rB < 12)
    res['B_annulus_residual_snr'] = float(resid[ann].sum() / (sd * np.sqrt(ann.sum())))
    rA = np.hypot(X - q[1], Y - q[2]); annA = (rA > 4) & (rA < 12)
    res['A_annulus_residual_snr'] = float(resid[annA].sum() / (sd * np.sqrt(annA.sum())))
    res['bg_sigma'] = float(sd)
    for j, (im, t) in enumerate(((img, 'data'), (m1(r1.x), 'model 2 PSF'), (resid, 'residual'))):
        axrow[j].imshow(im, origin='lower', cmap='RdBu_r' if t == 'residual' else 'gray_r',
                        vmin=-5 * sd, vmax=(5 * sd if t == 'residual' else np.percentile(img, 99.5)))
        axrow[j].set_title(f'{band} {t}')
        for n, v in p.items():
            axrow[j].plot(*v, 'g+', ms=10)
    out[band] = res


def main(vis, h, oj, opng):
    fig, ax = plt.subplots(2, 3, figsize=(13, 9)); out = {}
    run(vis, 'VIS', ax[0], out); run(h, 'H', ax[1], out)
    plt.tight_layout(); plt.savefig(opng, dpi=75)
    out['VIS_minus_H'] = {'A': out['VIS']['mag_A'] - out['H']['mag_A'], 'B': out['VIS']['mag_B'] - out['H']['mag_B']}
    json.dump(out, open(oj, 'w'), indent=1)


if __name__ == '__main__':
    main(*sys.argv[1:5])
