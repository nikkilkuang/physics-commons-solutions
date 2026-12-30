"""verify_report.py plus the text of the PDF files that were added at the end. Prints only quotations without a hit."""
import re,sys,glob,logging,io,contextlib,runpy
logging.disable(logging.CRITICAL); sys.path.insert(0,'tmp_pip')
buf=io.StringIO()
with contextlib.redirect_stdout(buf): ns=runpy.run_path('reviews/scratch_R9/verify_report.py')
norm,src,R=ns['norm'],ns['src'],ns['R']
from pypdf import PdfReader
lig={'\ufb01':'fi','\ufb00':'ff','\ufb02':'fl','\ufb03':'ffi','\u2264':'<=','\u039b':'Lambda'}
def clean(s):
    for a,b in lig.items(): s=s.replace(a,b)
    return s
for f in glob.glob('sources/pdf_v14/*.pdf')+['sources/masood/masood_yu_2015.pdf']:
    t=' '.join((p.extract_text() or '') for p in PdfReader(f).pages); src['PDF '+f.split('/')[-1]]=norm(clean(re.sub(r'- ?\n','',t)))+norm(clean(t))
n=0
for ln,l in enumerate(R.split('\n'),1):
    if l.startswith('>'): continue
    for q in re.findall(r'"([^"]{6,})"',l):
        for p in [p for p in re.split(r'\[\.\.\.\]|\.\.\.',q) if len(norm(p))>5]:
            n+=1
            if not any(norm(clean(p)).rstrip('.,;:') in t for t in src.values()): print('MISS l.%d | %s'%(ln,p[:150]))
print('quotations checked:',n)
