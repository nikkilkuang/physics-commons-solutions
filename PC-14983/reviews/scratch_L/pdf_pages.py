import warnings; warnings.filterwarnings('ignore')
import pymupdf, sys
d=pymupdf.open('solution/solution.pdf'); print('pages',len(d), d.metadata.get('creator'), d.metadata.get('producer'))
txt='\n'.join(p.get_text() for p in d)
open('pdf_text.txt','w').write(txt); print(len(txt))
fonts=set()
for p in d:
    for f in p.get_fonts(): fonts.add((f[3],f[2]))
print(fonts)
for n in map(int,sys.argv[1:]):
    d[n-1].get_pixmap(dpi=100).save('p%02d.png'%n)
