"""M_I, single-sheet reading: principal branch f_n (cuts = horizontal half lines to the left of its branch points).
   Is f_n bounded on the rectangle [-1,1]x[0,3] and how many branch points does this ONE sheet have there?
   Branch points on the sheet are detected as jumps of f_n between neighbouring horizontal lines."""
import math, cmath, time
from multiprocessing import Pool
from trk import *
ctx.prec=170
xs=[1.0-0.05*i for i in range(41)]
def line(a):
    n,y=a
    s,_=solve(N1,acb(n-1),acb(1.0001)); s=follow(N1,s,[1.0001+0j,complex(1.0,y)] if y>0 else [1.0001+0j,1.0+0j],maxds=0.15)
    out=[c(s)]; p=complex(1.0,y)
    for x in xs[1:]:
        q=complex(x,y); s=follow(N1,s,[p,q],maxds=0.15); out.append(c(s)); p=q
    return n,y,out
if __name__=="__main__":
    T=time.time(); ys=[0.013+0.06*j for j in range(50)]
    with Pool(6) as p: R=p.map(line,[(n,y) for n in (12,13,30) for y in ys],chunksize=3)
    D={(n,y):o for n,y,o in R}
    for n in (12,13,30):
        mx=max(abs(z-(n)) for y in ys for z in D[(n,y)]); mi=max(abs((z+complex(x,y)).imag) for y in ys for x,z in zip(xs,D[(n,y)]))
        # jumps
        J=[]
        for y1,y2 in zip(ys[:-1],ys[1:]):
            # first x (from the right) at which the two neighbouring lines differ by a jump
            for x,z1,z2 in zip(xs,D[(n,y1)],D[(n,y2)]):
                if abs((z1+complex(x,y1))-(z2+complex(x,y2)))>0.35:
                    J.append((round((y1+y2)/2,2),round(x,2))); break
        L=math.log(n+.5)
        print(f"f_{n}: max|f_n(t)-n| on the rectangle = {mx:.2f}; max|Im w|={mi:.2f}; jumps (Im t, Re t where first seen): {J}; expected number of branch points ~ 2*3 L/(2pi)={6*L/2/math.pi:.1f}")
    print("time",time.time()-T)
