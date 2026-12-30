"""print text fragments with their positions for one page (to tell upper from lower indices). usage: pdfpos.py file.pdf page ymin ymax"""
import sys
from pypdf import PdfReader
r=PdfReader(sys.argv[1]); p=r.pages[int(sys.argv[2])-1]
y0,y1=float(sys.argv[3]),float(sys.argv[4]); out=[]
def v(text,cm,tm,fd,fs):
    if text.strip():
        x=tm[4]*cm[0]+tm[5]*cm[2]+cm[4]; y=tm[4]*cm[1]+tm[5]*cm[3]+cm[5]
        out.append((round(y,2),round(x,2),text.replace('\n','\\n'),round(abs(tm[0]*fs) if fs else 0,2)))
p.extract_text(visitor_text=v)
for y,x,t,s in out:
    if y0<=y<=y1: print(f'y={y:7.2f} x={x:7.2f} size={s:5.2f} {t!r}')
