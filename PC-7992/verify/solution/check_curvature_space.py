"""Pointwise elimination for the space of five-dimensional curvature observables.

Background tensors are computed as rational Carter jets. Residues in a prime
field are used for the linear algebra. Orders of background Taylor series and
of the independent metric jet in the test are tracked separately.
"""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import factorial
import numpy as np
import check_metric as metric
from check_scalar_wave import cut, coordinate_curvature, lower_christoffel
from check_metric import QQ, RING, carter_geometry, dr, dy
from check_jets import multiindices

D=5
dim=range(D)
p=1009
pairs=list(combinations(dim,2))
slots=list(combinations_with_replacement(pairs,2))
metric_slots=list(combinations_with_replacement(dim,2))
wi={ab:i for i,ab in enumerate(slots)}
hi={ab:i for i,ab in enumerate(metric_slots)}
mon=[a for n in range(5) for a in multiindices(D,n)]
ai={a:i for i,a in enumerate(mon)}
unit=np.eye(D,dtype='int64')
Taylor=[(n-b,b) for n in range(4) for b in range(n+1)]
ti={ab:i for i,ab in enumerate(Taylor)}
nseries=6  # coefficients of total degree <=2


def index(a,b,c,d):
    if a==b or c==d:
        return 0,0
    s=(1 if a<b else -1)*(1 if c<d else -1)
    a,b=sorted((a,b))
    c,d=sorted((c,d))
    return s,wi[tuple(sorted(((a,b),(c,d))))]


def reduce_fraction(x):
    return int(x.numerator)*pow(int(x.denominator),-1,p)%p


def series(f,n=nseries):
    return np.array([reduce_fraction(f.get(key,QQ.zero)) for key in Taylor[:n]],dtype='int64')


def mul(x,y,n=nseries):
    out=[]
    for a,b in Taylor[:n]:
        out.append(sum(x[ti[i,j]]*y[ti[a-i,b-j]]
                       for i in range(a+1) for j in range(b+1))%p)
    return np.array(out,dtype='int64')


def mm(x,y,n=nseries):
    return np.array([sum(x[ti[i,j]]@y[ti[a-i,b-j]]
                         for i in range(a+1) for j in range(b+1))%p
                     for a,b in Taylor[:n]],dtype='int64')


def derivative_series(f,mu,n=nseries):
    out=np.zeros((n,*f.shape[1:]),'int64')
    if mu in (1,2):
        for k,(a,b) in enumerate(Taylor[:n]):
            target=(a+int(mu==1),b+int(mu==2))
            j=ti.get(target,len(f))
            if j<len(f):
                out[k]=target[mu-1]*f[j]%p
    return out


def pivots(mat):
    """Independent original rows and columns from a residue-field elimination."""
    A=mat.copy()%p
    ids=np.arange(len(A))
    cols=[]
    for c in range(A.shape[1]):
        i=len(cols)
        if i==len(A):
            break
        indices=np.flatnonzero(A[i:,c])
        if not len(indices):
            continue
        j=i+indices[0]
        A[[i,j]],ids[[i,j]]=A[[j,i]],ids[[j,i]]
        sub=i+1+np.flatnonzero(A[i+1:,c])
        if len(sub):
            scale=A[sub,c]*pow(int(A[i,c]),-1,p)%p
            A[sub,c:]=(A[sub,c:]-scale[:,None]*A[i,c:])%p
        cols.append(c)
    return list(ids[:len(cols)]),cols


def invert(A):
    n=len(A)
    M=np.hstack((A.copy()%p,np.eye(n,dtype='int64')))
    for j in range(n):
        i=j+np.flatnonzero(M[j:,j])[0]
        M[[j,i]]=M[[i,j]]
        M[j]=M[j]*pow(int(M[j,j]),-1,p)%p
        sub=np.flatnonzero(M[:,j])
        sub=sub[sub!=j]
        M[sub]=(M[sub]-M[sub,j,None]*M[j])%p
    return M[:,n:]


def inverse_series(A):
    B=np.zeros_like(A)
    B[0]=invert(A[0])
    for j,(a,b) in enumerate(Taylor[1:len(A)],1):
        s=sum(A[ti[c,d]]@B[ti[a-c,b-d]] for c in range(a+1) for d in range(b+1) if c+d)
        B[j]=-B[0]@(s%p)%p
    return B


def annihilator(A):
    """Taylor-expand the left kernel defined by the selected independent columns."""
    r,c=pivots(A[0])
    f=[i for i in range(A.shape[1]) if i not in r]
    coeff=mm(A[:,f,:][:,:,c],inverse_series(A[:,r,:][:,:,c]))
    out=np.zeros((len(A),len(f),A.shape[1]),dtype='int64')
    out[0,:,f]=np.eye(len(f),dtype='int64')
    out[:,:,r]=-coeff%p
    assert not np.any(mm(out,A))
    return out


