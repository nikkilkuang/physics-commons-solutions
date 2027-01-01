# run as: python3 -I pdf2txt.py file.pdf ; -I hides the user site, so append it explicitly (never the cwd)
import sys,os
sys.path.append(os.path.expanduser('~/.local/lib/python3.12/site-packages'))
import fitz
d=fitz.open(sys.argv[1])
print('\n'.join(f'=== page {i+1} ===\n'+p.get_text() for i,p in enumerate(d)))
