"""ADE links, equivariance on resolution charts, and the entropy/topology inverse."""
from itertools import combinations

import numpy as np
import sympy as sp
from scipy.spatial.transform import Rotation


def cartan(family, rank):
    a = 2*sp.eye(rank)
    if family == "A":
        edges = [(i,i+1) for i in range(rank-1)]
    else:
        # Delete a terminal short arm to leave a chain.
        edges = [(i,i+1) for i in range(rank-2)]
        branch = rank-3 if family == "D" else 2
        edges.append((branch,rank-1))
    for i,j in edges:
        a[i,j] = a[j,i] = -1
    return a


def quaternion_table(name):
    base = Rotation.create_group(name).as_quat()
    elems = np.concatenate([base,-base])
    v, scalar = elems[:,:3],elems[:,3]
    wedge = np.cross(v[:,None,:],v[None,:,:])
    product = np.concatenate([scalar[:,None,None]*v[None]+scalar[None,:,None]*v[:,None]+wedge,
                              (np.outer(scalar,scalar)-v@v.T)[:,:,None]],axis=-1)
    dots = product @ elems.T
    table = np.argmax(dots,axis=-1)
    error = np.max(np.linalg.norm(product-elems[table],axis=2))
    distinct = np.sqrt(2-2*np.max((elems@elems.T)-np.eye(len(elems))*2))
    assert error < 1e-12 and distinct>0.09
    unit = np.argmax(scalar)
    inverse = np.argmax(table==unit,axis=1)
    assert np.all(table[np.arange(len(elems)),inverse]==unit)
    ia,ib = np.indices(table.shape)
    commutators = np.unique(table[table[table[ia,ib],inverse[ia]],inverse[ib]])
    group = np.asarray([unit])
    while True:
        larger=np.union1d(group,table[group[:,None],commutators].ravel())
        if len(larger)==len(group):
            break
        group=larger
    return len(elems),len(elems)//len(group),error


def groups_and_caps():
    worst=0.0
    for letter,rank,rotation,order,hom in [
            ("A",9,"C5",10,10),("A",25,"C13",26,26),
            ("D",4,"D2",8,4),("D",8,"D6",24,4),
            ("D",14,"D12",48,4),("D",32,"D30",120,4),
            ("E",6,"T",24,3),("E",7,"O",48,2),("E",8,"I",120,1)]:
        k=cartan(letter,rank)
        assert k.det(method="domain-ge")==hom
        assert np.min(np.linalg.eigvalsh(np.array(k,float)))>0
        actual,b,error=quaternion_table(rotation)
        assert (actual,b)==(order,hom)
        worst=max(worst,error)
    p,q,d,k=sp.symbols("p q d k",integer=True)
    mx,my=d*p-k*(p+q),(k+1)*(p+q)-d*p
    assert sp.expand((k+1)*mx+k*my-d*p)==0
    assert sp.expand((d-k-1)*mx+(d-k)*my-d*q)==0
    assert sp.expand(mx.subs(k,k+1)+my)==0
    assert sp.expand(my.subs(k,k+1)-mx-2*my)==0
    return worst


def selection_and_degree():
    def table(rank):
        rows=[("A",rank+1,rank+1)]
        if rank>=4:
            rows.append(("D",4*(rank-2),4))
        if rank in [6,7,8]:
            rows.append(("E",{6:24,7:48,8:120}[rank],{6:3,7:2,8:1}[rank]))
        return rows
    rows=[(r,f,d,h) for r in range(258) for f,d,h in table(r)]
    # Include thresholds both at ties and between integral degrees.
    for bound in {sp.Rational(1,2),1,2,3,4,7,8,10,24,48,120,257,sp.Rational(481,4)}:
        admitted=[(r,f,d,h) for r,f,d,h in rows if (f=="A" and d>=bound) or (f!="A" and d==bound)]
        assert len(set(r for r,_,_,_ in admitted))==len(admitted)
        assert len(set(h for _,_,_,h in admitted))==len(admitted)

    d,S,P,R,j=sp.symbols("d S P R j")
    C=1+d*S
    prod=C**2+d**2*P+d**3*(S*P-R)
    eq=(1+S)*P-R-2*(1+S)*j-j**2
    assert sp.factor(prod-(C+d*j)**2 - d*(d-1)*(2*j+d*(S*P-R))-d*d*eq)==0
    q=sp.Rational(7,18)
    t=4*q**3/sp.Rational(11,54)
    assert 4*t==sp.Rational(1372,297)
    assert 37**2<1372<38**2
    # Independent limits from the defining quadratic (689).
    eta=sp.symbols("eta",positive=True)
    A=3-eta
    positive=(2*(3*A-1)+2*sp.sqrt((3*A-1)**2+A*eta**2))/eta**2
    assert sp.limit(positive*eta**2,eta,0)==32
    assert all(r>=2+d/4 for r,f,d,h in rows if d>120)


if __name__=="__main__":
    w=groups_and_caps()
    selection_and_degree()
    print("Nine lifted finite rotation groups and independent ADE discriminants agree, product error",f"{w:.9g}")
    print("Cyclic resolution transitions and phase weights agree on every chart.")
    print("Rank and homology-order selection passed through rank 257, including same-order groups 24,48,120.")
    print("Noncyclic covered equal-spin exclusion and the limit 32 for repeated unit charges passed.")
    print("Homology-sphere hyperbolic test rejects 4t=1372/297 (numerator between 37^2 and 38^2).")
