# sentences of the PDF rebuilt at 22:49 UTC that are not in the PDF text extracted at 22:30 UTC (pdf_text.txt = state v9)
import re, difflib, pymupdf
old=open('pdf_text.txt',encoding='utf-8').read()
doc=pymupdf.open('solution/solution.pdf')
new='\n'.join(p.get_text() for p in doc)
open('pdf_text_new.txt','w',encoding='utf-8').write(new)
def toks(s):
    s=re.sub(r'\n\d+\n','\n',s)
    s=re.sub(r'-\n(?=[a-z])','',s)
    return s.split()
a,b=toks(old),toks(new)
print('pages',len(doc),len(a),len(b))
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for t,i1,i2,j1,j2 in sm.get_opcodes():
    if t=='equal': continue
    print('---',t); print('  old:',' '.join(a[max(0,i1-8):i2+4])[:900]); print('  new:',' '.join(b[max(0,j1-8):j2+4])[:1400])
