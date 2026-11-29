import re, glob, os, html
for f in sorted(glob.glob('**/index.html', recursive=True)) + ['index.html']:
    s = open(f, encoding='utf-8').read()
    imgs = re.findall(r'<img[^>]*>', s)
    rows = []
    for t in imgs:
        src = re.search(r'src="([^"]+)"', t).group(1)
        alt = html.unescape(re.search(r'alt="([^"]*)"', t).group(1)) if 'alt=' in t else None
        kb = os.path.getsize(src.lstrip('/')) // 1024
        rows.append((src.split('/')[-1], kb, len(alt.split()) if alt else 0))
    total = sum(r[1] for r in rows)
    bad = [r for r in rows if r[1] >= 200 or r[2] < 5]
    print(f'{f:55s} imgs={len(rows):2d} total={total:4d}KB  weak={bad}')
