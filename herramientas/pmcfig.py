"""pmcfig.py PMCID outdir : descarga XML, licencia, pies y figuras de un artículo OA de PMC (bucket AWS oficial)."""
import sys, re, os, subprocess, json
pid, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
B = 'https://pmc-oa-opendata.s3.amazonaws.com/'
def get(u, f): subprocess.run(['curl', '-s', '-m', '120', '-o', f, u]); return f
for v in ['1', '2', '3']:
    lst = subprocess.run(['curl', '-s', '-m', '60', B + f'?list-type=2&prefix={pid}.{v}/'], capture_output=True, text=True).stdout
    keys = re.findall(r'<Key>([^<]+)</Key>', lst)
    if keys: break
print(pid, 'version', v, len(keys), 'files')
meta = [k for k in keys if k.endswith('.json')]
if meta:
    m = json.load(open(get(B + meta[0], out + '/meta.json'))); print('license:', m.get('license_code') or m.get('license'))
for k in keys:
    n = k.split('/')[-1]
    if n.endswith(('.jpg', '.png', '.gif', '.xml', '.webp', '.tif')) : get(B + k, out + '/' + n)
x = open(out + '/' + [k.split('/')[-1] for k in keys if k.endswith('.xml')][0]).read()
for f in re.findall(r'<fig[^>]*>.*?</fig>', x, re.S):
    lab = re.search(r'<label>(.*?)</label>', f); g = re.findall(r'xlink:href="([^"]+)"', f)
    cap = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.search(r'<caption>(.*?)</caption>', f, re.S).group(1) if '<caption>' in f else ''))
    print('==', lab.group(1) if lab else '?', g, cap[:600])
