# R13: combinatorial data from an explicit field with three invariant parabolas (own code)
import numpy as np, itertools, json
l=np.array([3.,1.,4.])
g=[np.poly1d([0,0,0.]),np.poly1d([1,-3.,0]),np.poly1d([2,-10.,10.])]
def fld(x,y):
    u=[y-gi(x) for gi in g]; du=[gi.deriv()(x) for gi in g]
    w=[l[0]*u[1]*u[2],l[1]*u[0]*u[2],l[2]*u[0]*u[1]]
    return np.array([sum(w),sum(wi*di for wi,di in zip(w,du))])
def jac(x,y,h=1e-6):
    return np.column_stack([(fld(x+h,y)-fld(x-h,y))/(2*h),(fld(x,y+h)-fld(x,y-h))/(2*h)])
V=[]
for i,j in ((0,1),(0,2),(1,2)):
    for r in np.roots((g[i]-g[j]).coeffs): V.append((float(r.real),float(g[i](r.real)),i+1,j+1))
V.sort(); 
for v in V: print('vertex x=%.4f y=%.4f on parabolas %d,%d'%v, 'det J %.3f'%np.linalg.det(jac(v[0],v[1])))
# arrows on each parabola
arrows=[]; free=[]
for i in range(3):
    pts=[k for k,v in enumerate(V) if i+1 in v[2:]]
    xs=[V[k][0] for k in pts]
    for a,b in zip(pts[:-1],pts[1:]):
        xm=(V[a][0]+V[b][0])/2; s=np.sign(fld(xm,g[i](xm))[0])
        arrows.append((a,b,i+1) if s>0 else (b,a,i+1))
    for k,xm,side in ((pts[0],xs[0]-1,-1),(pts[-1],xs[-1]+1,1)):
        s=np.sign(fld(xm,g[i](xm))[0]); free.append((k,i+1,'out' if s*side>0 else 'in',side))
print('arrows',arrows); print('free',free)
out={k:[b for a,b,_ in arrows if a==k] for k in range(6)}; inn={k:[a for a,b,_ in arrows if b==k] for k in range(6)}
print('out/in degree',{k:(len(out[k]),len(inn[k])) for k in range(6)})
# identify names by degrees
names={}
S1=[k for k in range(6) if len(out[k])==2 and len(inn[k])==1]; S2=[k for k in range(6) if len(out[k])==1 and len(inn[k])==2]
assert len(S1)==1 and len(S2)==1
S1,S2=S1[0],S2[0]; I=inn[S1][0]; Ip=out[S2][0]
M=[k for k in out[S1] if k!=Ip][0]; Mp=[k for k in inn[S2] if k!=I][0]
nm={S1:'S1',S2:'S2',I:'I',Ip:"I'",M:'M',Mp:"M'"}
print('names',{nm[k]:V[k] for k in nm})
A=[(nm[a],nm[b],ln) for a,b,ln in arrows]; print('arrows',A)
want={('I','S1'),('S1','M'),('M','I'),("I'",'I'),('S1',"I'"),('I','S2'),('S2',"I'"),("I'","M'"),("M'",'S2')}
print('graph G ok',set((a,b) for a,b,_ in A)==want)
# cyclic orders
cyc={}
for k in range(6):
    J=[]
    for i in V[k][2:]:
        sl=g[i-1].deriv()(V[k][0])
        for s in (1,-1):
            ang=np.arctan2(s*sl,s)%(2*np.pi)
            # label
            lab=None
            for a,b,ln in arrows:
                if ln==i:
                    if a==k and np.sign(V[b][0]-V[k][0])==s: lab=('to',nm[b],ln)
                    if b==k and np.sign(V[a][0]-V[k][0])==s: lab=('from',nm[a],ln)
            if lab is None:
                fr=[f for f in free if f[0]==k and f[1]==i and f[3]==s]; lab=('free '+fr[0][2],'',i)
            J.append((ang,lab))
    J.sort(); cyc[nm[k]]=[q for _,q in J]
for k in cyc: print(k,'ccw:',cyc[k])
# automorphisms of G and reversing maps
Vn=['M','S1','I',"I'",'S2',"M'"]
E={(a,b) for a,b,_ in A}; line={(a,b):ln for a,b,ln in A}
aut=[p for p in itertools.permutations(Vn) if {(dict(zip(Vn,p))[a],dict(zip(Vn,p))[b]) for a,b in E}==E]
rev=[p for p in itertools.permutations(Vn) if {(dict(zip(Vn,p))[b],dict(zip(Vn,p))[a]) for a,b in E}==E]
print('automorphisms',len(aut),'anti-automorphisms',[dict(zip(Vn,p)) for p in rev])
R=dict(zip(Vn,rev[0]))
print('lines under time reversal',sorted({(line[(a,b)],line[(R[b],R[a])]) for a,b in E}))
w42=['I','S1','M','I','S2',"I'",'I']; w43=["I'",'I','S1',"I'","M'",'S2',"I'"]
im=[R[v] for v in w42][::-1]
print('image of (4.2) reversed',im,'equals (4.3) cyclically:',any(im[:-1][k:]+im[:-1][:k]==w43[:-1] for k in range(6)))
# does the anti-automorphism preserve or reverse the cyclic orders? corners
def flip(t): 
    return {'to':'from','from':'to','free in':'free out','free out':'free in'}[t]
for v in Vn:
    img=[(flip(t[0]),R[t[1]] if t[1] else '') for t in cyc[v]]; tgt=[(t[0],t[1]) for t in cyc[R[v]]]
    ccw=any(img[k:]+img[:k]==tgt for k in range(4)); cw=any(img[::-1][k:]+img[::-1][:k]==tgt for k in range(4))
    print('R:',v,'->',R[v],'order preserved' if ccw else '','order reversed' if cw else '')
json.dump({'cyc':cyc,'arrows':A},open('graph.json','w'))
