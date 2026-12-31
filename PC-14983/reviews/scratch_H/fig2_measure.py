# measure the drawn parabola and the drawn separatrix segments in lemma4.png
from PIL import Image
import numpy as np
im=np.array(Image.open('reviews/v5/lemma4.png').convert('RGB')).astype(int)
H,W,_=im.shape
R,G,B=im[...,0],im[...,1],im[...,2]
blue=(abs(R-34)<30)&(abs(G-125)<30)&(abs(B-226)<30)
orange=(abs(R-245)<20)&(abs(G-113)<30)&(abs(B-45)<40)
dark=(R<60)&(G<60)&(B<60)
def para_fit(x0,x1,xs_avoid,yrange,name,seed):
    # collect centre of dark column pixels near an initial parabola guess
    a,b,c=seed
    pts=[]
    for x in range(x0,x1):
        if any(lo<=x<=hi for lo,hi in xs_avoid): continue
        yg=a*(x-b)**2+c
        col=[y for y in range(max(0,int(yg)-9),min(H,int(yg)+10)) if dark[y,x]]
        if col and max(col)-min(col)<9: pts.append((x,(min(col)+max(col))/2))
    P=np.array(pts); 
    coef=np.polyfit(P[:,0]-b,P[:,1],2)
    res=P[:,1]-np.polyval(coef,P[:,0]-b)
    print(name,'points',len(P),'coef',coef,'max res',abs(res).max())
    return lambda x: np.polyval(coef,np.array(x)-b), coef
# (a): p=(248,272), q=(706,272), top about (477,154)
fa,ca=para_fit(66,888,[(75,92),(140,262),(400,416),(468,560),(690,725),(862,880)],None,'Pi_1',(118/229**2,477,154))
fb,cb=para_fit(1000,1842,[(1018,1036),(1180,1206),(1343,1360),(1412,1500),(1636,1664),(1806,1824)],None,'Pi_2',(-12/229**2,1421,284))
def ends(mask,box,centre):
    x0,y0,x1,y1=box
    ys,xs=np.nonzero(mask[y0:y1,x0:x1]); xs=xs+x0; ys=ys+y0
    d=np.hypot(xs-centre[0],ys-centre[1])
    k=d>d.max()-3
    # principal direction through all pixels far from centre
    return (xs[k].mean(),ys[k].mean()),len(xs)
p=(248,272);q=(706,272);P2=(1192,272);Q2=(1650,272)
segs_a={'R1':(blue,(255,170,340,265),p),'L3':(blue,(150,175,240,265),p),'L2':(blue,(118,250,236,275),p),
 'L1':(orange,(158,280,240,372),p),'R2':(orange,(262,270,378,292),p),'R3':(orange,(256,280,342,370),p),
 'L1q':(orange,(608,180,698,264),q),'R3q':(blue,(714,175,800,264),q),'R2q':(blue,(720,255,836,272),q),
 'R1q':(blue,(714,280,804,365),q),'L3q':(orange,(612,280,698,370),q),'L2q':(orange,(577,274,694,292),q)}
segs_b={'R1':(blue,(1200,175,1286,264),P2),'L3':(blue,(1098,175,1184,264),P2),'L2':(blue,(1064,236,1180,270),P2),
 'L1':(orange,(1098,280,1184,370),P2),'R2':(orange,(1206,274,1320,308),P2),'R3':(orange,(1200,280,1286,370),P2),
 'L1q':(blue,(1556,175,1642,264),Q2),'R3q':(blue,(1658,175,1744,264),Q2),'R2q':(orange,(1664,272,1782,284),Q2),
 'R1q':(orange,(1658,280,1744,370),Q2),'L3q':(orange,(1556,280,1642,370),Q2),'L2q':(blue,(1520,260,1636,273),Q2)}
for nm,segs,f,L in (('(a) E1>0',segs_a,fa,0),('(b) E2>0',segs_b,fb,0)):
    print(nm)
    for k,(m,box,c) in segs.items():
        (ex,ey),n=ends(m,box,c)
        ang=np.degrees(np.arctan2(-(ey-c[1]),ex-c[0]))%360
        slope=-(ey-c[1])/(ex-c[0])
        # position of points at 25,50,75,100% relative to the parabola (positive = above)
        rel=[round(float(f(c[0]+t*(ex-c[0]))-(c[1]+t*(ey-c[1]))),1) for t in (0.15,0.25,0.4,0.5,0.6,0.75,1.0)]
        col='blue/above' if m is blue else 'orange/below'
        print(f'  {k:4s} {col:12s} end=({ex:.0f},{ey:.0f}) angle={ang:6.1f} slope={slope:6.3f}  height above parabola at 15,25,40,50,60,75,100%:',rel)
