# words of a PDF page region with positions, grouped by lines: python3 -I tabwords.py file.pdf page ymin ymax
import sys,os
sys.path.append(os.path.expanduser('~/.local/lib/python3.12/site-packages'))
import fitz
d=fitz.open(sys.argv[1]); p=d[int(sys.argv[2])-1]; a,b=float(sys.argv[3]),float(sys.argv[4]); R={}
for w in p.get_text('words'):
    if a<=w[1]<=b: R.setdefault(round(w[1]/3),[]).append((round(w[0]),w[4]))
for y in sorted(R): print(y*3,' '.join(f'{x}:{t}' for x,t in sorted(R[y])))
