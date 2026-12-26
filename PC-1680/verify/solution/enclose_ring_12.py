"""Rational certificate for the first null orbit on the (1,2) black-ring curve."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

import numpy as np
import sympy as sp

from enclose_ring_onset import bounds
from verify_ring_frame import bernstein, coords, j, metric_polynomial, split, t, u, x


def interval(lo, hi):
    return F(lo),F(hi)


LATITUDE = interval("-0.300","-0.230")
RADIAL = interval("0.60","0.67")
SHAPE = interval("0.9375","0.94586")
ROOT = interval("0.26778","0.26784")
LEFT,RIGHT = interval("0.94585054079704846320","0.94585054079704846321")
CENTER = {x:F("-0.266270940680475234472"),j:F("0.634977326662404954176")}


def faces_positive(net, box):
    for face in product((-1,0,1),repeat=4):
        if (face[2]<0 and box[2][0]==-1) or (face[2]>0 and box[2][1]==1):
            continue
        if (face[3]<0 and box[3][0]==0) or (face[3]>0 and box[3][1]==1):
            continue
        index = tuple(0 if k<0 else -1 if k>0 else slice(None) for k in face)
        if np.max(net[index])<=0:
            return False
    return True


def positive_cover(poly, initial):
    net = bernstein(poly,initial)
    queue = [(initial,net,0)]
    leaves = 0
    while queue:
        box,net,depth = queue.pop()
        if net.min()>=0 and faces_positive(net,box):
            leaves += 1
            continue
        assert depth<32, box
        # Compare Bernstein lower bounds after correcting for de Casteljau's
        # axis-dependent positive rescaling. Splits are certified individually.
        best_score = None
        for axis in range(4):
            left,right = split(net,axis)
            degree = net.shape[axis]-1
            score = F(min(left.min(),right.min()),2**degree)
            if best_score is None or score>best_score:
                best_score = score
                chosen = axis,left,right
        axis,left,right = chosen
        a,b = box[axis]
        mid = (a+b)/2
        for child,side in ((left,(a,mid)),(right,(mid,b))):
            queue.append((box[:axis]+(side,)+box[axis+1:],child,depth+1))
    return leaves


def root_interval(T, bits=120, ratio=F(2)):
    # The positive solution uses the increasing branch of u/(1+u^2).
    def sign(U):
        return (ratio*(1+T)*U)**2 - T*(1+U**2)**2
    lo,hi = F(0),F(1)
    for _ in range(bits):
        mid=(lo+hi)/2
        if sign(mid)>0:
            hi=mid
        else:
            lo=mid
    assert sign(lo)<=0<=sign(hi)
    return lo,hi


def at_center(expr, T, center=CENTER, bits=120):
    lo,hi=root_interval(T,bits)
    poly=sp.Poly(expr.subs(center).subs(t,T),u)
    lower=upper=F(0)
    for (i,),coeff in poly.terms():
        values=F(coeff)*lo**i,F(coeff)*hi**i
        lower+=min(values)
        upper+=max(values)
    return lower,upper


def fine_contact_box():
    """Refine the same unique zero for higher local derivatives of the metric."""
    shape = F("0.945850540797048463206139246797884698619391229235994424790573638680451848493")
    center = {
        x: F("-0.266270940680475234471623757249368227744004552819983621013678693520680917469"),
        j: F("0.634977326662404954176291670229324158488591167639436052375181850815608050842"),
    }
    span = shape-F(1,10**60), shape+F(1,10**60)
    expr = metric_polynomial().as_expr()
    assert LEFT < span[0] < span[1] < RIGHT
    dx,dj = [max(map(abs,at_center(expr.diff(z),span[0],center,310))) for z in (x,j)]
    assert at_center(expr,span[0],center,310)[0]-dx**2-dj**2 > 0
    assert at_center(expr,span[1],center,310)[1] < 0
    us = root_interval(span[0],310)[0],root_interval(span[1],310)[1]
    point = (us,span)+tuple((center[z],center[z]) for z in (x,j))
    grad = sum(max(map(abs,bounds(sp.Poly(expr.diff(z),coords),point))) for z in (x,j))
    radius = F(1,10**54)
    assert 2*grad < radius
    return span, *((center[z]-radius,center[z]+radius) for z in (x,j))


def square_root(bounds_pair):
    unit=10**22
    lo,hi=(value*unit**2 for value in bounds_pair)
    assert 0<=lo<=hi
    return F(isqrt(lo.numerator//lo.denominator),unit),F(isqrt(hi.numerator//hi.denominator)+1,unit)


def displacement_bound(expr):
    us=root_interval(LEFT)[0],root_interval(RIGHT)[1]
    data=us,(LEFT,RIGHT)
    point=data+((CENTER[x],CENTER[x]),(CENTER[j],CENTER[j]))
    gradient=sum(max(map(abs,bounds(sp.Poly(expr.diff(z),coords),point))) for z in (x,j))
    radius=F(1,10**16)
    # Strong convexity gives |z*-center| <= 2 |grad f(center)| at the actual t*.
    assert 2*gradient<radius
    box=data+tuple((CENTER[z]-radius,CENTER[z]+radius) for z in (x,j))
    def rational_bound(expression):
        num,den=sp.cancel(expression).as_numer_denom()
        nlo,nhi=bounds(sp.Poly(num,coords),box)
        dlo,dhi=bounds(sp.Poly(den,coords),box)
        assert dlo*dhi>0
        quotients=[n/d for n in (nlo,nhi) for d in (dlo,dhi)]
        return min(quotients),max(quotients)
    y=-(u+(1-u)*j)/u
    def G(z):
        return (1-z**2)*(1+u*z)*(1+u*t*z)
    du=u*(1+u**2)*(1-t)/(2*t*(1+t)*(1-u**2))
    slope=rational_bound(-expr.diff(t)-du*expr.diff(u))
    xx=rational_bound(G(x))
    jj=rational_bound(-G(y)*(u/(1-u))**2)
    ratio=rational_bound(-(u*(1+t))**2*G(x)*G(y)/(1+u*y))
    fxx=rational_bound(expr.diff(x,2))
    fjj=rational_bound(expr.diff(j,2))
    assert min(v[0] for v in (slope,xx,jj,ratio,fxx,fjj))>0
    def squared(i):
        return ratio[i]*(xx[i]*fxx[i]+jj[i]*fjj[i])/slope[1-i]**2
    assert F("0.50453093618000")**2<squared(0)<=squared(1)<F("0.50453093618005")**2
    print("Rigorous displacement coefficient: 0.50453093618000 < 2a/b < 0.50453093618005")
    # Dimensionless squared frequencies are eigenvalues of a positive 2x2
    # matrix. Bound their trace and determinant without choosing eigenvectors.
    fxj=rational_bound(expr.diff(x,j))
    smallest_cross=0 if fxj[0]*fxj[1]<=0 else min(map(abs,fxj))
    hdet=fxx[0]*fjj[0]-max(map(abs,fxj))**2,fxx[1]*fjj[1]-smallest_cross**2
    trace=squared(0)/2,squared(1)/2
    det=tuple((ratio[i]/(2*slope[1-i]**2))**2*xx[i]*jj[i]*hdet[i] for i in (0,1))
    rootdet=square_root(det)
    sumfreq=square_root(tuple(trace[i]+2*rootdet[i] for i in (0,1)))
    twice_spin=square_root((squared(0),squared(1)))
    first=2*twice_spin[0]-sumfreq[1],2*twice_spin[1]-sumfreq[0]
    vector=twice_spin[0]-sumfreq[1],twice_spin[1]-sumfreq[0]
    discriminant=square_root((trace[0]**2-4*det[1],trace[1]**2-4*det[0]))
    minfreq=square_root(((trace[0]-discriminant[1])/2,(trace[1]-discriminant[0])/2))
    second=first[0]-2*minfreq[1],first[1]-2*minfreq[0]
    assert F("0.552766742686")<first[0]<=first[1]<F("0.552766742688")
    assert F("0.04823")<vector[0]<=vector[1]<F("0.04824")
    assert F("0.31175")<second[0]<=second[1]<F("0.31176")
    print("First tensor offset: 0.552766742686 < sigma* < 0.552766742688")
    print("First excited tensor offset in (0.31175,0.31176); vector offset in (0.04823,0.04824)")


def check():
    f=metric_polynomial()
    g=f.exquo(sp.Poly(1-u,coords))
    early=(interval("0.2","0.269"),(F(1,4),SHAPE[0]),interval(-1,1),interval(0,1))
    # u(t) is increasing on the full synchronized branch.
    assert early[0][0]<root_interval(early[1][0])[0]
    assert root_interval(early[1][1])[1]<early[0][1]
    assert ROOT[0]<root_interval(SHAPE[0])[0] and root_interval(SHAPE[1])[1]<ROOT[1]
    total=positive_cover(g,early)
    lat=((-1,LATITUDE[0]),LATITUDE,(LATITUDE[1],1))
    rad=((0,RADIAL[0]),RADIAL,(RADIAL[1],1))
    for X,J in product(lat,rad):
        if X!=LATITUDE or J!=RADIAL:
            total+=positive_cover(g,(ROOT,SHAPE,X,J))
    box=ROOT,SHAPE,LATITUDE,RADIAL
    expr=f.as_expr()
    def bound(*derivatives):
        return bounds(sp.Poly(expr.diff(*derivatives),coords),box)
    assert bound(t)[1]<-1 and max(map(abs,bound(u)))<1
    # du/dt = u(1+u^2)(1-t)/[2t(1+t)(1-u^2)] < 1 on this box.
    assert ROOT[1]*(1+ROOT[1]**2)*(1-SHAPE[0]) < 2*SHAPE[0]*(1+SHAPE[0])*(1-ROOT[1]**2)
    off=max(map(abs,bound(x,j)))
    assert min(bound(x,2)[0],bound(j,2)[0])-off>F(1,2)
    assert LATITUDE[0]<CENTER[x]<LATITUDE[1] and RADIAL[0]<CENTER[j]<RADIAL[1]
    dx,dj=(max(map(abs,at_center(expr.diff(z),LEFT))) for z in (x,j))
    assert at_center(expr,LEFT)[0]-dx**2-dj**2>F(1,10**21)
    assert at_center(expr,RIGHT)[1]<-F(1,10**21)
    print("Exact positive boxes outside the (1,2) contact chart, including the early curve:", total)
    print("First null orbit for (1,2): 0.94585054079704846320 < t* < 0.94585054079704846321")
    displacement_bound(expr)


if __name__=="__main__":
    check()
