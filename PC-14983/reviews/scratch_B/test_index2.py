"""One-vertex polycycles with degenerate vertex: index inside = 1+(h_v-1)/2 with h_v=1 -> 1."""
import numpy as np
def turn(V):
    a=np.unwrap(np.arctan2(V[1],V[0])); return (a[-1]-a[0])/2/np.pi
# (i) saddle-node loop: r'=r(r-1), th'=1-cos th ; loop r=1, vertex (1,0) is a saddle-node (repelling parabolic half-plane th>0)
th=np.linspace(0,2*np.pi,200001)
for r in (0.999,0.99,0.9):
    rd=r*(r-1); td=1-np.cos(th); V=np.array([rd*np.cos(th)-r*td*np.sin(th),rd*np.sin(th)+r*td*np.cos(th)]); print('saddle-node loop, r=%g: index inside'%r,round(turn(V),6))
# (ii) cusp loop: H=y^2/2-x^3/3+x^4/4, X_H; level H=-delta just inside the loop H=0
H=lambda x,y: y*y/2-x**3/3+x**4/4
for de in (1e-3,1e-5):
    c=np.array([1.,0.]); P=[]
    for t in np.linspace(0,2*np.pi,1501):
        lo,hi=0.,1.5; d=np.array([np.cos(t),np.sin(t)])
        for _ in range(45):
            m=(lo+hi)/2; z=c+m*d
            if H(*z)<-de: lo=m
            else: hi=m
        P.append(c+lo*d)
    P=np.array(P).T; V=np.array([P[1],P[0]**2-P[0]**3]); print('cusp loop, H=-%g: index inside'%de,round(turn(V),6))
# (iii) nilpotent saddle x'=y,y'=x^3-x^5 : right loop
H3=lambda x,y: y*y/2-x**4/4+x**6/6
c=np.array([1.,0.]);P=[]
for t in np.linspace(0,2*np.pi,1501):
    lo,hi=0.,1.2; d=np.array([np.cos(t),np.sin(t)])
    for _ in range(45):
        m=(lo+hi)/2; z=c+m*d
        if H3(*z)<-1e-5 and z[0]>0: lo=m
        else: hi=m
    P.append(c+lo*d)
P=np.array(P).T; V=np.array([P[1],P[0]**3-P[0]**5]); print('nilpotent saddle loop: index inside',round(turn(V),6))
