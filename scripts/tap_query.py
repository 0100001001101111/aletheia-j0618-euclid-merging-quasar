"""Minimal TAP sync query to CSV with a receipt line. python -I tap_query.py <endpoint> <out.csv> "<ADQL>" """
import sys, hashlib, json, datetime, urllib.request, urllib.parse

ep, out, q = sys.argv[1], sys.argv[2], sys.argv[3]
data = urllib.parse.urlencode({'REQUEST': 'doQuery', 'LANG': 'ADQL', 'FORMAT': 'csv', 'QUERY': q}).encode()
req = urllib.request.Request(ep, data=data, headers={'User-Agent': 'tap-audit-client'})
body = urllib.request.urlopen(req, timeout=300).read()
open(out, 'wb').write(body)
rec = {'utc': datetime.datetime.utcnow().isoformat(), 'endpoint': ep, 'query': q, 'out': out,
       'sha256': hashlib.sha256(body).hexdigest(), 'bytes': len(body)}
open(out + '.receipt.json', 'w').write(json.dumps(rec, indent=1))
print(out, len(body), 'bytes', body.count(b'\n'), 'lines')
