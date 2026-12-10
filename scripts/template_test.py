"""Lens-consistency test: can A's H-alpha region be fit by a scaled copy of B's H-alpha line profile
(B's best broad+narrow model, continuum removed) plus A's own linear continuum? Compare with A's own Gaussian.
Also scale B's whole spectrum (incl. [O III]) to A over both windows. python -I template_test.py <sir_dithers_dir> <out_json>"""
import sys, json
import numpy as np
from astropy.io import fits
from scipy.optimize import curve_fit

IDS = {'A': '-946991745486929996', 'B': '-946977938486931786'}


def comb(ddir, oid):
    h = fits.open(f'{ddir}/{oid}.fits')
    for x in h:
        if x.name.endswith('COMBINED1D_SIGNAL'):
            d = x.data
            return d['WAVELENGTH'].astype(float), d['SIGNAL'].astype(float), d['VAR'].astype(float), d['MASK']


def g(x, a, mu, s):
    return a * np.exp(-0.5 * ((x - mu) / s) ** 2)


def main(ddir, outp):
    wA, fA, vA, mA = comb(ddir, IDS['A']); wB, fB, vB, mB = comb(ddir, IDS['B'])
    assert np.allclose(wA, wB)
    w = wA
    out = {}
    for name, (lo, hi) in {'Ha': (16000, 17500), 'OIII_Hb': (12150, 13250), 'both': (0, 0)}.items():
        if name == 'both':
            sel = (((w > 16000) & (w < 17500)) | ((w > 12150) & (w < 13250)))
        else:
            sel = (w > lo) & (w < hi)
        ok = sel & (mA == 0) & (mB == 0) & (vA > 0) & (vB > 0) & np.isfinite(fA) & np.isfinite(fB)
        x = w[ok]; yA = fA[ok]; eA = np.sqrt(vA[ok]); yB = fB[ok]; eB = np.sqrt(vB[ok])
        # B line-only: subtract B's local linear continuum per window, fitted on line-free sidebands
        lineB = np.zeros_like(yB)
        for (l0, l1, cl) in ((16000, 17500, [(16000, 16250), (17250, 17500)]), (12150, 13250, [(12150, 12300), (13000, 13250)])):
            win = (x > l0) & (x < l1)
            sb = np.zeros_like(win)
            for a, b in cl:
                sb |= (x > a) & (x < b)
            if win.sum() == 0:
                continue
            p = np.polyfit(x[sb], yB[sb], 1)
            lineB[win] = yB[win] - np.polyval(p, x[win])
        hiwin = x > 15000
        if name == 'both':
            def tmpl(xx, k, c0, c1, d0, d1):
                return k * lineB + np.where(hiwin, c0 + c1 * (x - 16750), d0 + d1 * (x - 12750))
            p0 = [0.3, np.median(yA), 0, np.median(yA), 0]
        else:
            ref = 16750 if name == 'Ha' else 12750
            def tmpl(xx, k, c0, c1):
                return k * lineB + c0 + c1 * (x - ref)
            p0 = [0.3, np.median(yA), 0]
        p, c = curve_fit(tmpl, x, yA, p0=p0, sigma=np.sqrt(eA ** 2 + (0.3 * eB) ** 2), absolute_sigma=True)
        et = np.sqrt(eA ** 2 + (p[0] * eB) ** 2)
        chi_t = float(np.sum(((yA - tmpl(x, *p)) / et) ** 2))
        out[name] = {'n': int(ok.sum()), 'template_scale_k': float(p[0]), 'k_err': float(np.sqrt(c[0, 0])),
                     'chi2_template': chi_t, 'chi2nu_template': chi_t / (len(x) - len(p))}
        if name == 'Ha':
            def own(xx, a, mu, s, c0, c1):
                return g(xx, a, mu, s) + c0 + c1 * (xx - 16750)
            q, _ = curve_fit(own, x, yA, p0=[0.05, 16745, 50, np.median(yA), 0], sigma=eA, absolute_sigma=True)
            chi_o = float(np.sum(((yA - own(x, *q)) / eA) ** 2))
            chi_t_eA = float(np.sum(((yA - tmpl(x, *p)) / eA) ** 2))
            out[name].update({'chi2_own_gaussian': chi_o, 'chi2_template_Aerr_only': chi_t_eA,
                              'delta_chi2_template_minus_own': chi_t_eA - chi_o})
    json.dump(out, open(outp, 'w'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
