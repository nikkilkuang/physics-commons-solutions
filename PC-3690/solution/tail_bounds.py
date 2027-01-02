"""A posteriori upper Dirichlet bounds for tails, using the same finite sums."""
from flint import arb
from certify import PI,X2,X5,xi


def split_upper(vector_qminus3,plane_qminus3,vc,rc):
    # Each input bounds the sum of Q^{-3} over the included elements of BOTH
    # metrics, with Q squared vector length or squared sublattice area.
    assert vc>=4 and rc>=3
    x6=xi(arb(6))
    bv=arb(6).zeta()*arb(vc)**3*(-PI*vc).exp()
    bp=arb(6).zeta()*arb(5).zeta()*arb(rc)**6*(-2*PI*rc).exp()
    t1=2*vector_qminus3/PI**3
    t2=48*plane_qminus3/(2*PI)**5
    assert x6>2*bv and x6*X5>2*bp
    max1=(arb(5)/6+t1)/(x6-2*bv)
    max2=(5*X2/6+(t1+2*bv*max1)/2+arb(1)/6+t2)/(x6*X5-2*bp)
    return 2*bv*max1,2*bp*max2


def dyadic_qsum(values,wt,scale):
    buckets={}
    for n,w in zip(values,wt):
        k=int(n).bit_length()-1
        buckets[k]=buckets.get(k,0)+int(w)
    return sum(arb(w)*arb(2)**(-3*k) for k,w in buckets.items())/scale**3
