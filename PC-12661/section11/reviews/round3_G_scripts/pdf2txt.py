import sys; sys.path.append('/home/agent/.local/lib/python3.12/site-packages'); import pypdf
r = pypdf.PdfReader(sys.argv[1]); a=int(sys.argv[2]); b=int(sys.argv[3])
print("pages", len(r.pages))
for i in range(a-1, min(b, len(r.pages))):
    print(f"--- page {i+1}"); print(r.pages[i].extract_text())
