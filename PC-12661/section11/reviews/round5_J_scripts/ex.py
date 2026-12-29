import sys; sys.path.append('/home/agent/.local/lib/python3.12/site-packages')
import sys, pypdf
r = pypdf.PdfReader(sys.argv[1]); a, b = int(sys.argv[2]), int(sys.argv[3])
print(len(r.pages))
for i in range(a, b): print(f"--- page {i+1}"); print(r.pages[i].extract_text())
