"""Print page and context of regex hits in a PDF. Usage: python -I find_in_pdf.py <pdf> <regex> [context]"""
import re,sys,logging
logging.disable(logging.CRITICAL)
sys.path.insert(0,'tmp_pip')
try:
    from pypdf import PdfReader
except Exception as e:
    print('no pypdf here:',e); raise SystemExit(2)
r=PdfReader(sys.argv[1]); pat=re.compile(sys.argv[2],re.S); ctx=int(sys.argv[3]) if len(sys.argv)>3 else 400
print(sys.argv[1].split('/')[-1],'pages:',len(r.pages))
for i,p in enumerate(r.pages,1):
    t=re.sub(r'\s+',' ',p.extract_text() or '')
    for m in pat.finditer(t):
        print(f'-- p.{i}: {t[max(0,m.start()-20):m.end()+ctx]}')
