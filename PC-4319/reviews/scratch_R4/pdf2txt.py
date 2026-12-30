# usage: python3 -I pdf2txt.py in.pdf out.txt   (text extraction only)
import sys, pypdf
r = pypdf.PdfReader(sys.argv[1])
t = '\n'.join(p.extract_text() for p in r.pages)
open(sys.argv[2], 'w').write(t)
print(len(r.pages), 'pages', len(t), 'characters')
