# Independent check of Lemma 8 / Prop 2 table (3.2), branch choice of Prop 3(2), and of the rank in Lemma 10.
import numpy as np, itertools
rng=np.random.default_rng(1)
def field_from_lines(ells,h,l):
    # ells: list of (lx,ly), affine L_i=lx*x+ly*y+h_i ; returns functions
    def q(z):
        x,y=z
        Li=[ells[i][0]*x+ells[i][1]*y+h[i] for i in range(3)]
        v=np.zeros(2)
        for i in range(3):
            pr=np.prod([Li[j] for j in range(3) if j!=i])
            v+=l[i]*pr*np.array([ells[i][1],-ells[i][0]])
        return v
    return q
def jac(q,z,e=1e-6):
    J=np.zeros((2,2))
    for k in range(2):
        dz=np.zeros(2);dz[k]=e
        J[:,k]=(q(z+dz)-q(z-dz))/(2*e)
    return J
def inter(ells,h,i,j):
    A=np.array([ells[i],ells[j]]); return np.linalg.solve(A,-np.array([h[i],h[j]]))
bad=0
for trial in range(2000):
    c=np.sort(rng.uniform(-2,2,3)); 
    if min(c[1]-c[0],c[2]-c[1])<0.2: continue
    l=rng.uniform(0.3,4,3)
    for site in ('p','q'):
        # p: l_i=Y+c_i X (tangent of Y=c_i X(X-1) at 0), q: l_i=Y-c_i X'
        ells=[(c[i],1.0) if site=='p' else (-c[i],1.0) for i in range(3)]
        for sgn in (1,-1):
            h0=rng.uniform(-1,1,3)
            # choose representative: only the class of h mod translations matters; take sgn via area
            h=h0
            q=field_from_lines(ells,h,l)
            V={ (i,j):inter(ells,h,i,j) for (i,j) in ((0,1),(0,2),(1,2))}
            lam={};info={}
            for (i,j),z in V.items():
                J=jac(q,z)
                ev,vec=np.linalg.eig(J)
                k_in=int(np.argmin(ev.real)); k_out=1-k_in
                assert ev[k_in]<0<ev[k_out]
                # which line is the stable direction
                def online(v): 
                    return [m for m in (i,j) if abs(ells[m][0]*v[0]+ells[m][1]*v[1])<1e-4*np.linalg.norm(v)]
                li=online(vec[:,k_in]); lo=online(vec[:,k_out])
                assert len(li)==1 and len(lo)==1
                li=li[0]; lo=lo[0]
                mu=-ev[k_in]/ev[k_out]
                assert abs(mu-l[li]/l[lo])<1e-4*(1+mu)
                info[(i,j)]=(li,lo)
            # branch: at p separatrix coming from infinity from the right along line 2 (index1) meets first which vertex?
            # direction of travel at infinity to the right on line k
            def vertices_on(k): return sorted([(V[t][0],t) for t in V if k in t])
            if site=='p':
                vs=vertices_on(1); first=vs[-1][1]   # coming from the right
                X_branch = (first==(1,2))
                # check it is incoming: field at far right on line 2 points left
            else:
                vs=vertices_on(0); first=vs[0][1]    # coming from the left along line 1
                X_branch = (first==(0,1))
            far=1e3
            k=1 if site=='p' else 0
            xx= far if site=='p' else -far
            yy=-(ells[k][0]*xx+h[k])
            vv=q((xx,yy))
            assert (vv[0]<0) if site=='p' else (vv[0]>0)
            if X_branch:
                if site=='p':
                    # I=(1,2): in 2 out 3; S1=(0,2): in 3 out 1; M=(0,1): in 1 out 2
                    ok = info[(1,2)]==(1,2) and info[(0,2)]==(2,0) and info[(0,1)]==(0,1)
                    # R3 leaves from I : I is the right vertex on line3 ; R1 leaves from S1 : right vertex on line 1
                    ok = ok and vertices_on(2)[-1][1]==(1,2) and vertices_on(0)[-1][1]==(0,2)
                else:
                    # I'=(0,1): in 1 out 2; S2=(0,2): in 3 out 1; M'=(1,2): in 2 out 3
                    ok = info[(0,1)]==(0,1) and info[(0,2)]==(2,0) and info[(1,2)]==(1,2)
                    # L3^q arrives first at S2 (left vertex on line 3); L2^q leaves from I' (left vertex on line 2)
                    ok = ok and vertices_on(2)[0][1]==(0,2) and vertices_on(1)[0][1]==(0,1)
                if not ok: bad+=1
            else:
                # other branch = type X* : indices 1<->3
                if site=='p':
                    ok = info[(0,1)]==(1,0) and info[(0,2)]==(0,2) and info[(1,2)]==(2,1)
                else:
                    ok = info[(1,2)]==(2,1) and info[(0,2)]==(0,2) and info[(0,1)]==(1,0)
                if not ok: bad+=1
