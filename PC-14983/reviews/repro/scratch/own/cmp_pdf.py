import pymupdf,sys
a=pymupdf.open('reviews/repro/scratch/orig/solution/solution.pdf'); b=pymupdf.open('reviews/repro/solution/solution.pdf')
print('pages delivered/rebuilt:',len(a),len(b)); print('metadata',a.metadata.get('creationDate'),b.metadata.get('creationDate'))
print('text equal on all pages:',all(p.get_text()==q.get_text() for p,q in zip(a,b)))
d=0
for p,q in zip(a,b):
    x,y=p.get_pixmap(dpi=60),q.get_pixmap(dpi=60); d+=x.samples!=y.samples
print('pages with different rendering at 60 dpi:',d)
