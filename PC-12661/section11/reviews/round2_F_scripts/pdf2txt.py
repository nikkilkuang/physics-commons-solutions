import sys; sys.path.append('/home/agent/.local/lib/python3.12/site-packages')
from pypdf import PdfReader
r=PdfReader(sys.argv[1])
out=open(sys.argv[2],'w')
for i,p in enumerate(r.pages):
    out.write(f"\n=== page {i+1}\n"+p.extract_text())
print(len(r.pages))