print("bad:",bad)
# rank of the gap functional: omega_k(qdot) for affine qdot (6-dim)
import sympy as sp
x,y,t=sp.symbols('x y t')
def rank_test(c,l,h,site):
    ell=[(ci if site=='p' else -ci)*x+y for ci in c]
    LL=[ell[i]+h[i] for i in range(3)]
    q=[sum(l[i]*sp.prod([LL[j] for j in range(3) if j!=i])*sp.diff(LL[i],y) for i in range(3)),
       -sum(l[i]*sp.prod([LL[j] for j in range(3) if j!=i])*sp.diff(LL[i],x) for i in range(3))]
    q=[sp.expand(e) for e in q]
    J=sp.Matrix(2,2,lambda r,s: sp.diff(q[r],(x,y)[s]))
    V={}
    for (i,j) in ((0,1),(0,2),(1,2)):
        V[(i,j)]=sp.solve([LL[i],LL[j]],[x,y])
    basis=[(1,0),(x,0),(y,0),(0,1),(0,x),(0,y)]
    M=[]
    for qd in basis:
        # shift of vertices: dz=-J^{-1} qdot
        dz={}
        for k,v in V.items():
            dz[k]=-(J.subs(v).inv()*sp.Matrix(qd).subs(v)) if True else 0
        row=[]
        for k in range(3):
            (ta,tb)=[u for u in V if k in u]
            # m_k affine with (L_k+eta m_k)(V+eta dz)=0 -> m_k(V)=-grad L_k.dz ; choose m_k depending on x only (line not vertical)
            gL=[sp.diff(LL[k],x),sp.diff(LL[k],y)]
            ma=-(gL[0]*dz[ta][0]+gL[1]*dz[ta][1]); mb=-(gL[0]*dz[tb][0]+gL[1]*dz[tb][1])
            xa,xb=V[ta][x],V[tb][x]
            mk=ma+(mb-ma)*(x-xa)/(xb-xa)
            # d/deta of (q+eta qd).grad(L_k+eta m_k) on L_k=-eta m_k
            K=sp.cancel((q[0]*gL[0]+q[1]*gL[1])/LL[k])
            expr=qd[0]*gL[0]+qd[1]*gL[1]+q[0]*sp.diff(mk,x)+q[1]*sp.diff(mk,y)-K*mk
            yy=sp.solve(LL[k],y)[0]
            e=sp.expand(sp.simplify(expr.subs(y,yy)))
            S=(x-xa)*(x-xb)
            om=sp.simplify(sp.cancel(e/S))
            assert om.is_number
            row.append(om)
        M.append(row)
    M=sp.Matrix(M)
    # derivatives with respect to h
    return M.rank()
R=sp.Rational
for site in ('p','q'):
    for c,l,h in [((-1,R(3,10),R(7,5)),(3,1,4),(0,0,1)),((0,1,3),(3,1,4),(0,0,1)),((-2,0,1),(R(3,2),1,R(17,10)),(R(1,2),-1,2)),((0,1,3),(5,2,1),(1,0,0))]:
        print(site,c,l,"rank",rank_test(c,l,h,site))