def prepare(branch):
    metric.N=6
    geom=carter_geometry(4+dr,QQ(3,2)+dy,branch)
    _,_,_,g,inv,_,G=geom
    lo=lower_christoffel(g,False)
    def quadratic(a,b,c,d):
        return sum((lo[a][b][e]*G[e][c][d] for e in dim),RING.zero)
    raw=coordinate_curvature(g,False,quadratic,3)
    R={ix:series(raw(*ix),10) for ix in product(dim,repeat=4)}
    I=np.moveaxis(np.array([[series(v) for v in row] for row in inv]),-1,0)
    gamma=np.moveaxis(np.array([[[series(v) for v in row] for row in m] for m in G]),-1,0)
    return I,gamma,R,geom


def weyl_coordinates(I):
    eq=[]
    for a,b,c,d in combinations(dim,4):
        row=np.zeros(55,'int64')
        for ix in [(a,b,c,d),(a,c,d,b),(a,d,b,c)]:
            s,j=index(*ix)
            row[j]+=s
        eq.append(row)
    for b,d in metric_slots:
        row=np.zeros(55,'int64')
        for a,c in product(dim,repeat=2):
            s,j=index(a,b,c,d)
            row[j]+=s*I[0,a,c]
        eq.append(row)
    keep,pivot=pivots(np.array(eq))
    free=[i for i in range(55) if i not in pivot]
    assert len(free)==35
    constraints=np.array(eq)[keep]
    lift=np.zeros((55,35),dtype='int64')
    lift[free]=np.eye(35,dtype='int64')
    lift[pivot]=-invert(constraints[:,pivot])@constraints[:,free]%p
    assert not np.any(np.array(eq)@lift%p)
    return lift


def frame_map(geometry):
    r,y=4+dr,QQ(3,2)+dy
    X,Y,Sigma,g,ginv,H,_=geometry
    inv=metric.inverse_series
    F=[[r*r*inv(X),-RING.one,0,inv(X),2*inv(r*r*X)],
       [r*r*inv(2*Sigma),X*inv(2*Sigma),0,inv(2*Sigma),inv(r*r*Sigma)],
       [-y*y,0,0,RING.one,-2*inv(y*y)], [0,0,RING.one,0,0], [0,0,0,0,RING.one]]
    F=[[RING(v) if isinstance(v,int) else v for v in row] for row in F]
    for i,j in product(range(2),range(D)):
        gram=cut(sum(F[i][a]*g[a][b]*F[j][b] for a,b in product(dim,repeat=2)))
        assert gram==RING(-int(i!=j and j<2))
    for i in range(2):
        principal=[cut(sum(ginv[a][b]*H[b][c]*F[i][c] for b,c in product(dim,repeat=2)))
                   for a in dim]
        assert any(all(v==cut(sign*r*f) for v,f in zip(principal,F[i])) for sign in (-1,1))
    frame=np.array([[series(v) for v in row] for row in F])
    L=np.array([[mul(frame[a,i],frame[b,j])-mul(frame[a,j],frame[b,i])
                 for i,j in pairs] for a,b in pairs])%p
    P=np.zeros((6,55,55),'int64')
    for i,j in combinations_with_replacement(range(10),2):
        for a,b in product(range(10),repeat=2):
            P[:,wi[pairs[i],pairs[j]],wi[tuple(sorted((pairs[a],pairs[b])))]]+=mul(L[i,a],L[j,b])
    return P%p


def raw_symbols(I,G,R):
    # Degree-two Taylor series of every coefficient of the order-two
    # corrected curvature operator. The last axes index derivatives of h.
    X=np.zeros((6,55,len(mon),len(metric_slots)),dtype='int64')
    half=pow(2,-1,p)
    one=np.array([1,0,0,0,0,0],'int64')
    zero=tuple(np.zeros(D,'int64'))
    for n,((a,b),(c,d)) in enumerate(slots):
        def add(i,j,al,value):
            X[:,n,ai[tuple(al)],hi[tuple(sorted((i,j)))]]+=value
        for i,j,k,l,sign in [(a,d,b,c,1),(b,c,a,d,1),(a,c,b,d,-1),(b,d,a,c,-1)]:
            add(i,j,unit[k]+unit[l],sign*half*one)
        for i,j,k,l,sign in [(a,d,b,c,1),(a,c,b,d,-1)]:
            for u,v,w,x in [(i,j,k,l),(k,l,i,j)]:
                for e in dim:
                    q=sign*half*G[:,e,w,x]
                    add(v,e,unit[u],q)
                    add(u,e,unit[v],q)
                    add(u,v,unit[e],-q)
            for e,f in product(dim,repeat=2):
                add(e,f,zero,-sign*mul(G[:,e,i,j],G[:,f,k,l]))
        ix=(a,b,c,d)
        for j,i in enumerate(ix):
            for e,f in product(dim,repeat=2):
                add(i,e,zero,-half*mul(I[:,e,f],R[ix[:j]+(f,)+ix[j+1:]]))
    X%=p
    ric=np.zeros((6,15,len(mon),15),'int64')
    for n,(b,d) in enumerate(metric_slots):
        for a,c in product(dim,repeat=2):
            sign,j=index(a,b,c,d)
            if sign:
                ric[:,n]+=sign*mul(I[:,a,c,None,None],X[:,j])
    return X,ric%p


