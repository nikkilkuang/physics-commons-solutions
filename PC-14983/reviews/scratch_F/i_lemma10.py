# own symbolic check of Lemma 10: rank of omega (3 numbers) on the 6-dim space of affine perturbations; general l>0
import sympy as sp
x,y=sp.symbols('x y'); l1,l2,l3=sp.symbols('l1 l2 l3',positive=True); q=sp.symbols('q0:6')
L=[x,y,1-x-y]; l=[l1,l2,l3]
Jg=lambda f:(sp.diff(f,y),-sp.diff(f,x))
P=sum(l[i]*sp.prod([L[j] for j in range(3) if j!=i])*Jg(L[i])[0] for i in range(3)); Q=sum(l[i]*sp.prod([L[j] for j in range(3) if j!=i])*Jg(L[i])[1] for i in range(3))
dP=q[0]+q[1]*x+q[2]*y; dQ=q[3]+q[4]*x+q[5]*y
V={(0,1):(0,0),(0,2):(0,1),(1,2):(1,0)}
J=sp.Matrix([[P.diff(x),P.diff(y)],[Q.diff(x),Q.diff(y)]])
om=[]
for k in range(3):
    gk=sp.Matrix([[L[k].diff(x),L[k].diff(y)]])
    vs=[V[p] for p in V if k in p]; vals=[]
    for v in vs:
        s={x:v[0],y:v[1]}; dz=-J.subs(s).inv()*sp.Matrix([dP,dQ]).subs(s)
        vals.append(sp.simplify(-(gk*dz)[0]))      # L_k+eta m_k=0 at v+eta dz  -> m_k(v)=-grad L_k.dz
    # affine m_k with these values on the line, constant in a transversal direction
    a=sp.Matrix(vs[0]);b=sp.Matrix(vs[1]); t=((x-a[0])*(b-a)[0]+(y-a[1])*(b-a)[1])/((b-a).dot(b-a)); m=vals[0]+(vals[1]-vals[0])*t
    K=sp.cancel(sp.expand(P*L[k].diff(x)+Q*L[k].diff(y))/L[k])
    e=dP*L[k].diff(x)+dQ*L[k].diff(y)-K*m+P*m.diff(x)+Q*m.diff(y)
    mid=(a+b)/2; S=(b-a).dot(b-a)/4
    om.append(sp.simplify(e.subs({x:mid[0],y:mid[1]})/S))
    # check that e/S is constant along the line
    u=sp.symbols('u'); pt=a+u*(b-a); Su=u*(1-u)*(b-a).dot(b-a)
    assert sp.simplify(e.subs({x:pt[0],y:pt[1]})-om[-1]*Su)==0
M=sp.Matrix(3,6,lambda i,j:sp.simplify(sp.diff(om[i],q[j])))
print('omega matrix',M); 
minors=[sp.factor(M[:, list(c)].det()) for c in __import__('itertools').combinations(range(6),3)]
print('3x3 minors',minors)
