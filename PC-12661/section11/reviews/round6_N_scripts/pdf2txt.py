import sys; sys.path.append('/home/agent/.local/lib/python3.12/site-packages')
from pypdf import PdfReader
src,dst=sys.argv[1:3]
r=PdfReader(src)
with open(dst,'w') as f:
    for i,p in enumerate(r.pages):
        f.write('=== page %d\n'%(i+1)); f.write(p.extract_text()+'\n')
print(src,len(r.pages))
