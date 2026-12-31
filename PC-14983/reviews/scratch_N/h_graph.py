# explicit field with three invariant parabolas (type X), d and higher order terms absent: saddles, exponents, cyclic orders, corners
import numpy as np, sympy as sp
def build(gs,l):
    x,y=sp.symbols('x y')
    f=[y-g for g in gs]
    P=sum(l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3))
    Q=sum(l[i]*sp.diff(gs[i],x)*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3))
    return x,y,sp.expand(P),sp.expand(Q)
def analyse(gs,l):
    x,y,P,Q=build(gs,l)
    J=sp.Matrix([P,Q]).jacobian([x,y])
    pts={}
    for (i,j) in ((0,1),(1,2),(0,2)):
        for r in sp.Poly(gs[i]-gs[j],x).nroots(n=30):
            pts[(i+1,j+1,round(float(r),6))]=(r,gs[i].subs(x,r))
    names={}
    srt=sorted(pts.items(),key=lambda kv: float(kv[1][0]))
    lab=['M','S1','I',"I'",'S2',"M'"]
    out={}
    for (k,p),n in zip(srt,lab):
        A=np.array(J.subs({x:p[0],y:p[1]}).evalf().tolist(),float)
        ev,V=np.linalg.eig(A)
        a=[e for e in ev.real]; 
        mu_m=[-e for e in a if e<0]; mu_p=[e for e in a if e>0]
        lam=mu_m[0]/mu_p[0]
        # directions: along parabola i: (1,g_i')
        dirs=[]
        for idx in k[:2]:
            sl=float(sp.diff(gs[idx-1],x).subs(x,p[0]))
            v=np.array([1,sl]); e=(A@v)[0]/v[0]
            for sgn in (1,-1):
                dirs.append((np.degrees(np.arctan2(sgn*v[1],sgn*v[0]))%360,'out' if e>0 else 'in',idx,'right' if sgn>0 else 'left'))
        dirs.sort()
        inn=[d for d in dirs if d[1]=='in'][0][2]; ou=[d for d in dirs if d[1]=='out'][0][2]
        print(f"{n:3s} x={float(p[0]):.4f} lines {k[:2]} exponent {lam:.6f}  l_in/l_out={float(l[inn-1]/l[ou-1]):.6f} (in line {inn}, out line {ou}) ccw:",[(d[1],d[2],d[3]) for d in dirs])
        out[n]=(p,k,lam)
    return out
x=sp.symbols('x')
gs=[sp.Integer(0)*x,x**2-3*x,2*x**2-10*x+10]
analyse(gs,[sp.Integer(3),sp.Integer(1),sp.Integer(4)])
print()
# mirrored roots order: smallest root belongs to g2-g3 -> type X*
gs=[sp.Integer(0)*x,x**2-6*x+5,2*x**2-9*x+5]
print([sp.solve(gs[0]-gs[1]),[sp.N(r) for r in sp.solve(gs[1]-gs[2])]])
analyse(gs,[sp.Integer(3),sp.Integer(1),sp.Integer(4)])
