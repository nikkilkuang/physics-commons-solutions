"""Every phrase in double quotes in carryover.md / map.md / README.md: does it occur in proof.md (after normalising white space, markup and formulas)?"""
import re, sys, unicodedata
def norm(s):
    s = unicodedata.normalize('NFKC', s).replace('\u2019', "'").replace('\u2013', '-').replace('\u2014', '-').replace('\u2212', '-')
    s = re.sub(r'\\(mathcal|mathsf|mathbb|mathrm|operatorname|bar|hat|tilde|overline|text|lvert|rvert|lVert|rVert|left|right|big|Big|quad|qquad)\b', '', s)
    s = re.sub(r'[\$\*\{\}\\_,;:\.\(\)\[\]\|\^]', ' ', s); s = s.replace("'", ' ')
    return re.sub(r'\s+', ' ', s).strip().lower()
P = norm(open('/workspace/prior/package/proof.md', encoding='utf8').read()); Pn = P.replace(' ', '')
for fn in ('/workspace/section11/carryover.md', '/workspace/section11/map.md', '/workspace/README.md'):
    n = bad = 0; print('==', fn)
    for i, line in enumerate(open(fn, encoding='utf8'), 1):
        for q in re.findall(r'"([^"]{4,400})"', line)+re.findall('\u201c([^\u201d]{4,400})\u201d', line):
            n += 1; parts = [p for p in re.split(r'\u2026|\.\.\.|\[[^\]]*\]', q) if len(norm(p)) > 3]
            miss = [p for p in parts if norm(p).replace(' ', '') not in Pn]
            if miss: bad += 1; print(f'  l.{i}: not found literally: {miss}')
    print(f'  {n} quoted phrases, {bad} not found literally')
