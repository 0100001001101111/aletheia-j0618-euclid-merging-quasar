"""Cone search a list of VizieR catalogues on a mirror, with known-positive control positions.
python -I vizier_cone.py <mirror_base> <out_json>"""
import sys, json, hashlib, urllib.request, urllib.parse

TARGET = (94.6985, -48.6931)
# catalogue -> (description, control ra, control dec) ; control = a row known to exist in that catalogue
CATS = {
    'VII/294': ('Milliquas v8 (Flesch 2023)', 150.33583, 55.89708),      # Q0957+561
    'J/ApJS/269/61': ('Dawes+2023 DESI lens candidates', 12.3029, -56.3601),  # DESI-012.3029-56.3601
    'J/A+A/685/A130': ('Gaia FPR GravLens candidates 2024', 30.5410, -43.3235),  # J0202-4319 (A+)
    'J/MNRAS/520/3305': ('Lemon+2023 lensed QSO candidates', None, None),
    'J/ApJ/925/162': ('Chen+2022 dual QSO candidates (varstrometry/Gaia)', None, None),
    'J/MNRAS/479/4345': ('Lemon+2018 Gaia lensed QSOs', None, None),
    'J/A+A/674/A1': ('Gaia DR3 summary (control only)', None, None),
    'II/328': ('AllWISE', None, None),
    'J/ApJS/236/24': ('Assef+2018 WISE AGN R90', None, None),
    'J/A+A/672/A146': ('Gaia DR3 QSO candidates list', None, None),
}


def cone(base, cat, ra, dec, r_arcsec):
    q = urllib.parse.urlencode({'-source': cat, '-c': f'{ra} {dec}', '-c.rs': r_arcsec, '-out.max': 200,
                                '-out.add': '_r', '-out': '**', '-sort': '_r'})
    url = f'{base}/viz-bin/asu-tsv?{q}'
    body = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'tap-audit-client'}), timeout=240).read()
    txt = body.decode('utf-8', 'replace')
    rows = [l for l in txt.splitlines() if l and not l.startswith('#') and not l.startswith('-') and not l.startswith('_r')]
    err = [l for l in txt.splitlines() if 'Error' in l or 'not found' in l.lower()]
    tables = [l for l in txt.splitlines() if l.startswith('#Name')]
    return {'url': url, 'sha256': hashlib.sha256(body).hexdigest(), 'tables': tables, 'n_lines_nonheader': len(rows),
            'rows_head': rows[:12], 'errors': err[:5]}


def main(base, outp):
    res = {}
    for cat, (desc, cra, cdec) in CATS.items():
        e = {'desc': desc}
        try:
            e['target_10arcsec'] = cone(base, cat, *TARGET, 10)
            if cra is not None:
                e['control_10arcsec'] = cone(base, cat, cra, cdec, 10)
        except Exception as ex:
            e['exception'] = repr(ex)
        res[cat] = e
        print(cat, desc, 'target_lines=', e.get('target_10arcsec', {}).get('n_lines_nonheader'),
              'control_lines=', e.get('control_10arcsec', {}).get('n_lines_nonheader'), e.get('exception', ''),
              e.get('target_10arcsec', {}).get('errors', ''))
    json.dump(res, open(outp, 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
