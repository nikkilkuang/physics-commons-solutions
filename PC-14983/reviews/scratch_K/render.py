import pymupdf,sys
dpi=int(sys.argv[1]); out=sys.argv[2]
d=pymupdf.open('solution/solution.pdf')
for i,p in enumerate(d):
    p.get_pixmap(dpi=dpi).save(f'{out}/p{i+1:02d}.png')
print(len(d))
