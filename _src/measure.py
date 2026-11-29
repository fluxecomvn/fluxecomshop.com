import re, html, sys
s = open(sys.argv[1], encoding='utf-8').read()
m = re.search(r'<article.*</article>', s, re.S).group(0)
t = html.unescape(re.sub(r'<[^>]+>', ' ', m))
print('words', len(t.split()))
print('title', len(re.search('<title>(.*?)</title>', s).group(1)), 'desc', len(re.search(r'name="description" content="(.*?)"', s).group(1)))
print('h1', len(re.findall('<h1', s)), 'h2', len(re.findall('<h2', m)), 'internal links', len(re.findall(r'href="/', m)), 'imgs without alt', len(re.findall(r'<img(?![^>]*alt=)', m)))
first = t.split('Trả lời nhanh:')[1].split('Trong bài này')[0]
print('quick answer words', len(first.split()))
print('leftover tokens', re.findall(r'\{[A-Z]+[^}]*\}', s))
