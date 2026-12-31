import pymupdf, sys
from PIL import Image
doc=pymupdf.open('solution/solution.pdf')
first,last,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
ims=[]
for n in range(first-1,min(last,len(doc))):
    pm=doc[n].get_pixmap(matrix=pymupdf.Matrix(1.55,1.55))
    ims.append(Image.frombytes('RGB',(pm.width,pm.height),pm.samples))
w=sum(i.width for i in ims); h=max(i.height for i in ims)
s=Image.new('RGB',(w,h),'white'); x=0
for i in ims: s.paste(i,(x,0)); x+=i.width
s.save(out); print(s.size)
