import sys; sys.path.append('/home/agent/.local/lib/python3.12/site-packages')
import pymupdf
for d in sys.argv[1:]:
    doc=pymupdf.open(d+'/paper.pdf'); t=''.join(f'\n==PAGE {i+1}==\n'+p.get_text() for i,p in enumerate(doc)); open(d+'/paper.txt','w').write(t); print(d,doc.page_count,len(t))