def gauge_orbit(I,G,R,free):
    out=np.zeros((6,len(free),15),'int64')
    for row,n in enumerate(free):
        ix=slots[n][0]+slots[n][1]
        for e in dim:
            out[:,row,e]=derivative_series(R[ix],e)
            for j,i in enumerate(ix):
                for f in dim:
                    out[:,row,e]-=mul(G[:,f,e,i],R[ix[:j]+(f,)+ix[j+1:]])
        for m,(e,f) in enumerate(pairs,5):
            for j,i in enumerate(ix):
                for g in dim:
                    factor= (int(i==e)*I[:,f,g]-int(i==f)*I[:,e,g])
                    out[:,row,m]+=mul(factor,R[ix[:j]+(g,)+ix[j+1:]])
    return out%p


def field_derivative(X,mu):
    Y=derivative_series(X,mu)
    for i,a in enumerate(mon):
        if sum(a)<4:
            j=ai[tuple(a+unit[mu])]
            Y[:,:,j]+=X[:,:,i]
    return Y%p


def flat_rows(X):
    return X.reshape((len(X),-1))


def fourier_rows(rows,labels):
    # Replace cyclic formal derivatives by their fixed eigenvalues. The
    # remaining monomials are independent derivatives of a local metric test.
    directions=[i for i in dim if i not in labels]
    kept=list(dict.fromkeys(tuple(a[i] for i in directions) for a in mon))
    lookup={a:i for i,a in enumerate(kept)}
    X=rows.reshape(len(rows),len(mon),15)
    out=np.zeros((len(rows),len(kept),15),'int64')
    for j,a in enumerate(mon):
        m=lookup[tuple(a[i] for i in directions)]
        coeff=1
        for i,t in labels.items():
            coeff=coeff*pow(t,a[i],p)%p
        out[:,m]+=coeff*X[:,j]
    return flat_rows(out%p)


def check_quadratic_rows(geometry,X):
    # Independent curvature calculation on h_ab=A_ab exp(k.x) using variation
    # of the mixed connection. Check all six latitude/radius Taylor slots.
    _,_,_,g,inv,_,G=geometry
    k=[2,-3,4,1,-2]
    phase=k[1]*dr+k[2]*dy
    ex=sum((phase**n/factorial(n) for n in range(7)),RING.zero)
    A=[[1+(i+j+2)*(i*j+1) for j in dim] for i in dim]
    h=[[a*ex for a in row] for row in A]
    cyclic={i:QQ(k[i]) for i in (0,3,4)}
    dh=[[[cut(metric.derivative(h[a][b],c,cyclic)-sum(
        G[e][c][a]*h[e][b]+G[e][c][b]*h[a][e] for e in dim),3)
        for b in dim] for a in dim] for c in dim]
    Dc=[[[cut(sum(inv[a][e]*(dh[b][c][e]+dh[c][b][e]-dh[e][b][c])
                 for e in dim)/2,3) for c in dim] for b in dim] for a in dim]
    @lru_cache(None)
    def mixedR(a,b,c,d,varied):
        if varied:
            return cut(metric.derivative(Dc[a][d][b],c,cyclic)-metric.derivative(Dc[a][c][b],d,cyclic)
                       +sum(Dc[a][c][e]*G[e][d][b]+G[a][c][e]*Dc[e][d][b]
                            -Dc[a][d][e]*G[e][c][b]-G[a][d][e]*Dc[e][c][b] for e in dim))
        return cut(metric.derivative(G[a][d][b],c)-metric.derivative(G[a][c][b],d)
                   +sum(G[a][c][e]*G[e][d][b]-G[a][d][e]*G[e][c][b] for e in dim))
    @lru_cache(None)
    def lowerR(a,b,c,d):
        return cut(sum(g[a][e]*mixedR(e,b,c,d,False) for e in dim))
    hmix=[[cut(sum(h[a][e]*inv[e][b] for e in dim)) for b in dim] for a in dim]
    hsymbol=np.array([A[a][b] for a,b in metric_slots],'int64')
    ksymbol=np.array([np.prod([k[i]**a[i] for i in dim]) for a in mon],'int64')
    coeff=(X.reshape(6,55,-1)@np.kron(ksymbol,hsymbol))%p
    predicted=mul(series(ex)[:,None],coeff)
    for j,((a,b),(c,d)) in enumerate(slots):
        ix=(a,b,c,d)
        actual=sum(g[a][e]*mixedR(e,b,c,d,True)+h[a][e]*mixedR(e,b,c,d,False) for e in dim)
        actual-=sum(hmix[i][e]*lowerR(*(ix[:z]+(e,)+ix[z+1:])) for z,i in enumerate(ix) for e in dim)/2
        assert np.array_equal(predicted[:,j],series(actual))
    print("Independent covariant-curl check of all 55 corrected curvature operators through Taylor degree two.",flush=True)


