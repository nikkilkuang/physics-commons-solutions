# R13: exponents at the six saddles of the explicit three-parabola field, compared with (3.2) and (3.4)
import numpy as np
def data(l,g):
    g=[np.poly1d(q) for q in g]
    def fld(x,y):
        u=[y-gi(x) for gi in g]; du=[gi.deriv()(x) for gi in g]
        w=[l[0]*u[1]*u[2],l[1]*u[0]*u[2],l[2]*u[0]*u[1]]
        return np.array([sum(w),sum(wi*di for wi,di in zip(w,du))])
    V={}
    for i,j in ((0,1),(0,2),(1,2)):
        for r in np.roots((g[i]-g[j]).coeffs): V.setdefault((i+1,j+1),[]).append((float(r.real),float(g[i](r.real))))
    for k in V: V[k].sort()
    # type X naming (from t3_graph): M: 12 left ; S1: 13 left ; I: 23 left ; I': 12 right ; S2: 13 right ; M': 23 right
    nm={'M':V[(1,2)][0],'S1':V[(1,3)][0],'I':V[(2,3)][0],"I'":V[(1,2)][1],'S2':V[(1,3)][1],"M'":V[(2,3)][1]}
    lam={}
    for n,(x,y) in nm.items():
        h=1e-6; J=np.column_stack([(fld(x+h,y)-fld(x-h,y))/(2*h),(fld(x,y+h)-fld(x,y-h))/(2*h)])
        ev=np.linalg.eigvals(J).real; lam[n]=-min(ev)/max(ev)
    return lam
l=np.array([3.,1.,4.])
lam=data(l,[[0,0,0.],[1,-3.,0],[2,-10.,10.]])
want={'M':l[0]/l[1],'S1':l[2]/l[0],'I':l[1]/l[2],"I'":l[0]/l[1],'S2':l[2]/l[0],"M'":l[1]/l[2]}
for n in lam: print(n,round(lam[n],6),'expected (3.2):',round(want[n],6))
a={n:np.log(lam[n]) for n in lam}
print('a_S2+a_S1+a_M =',a['S2']+a['S1']+a['M'],'A_1=',np.log(l[2]**2/(l[0]*l[1])),'; a_S2+a_S1+a_M\' =',a['S2']+a['S1']+a["M'"],'-A_2=',-np.log(l[0]**2/(l[1]*l[2])))
