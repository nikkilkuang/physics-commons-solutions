import sys
sys.path.insert(0,'/tmp/refH_round3/pylib')
from pypdf import PdfReader
r=PdfReader(sys.argv[1])
with open(sys.argv[2],'w',encoding='utf8') as f:
    for i,p in enumerate(r.pages):
        f.write(f'\n=== PAGE {i+1} ===\n'); f.write(p.extract_text() or '')
print(len(r.pages))