def test(branch):
    I,G,R,geometry=prepare(branch)
    X,ric=raw_symbols(I,G,R)
    if branch==metric.ordinary:
        check_quadratic_rows(geometry,X)
    lift=weyl_coordinates(I)
    raw_orbit=gauge_orbit(I,G,R,list(range(55)))
    transform=frame_map(geometry)
    weights=[1,-1,0,0,0]
    grade=np.array([sum(weights[v] for v in (i+j)) for i,j in slots])
    dRic=[field_derivative(ric,i) for i in dim]
    eom=np.vstack([flat_rows(ric[0])]+[flat_rows(r[0]) for r in dRic]+[
        flat_rows(field_derivative(dRic[i],j)[0]) for i,j in metric_slots])
    independent,_=pivots(eom)
    eom=eom[independent]
    # Reflection exchanges the signs of all grades. The final five masks are
    # also recorded to show where the absolute rank bound is inconclusive.
    for grades in [(0,),(-1,1),(-2,2),(-2,-1,0),(-2,-1,1),(-2,-1,2),
                   (-2,0,1),(-2,0,2),(-1,0,1),(-2,-1,0,1),
                   (-2,-1,0,2),(-2,-1,1,2),(-2,-1,0,1,2)]:
        rows=np.flatnonzero(np.isin(grade,grades))
        selected,_=pivots(transform[0,rows]@lift%p)
        F=transform[:,rows[selected]]
        C=annihilator(mm(F,raw_orbit))
        n=C.shape[1]
        W=mm(mm(C,F),X.reshape(6,55,-1)).reshape(6,n,len(mon),15)
        ds=[field_derivative(W,i) for i in dim]
        wave=sum((1+int(i!=j))*I[0,i,j]*field_derivative(ds[i],j)[0] for i,j in metric_slots)%p
        low=np.vstack([eom,flat_rows(W[0])]+[flat_rows(x[0]) for x in ds])
        r1=len(pivots(low)[0])
        appended=np.vstack((low,flat_rows(wave)))
        used,columns=pivots(appended)
        r2=len(used)
        if grades in [(0,),(-1,1),(-2,2),(-2,0,1),(-2,0,2)]:
            assert len(eom)==285 and r1==285+6*n and r2==285+7*n
            minor=appended[used][:,columns]
            assert np.array_equal(minor@invert(minor)%p,np.eye(r2,dtype='int64'))
        if grades in [(0,),(-1,1),(-2,2),(-2,0,1),(-2,0,2)]:
            for labels in ({0:2},{0:2,3:3},{0:2,3:3,4:-1}):
                rE=len(pivots(fourier_rows(eom,labels))[0])
                rL=len(pivots(fourier_rows(low,labels))[0])
                fixed=fourier_rows(appended,labels)
                chosen,cols=pivots(fixed)
                rW=len(chosen)
                rem=D-len(labels)
                einstein_cap=15*((rem+2)*(rem+1)//2)-5*(rem+1)
                required=(len(labels)==1 or (len(labels)==2 and n<=10)
                          or (len(labels)==3 and grades==(0,)))
                if required:
                    assert rW==einstein_cap+(rem+2)*n
                if rW==einstein_cap+(rem+2)*n:
                    M=fixed[chosen][:,cols]
                    assert rL==einstein_cap+(rem+1)*n and rE==einstein_cap
                    assert np.array_equal(M@invert(M)%p,np.eye(rW,dtype='int64'))
                print(f"  Fourier {list(labels.values())}, grades {grades}, ranks {rE}/{rL}/{rW}.",flush=True)
        print(f"S={branch.spin_sum}, M={branch.mass}, grades {grades}, "
              f"curvature rows {len(selected)}, rows after orbit test {n}, Ricci/lower/appended "
              f"ranks {len(eom)}/{r1}/{r2}, residue-field survivors {n-(r2-r1)}.",flush=True)


if __name__=='__main__':
    for branch in (metric.ordinary,metric.CarterBranch(QQ(85,9),QQ(16))):
        test(branch)
