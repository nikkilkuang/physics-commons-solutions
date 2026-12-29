import re
for f in ('/workspace/README.md', '/workspace/section11/carryover.md', '/workspace/section11/map.md', '/workspace/section11/short_version.md'):
    L = open(f, encoding='utf8').read().split('\n'); bad = []; n = None
    for i, l in enumerate(L, 1):
        if l.startswith('|'):
            c = len(re.findall(r'(?<!\\)\|', l))
            if n is None: n = c
            elif c != n: bad.append((i, c, n))
        else: n = None
    t = '\n'.join(L); disp = t.count('$$'); t2 = t.replace('$$', '')
    odd = [i for i, l in enumerate(t2.split('\n'), 1) if len(re.findall(r'(?<!\\)\$', l)) % 2]
    ob = [i for i, l in enumerate(L, 1) if '\\left' in l and l.count('\\left') - l.count('\\leftarrow') != l.count('\\right') - l.count('\\rightarrow') - l.count('\\rightharpoonup')]
    br = [i for i, p in enumerate(re.split(r'\n\n', t), 1) if p.replace('\\{', '').replace('\\}', '').count('{') != p.replace('\\{', '').replace('\\}', '').count('}')]
    print(f, 'table rows with a wrong number of columns:', bad, '| $$ count', disp, '| lines with an odd number of $:', odd, '| unbalanced left/right:', ob, '| paragraphs with unbalanced braces:', br)
