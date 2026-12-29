import sys; sys.path.append('/home/agent/.local/lib/python3.12/site-packages'); import pypdf
r = pypdf.PdfReader(sys.argv[1]); out = []
for i, p in enumerate(r.pages):
    out.append(f"\n===== page {i+1} =====\n" + p.extract_text())
open(sys.argv[2], 'w').write("\n".join(out)); print(len(r.pages), "pages")
