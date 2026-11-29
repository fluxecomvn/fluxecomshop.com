# Chặng 11: đo trùng lặp giữa các trang cùng khuôn (shingle 5 chữ, Jaccard) trên phần <article>.
import re, html, sys, itertools, glob
sys.stdout.reconfigure(encoding='utf-8')
def sh(f):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<article.*?</article>', s, re.S).group(0)
    m = re.sub(r'<section class="related">.*?</section>|<aside class="more">.*?</aside>|<div class="sources">.*?</div>', ' ', m, flags=re.S)
    w = html.unescape(re.sub(r'<[^>]+>', ' ', m)).lower().split()
    return {' '.join(w[i:i+5]) for i in range(len(w) - 4)}
files = sys.argv[1:] or sorted(glob.glob('www/bai-viet/ban-chai-cho-be-*/index.html'))
import os
S = {os.path.basename(os.path.dirname(f)): sh(f) for f in files}
worst = 0
for a, b in itertools.combinations(S, 2):
    j = len(S[a] & S[b]) / len(S[a] | S[b]); worst = max(worst, j)
    print(f'{a} ~ {b}: {j:.0%}')
print(f'Trùng cao nhất: {worst:.0%}  ->', 'ĐẠT (<30%)' if worst < 0.30 else 'CẦN VIẾT RIÊNG THÊM')
