"""Reads tau_alpha(T) off the vector figures of the sources (needs pymupdf).  usage: digitise_tau.py <tau.pdf of arXiv:2209.08861> <P_mean_and_tau.pdf of arXiv:2305.00219> (from the arXiv source archives)"""
import sys
import warnings; warnings.filterwarnings('ignore')
import pymupdf as fitz, collections
def marks(fn, filt):
    p=fitz.open(fn)[0]; out=[]
    for x in p.get_drawings():
        r=x['rect']; w,h=r.width,r.height
        if filt(x,w,h): out.append(((r.x0+r.x1)/2,(r.y0+r.y1)/2,round(w,2),round(h,2),tuple(round(c,2) for c in (x.get('color') or ())),tuple(round(c,2) for c in (x.get('fill') or ()))))
    return out
m=marks(sys.argv[1],lambda x,w,h:4<w<30 and 4<h<30)
print('scalar tau.pdf: 1/T, T, tau')
for a in m:
    it=(a[0]-115.91)/7.719; lt=(502.19-a[1])/78.76
    print('%.2f T=%.4f tau=%.4g'%(it,1/it if it>0 else 0,10**lt),a[2:])
m=marks(sys.argv[2],lambda x,w,h:2<w<14 and 2<h<14)
c=collections.Counter((a[2:]) for a in m); print(c)
print('tensor tau: (panel b)')
for a in m:
    if a[0]>400:
        print(round(a[0],2),round(a[1],2),a[2:])
