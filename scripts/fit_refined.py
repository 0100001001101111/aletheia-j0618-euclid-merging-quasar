"""Refined fits: (1) A's [O III] with width fixed to B's narrow [O III] width (constrained flux),
(2) H-alpha single vs broad+narrow for both, (3) peak and flux ratios. python -I fit_refined.py <sir_dithers_dir> <out_json>"""
import sys, json
import numpy as np
from astropy.io import fits
from scipy.optimize import curve_fit

C = 299792.458
O3, O3b, HB, HA = 5008.24, 4960.30, 4862.68, 6564.61
IDS = {'A': '-946991745486929996', 'B': '-946977938486931786'}


def g(x, a, mu, s):
    return a * np.exp(-0.5 * ((x - mu) / s) ** 2)


def load(ddir, oid, which):
    h = fits.open(f'{ddir}/{oid}.fits')
    tabs = []
    for x in h:
        if which == 'COMBINED' and x.name.endswith('COMBINED1D_SIGNAL'):
            return x.data['WAVELENGTH'], x.data['SIGNAL'], x.data['VAR'], x.data['MASK'], x.header['LSF_SIG']
        if 'DITH1D' in x.name and x.name.endswith('SIGNAL') and x.header['GWA_POS'] == which:
            tabs.append((x.data, x.header['LSF_SIG']))
    w = tabs[0][0]['WAVELENGTH']; num = np.zeros(len(w)); den = np.zeros(len(w))
    for t, _ in tabs:
        good = (t['MASK'] == 0) & np.isfinite(t['SIGNAL']) & (t['VAR'] > 0)
        wt = np.where(good, 1 / np.where(t['VAR'] > 0, t['VAR'], 1), 0)
        num += wt * np.where(good, t['SIGNAL'], 0); den += wt
    f = np.where(den > 0, num / np.where(den > 0, den, 1), np.nan)
    v = np.where(den > 0, 1 / np.where(den > 0, den, 1), np.nan)
    return w, f, v, np.where(den > 0, 0, 1), float(np.mean([l for _, l in tabs]))


def sel(w, f, v, m, lo, hi):
    ok = (w > lo) & (w < hi) & np.isfinite(f) & (v > 0) & (m == 0)
    return w[ok], f[ok], np.sqrt(v[ok])


def o3_fixed(w, f, v, m, mu, s):
    x, y, e = sel(w, f, v, m, 12150, 13250)
    r = mu / O3
    def fn(x, c0, c1, a, ab):
        return c0 + c1 * (x - 12750) + g(x, a, mu, s) + g(x, a / 2.98, O3b * r, s * O3b / O3) + g(x, ab, HB * r, s * HB / O3)
    p, c = curve_fit(fn, x, y, p0=[np.median(y), 0, 0.1, 0], sigma=e, absolute_sigma=True)
    pe = np.sqrt(np.diag(c)); chi = np.sum(((y - fn(x, *p)) / e) ** 2) / (len(x) - 4)
    pe *= max(1, np.sqrt(chi))
    fl = p[2] * s * np.sqrt(2 * np.pi)
    return {'amp': p[2], 'amp_err': pe[2], 'flux': fl, 'flux_err': pe[2] * s * np.sqrt(2 * np.pi), 'chi2nu': chi}


def ha_models(w, f, v, m, lsf):
    x, y, e = sel(w, f, v, m, 16000, 17500)
    out = {}
    def one(x, c0, c1, a, mu, s):
        return c0 + c1 * (x - 16750) + g(x, a, mu, s)
    def two(x, c0, c1, a1, mu, s1, a2, s2):
        return c0 + c1 * (x - 16750) + g(x, a1, mu, s1) + g(x, a2, mu, s2)
    p1, c1 = curve_fit(one, x, y, p0=[np.median(y), 0, 0.3, 16745, 40], sigma=e, absolute_sigma=True,
                       bounds=([-np.inf, -np.inf, -5, 16400, 5], [np.inf, np.inf, 50, 17100, 500]))
    chi1 = np.sum(((y - one(x, *p1)) / e) ** 2)
    p2, c2 = curve_fit(two, x, y, p0=[np.median(y), 0, 0.2, 16745, 12, 0.2, 120], sigma=e, absolute_sigma=True,
                       bounds=([-np.inf, -np.inf, 0, 16400, 5, 0, 30], [np.inf, np.inf, 50, 17100, 40, 50, 600]))
    chi2 = np.sum(((y - two(x, *p2)) / e) ** 2)
    def kms(s, mu):
        return 2.3548 * np.sqrt(max(s ** 2 - lsf ** 2, 0)) / mu * C
    n = len(x)
    out['single'] = {'mu': p1[3], 'mu_err': np.sqrt(c1[3, 3]), 'fwhm_kms': kms(p1[4], p1[3]), 'amp': p1[2],
                     'flux': p1[2] * p1[4] * 2.5066, 'chi2': chi1, 'bic': chi1 + 5 * np.log(n)}
    out['broad_plus_narrow'] = {'mu': p2[3], 'narrow_fwhm_kms': kms(p2[4], p2[3]), 'broad_fwhm_kms': kms(p2[6], p2[3]),
                                'narrow_flux': p2[2] * p2[4] * 2.5066, 'broad_flux': p2[5] * p2[6] * 2.5066,
                                'peak_total': p2[2] + p2[5], 'chi2': chi2, 'bic': chi2 + 7 * np.log(n)}
    return out


def main(ddir, outp):
    res = {}
    for which in ('COMBINED', 'RGS000', 'RGS180'):
        RB = load(ddir, IDS['B'], which); RA = load(ddir, IDS['A'], which)
        # B narrow [O III] free fit to define template width/centre
        x, y, e = sel(*RB[:4], 12150, 13250)
        def fnB(x, c0, c1, a, mu, s, ab):
            r = mu / O3
            return c0 + c1 * (x - 12750) + g(x, a, mu, s) + g(x, a / 2.98, O3b * r, s * O3b / O3) + g(x, ab, HB * r, s * HB / O3)
        pB, cB = curve_fit(fnB, x, y, p0=[np.median(y), 0, 0.3, 12785, 15, 0], sigma=e, absolute_sigma=True)
        sB = pB[4]
        entry = {'B_O3_free': {'mu': pB[3], 'mu_err': np.sqrt(cB[3, 3]), 'sigma': sB, 'amp': pB[2],
                               'fwhm_kms': 2.3548 * np.sqrt(max(sB ** 2 - RB[4] ** 2, 0)) / pB[3] * C,
                               'flux': pB[2] * sB * 2.5066}}
        # A [O III] at B's centre*(A Ha z / B Ha z) is circular; use B's [O III] centre and width (same-z hypothesis)
        entry['A_O3_fixed_to_B'] = o3_fixed(*RA[:4], pB[3], sB)
        # also fixed at A's own H-alpha redshift
        entry['A_Ha'] = ha_models(*RA)
        entry['B_Ha'] = ha_models(*RB)
        zA = entry['A_Ha']['single']['mu'] / HA
        entry['A_O3_fixed_at_A_Ha_z'] = o3_fixed(*RA[:4], O3 * zA, sB)
        res[which] = entry
    json.dump(res, open(outp, 'w'), indent=1, default=float)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
