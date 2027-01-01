import sys; sys.path.append('~/.local/lib/python3.12/site-packages')
import pymupdf, numpy as np
from scipy.optimize import brentq
pi=np.pi
p=pymupdf.open('sources/arXiv_1412.5680/src/PHI_RINGS_kappa_5_00000.pdf')[0]; dr=p.get_drawings()
W=[(w[4],round((w[0]+w[2])/2,1),round((w[1]+w[3])/2,1)) for w in p.get_text('words')]; print(W)
tick=[]
for d in dr:
    P=[(q.x,q.y) for it in d['items'] for q in it[1:] if hasattr(q,'x')]
    if len(P)==2: tick.append((d.get('color'),d.get('width'),[tuple(round(v,2) for v in q) for q in P]))
for t in tick[:80]: print(t)
