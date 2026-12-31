# compare the DELIVERED pdf with solution.md directly (own normalisation; no use of build_typst.py)
import pymupdf,re,unicodedata,collections
doc=pymupdf.open('solution/solution.pdf'); pages=[p.get_text() for p in doc]
out=[]
for i,t in enumerate(pages):
    ls=[l for l in t.split('\n')]
    while ls and not ls[-1].strip(): ls.pop()
    if ls[-1].strip()==str(i+1): ls.pop()
    else: print('page',i+1,'no page number at the end:',repr(ls[-1][:60]))
    out.append('\n'.join(ls))
p0=out[0].split('\n'); cont=[l for l in p0 if re.search(r'(\. ?){4,}',l)]; print('lines with leader dots:',len(cont))
open('page1.txt','w').write(out[0])
full='\n'.join(out)
src=open('solution/solution.md').read()
num=lambda x:re.findall(r'\d+\.\d+',x)
open('pdf_full.txt','w').write(full)
print('decimals pdf',len(num(full)),'source',len(num(src)))
