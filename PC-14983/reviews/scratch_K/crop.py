import pymupdf,sys
d=pymupdf.open('solution/solution.pdf'); pg=int(sys.argv[1]); y0,y1=float(sys.argv[2]),float(sys.argv[3]); dpi=int(sys.argv[4]); x0,x1=(float(sys.argv[6]),float(sys.argv[7])) if len(sys.argv)>7 else (0,1)
p=d[pg-1]; r=p.rect; p.get_pixmap(dpi=dpi,clip=pymupdf.Rect(r.width*x0,r.height*y0,r.width*x1,r.height*y1)).save(sys.argv[5])
