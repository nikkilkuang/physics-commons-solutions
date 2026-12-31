import re, unicodedata, difflib
import pymupdf
from collections import Counter
src=open('reviews/v9/solution_v9.md',encoding='utf-8').read()
doc=pymupdf.open('solution/solution.pdf')
txt='\n'.join(p.get_text() for p in doc)
def norm(s):
    s=unicodedata.normalize('NFKC',s)
    return s
s1=norm(src); s2=norm(txt)
# decimals such as 41.2, 0.724775, 1.9267
d1=re.findall(r'\d+\.\d+',s1); d2=re.findall(r'\d+\.\d+',s2)
print(len(d1),len(d2))
c1,c2=Counter(d1),Counter(d2)
print('only source',c1-c2); print('only pdf',c2-c1)
sm=difflib.SequenceMatcher(None,d1,d2,autojunk=False)
for t in sm.get_opcodes():
    if t[0]!='equal': print(t, d1[t[1]:t[2]], d2[t[3]:t[4]])
# integers with >=3 digits
i1=Counter(re.findall(r'(?<![\d.])\d{3,}(?![\d.])',s1)); i2=Counter(re.findall(r'(?<![\d.])\d{3,}(?![\d.])',s2))
print('ints only source',i1-i2); print('ints only pdf',i2-i1)
