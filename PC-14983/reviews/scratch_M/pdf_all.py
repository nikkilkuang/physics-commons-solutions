# whole text: runs of plain words of v10 that do not occur in the PDF, and the reverse
import re, unicodedata
pdf = re.sub(r'\n=====PAGE (\d+)=====\n', '\n', open('reviews/scratch_M/pdf.txt', encoding='utf-8').read())
pdf = re.sub(r'-\n(?=[a-z])', '', pdf)
v10 = open('reviews/v10/solution_v10.md', encoding='utf-8').read()
v10 = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', v10)
def words(s):
    s = unicodedata.normalize('NFKD', s); s = ''.join(c for c in s if not unicodedata.combining(c))
    return [w.lower() for w in re.findall(r'[A-Za-z]{3,}', s)]
a, b = words(v10), words(pdf)
n = 3
A = {tuple(a[i:i+n]) for i in range(len(a)-n+1)}; B = {tuple(b[i:i+n]) for i in range(len(b)-n+1)}
ma = [i for i in range(len(a)-n+1) if tuple(a[i:i+n]) not in B]
mb = [i for i in range(len(b)-n+1) if tuple(b[i:i+n]) not in A]
print('words v10', len(a), 'PDF', len(b), '| trigrams of v10 missing in PDF', len(ma), '| of PDF missing in v10', len(mb))
def runs(ix, w):
    out, s = [], None
    for i in ix:
        if s is None: s = [i, i]
        elif i - s[1] <= 3: s[1] = i
        else: out.append(' '.join(w[s[0]:s[1]+n])); s = [i, i]
    if s: out.append(' '.join(w[s[0]:s[1]+n]))
    return out
print('v10 only:'); [print('   ', r[:150]) for r in runs(ma, a)[:40]]
print('PDF only:'); [print('   ', r[:150]) for r in runs(mb, b)[:40]]
