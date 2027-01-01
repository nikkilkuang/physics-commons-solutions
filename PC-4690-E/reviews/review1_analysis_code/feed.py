import re, sys
for f in sys.argv[1:]:
    t = open(f, encoding='utf8').read(); print('==', f, len(t))
    for e in re.findall(r'<entry>(.*?)</entry>', t, re.S):
        g = lambda k: re.sub(r'\s+', ' ', re.search(r'<%s[^>]*>(.*?)</%s>' % (k, k), e, re.S).group(1)); print(g('published')[:10], g('id')[-14:], g('title')[:120])
