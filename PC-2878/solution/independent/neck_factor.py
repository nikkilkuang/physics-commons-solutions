# floating point: smallest factor f for which the neck criterion with f*(bound of Lemma 5) is still true at the critical points themselves (y=0, |sin psi|=1):
#   f*theta*A>|B1| and f*theta*A'>|B1'|, theta=sqrt(g_phi)/2, A,B1,A',B1' the brackets of (6.1),(6.2), C -> C_L1
#   (i)  L_1: R=R_L, phi=pi, D in (0,1);   (ii) limit D=0: c=0, k=4, the whole circle R=1 is critical, g_phi=1/R+2R^2=3 for phi != pi
# For a smaller f the criterion is false there, and the direct bounds tend to 0, so the program must fail.
import math
def need(R,k,gphi):
    kb=k+2*R; w=k/4*(1-24/k**6); b=2/k**2; th=.5*math.sqrt(gphi)
    A=(w-2*b)*R*kb*kb-2*kb; B=(w/2-2*b)*R*R*kb*kb+.25*(k-6*R)*kb
    A2=2*kb+2*b*R*kb*kb; B2=.25*(k-6*R)*kb-2*b*R*R*kb*kb
    assert A>0 and A2>0
    return abs(B)/(th*A),abs(B2)/(th*A2)
def at(D):
    N=1-2*D+D**2+2*D**3-D**4; g=(3-3*D+D*D)/N; c=D**3*g; R=((1+D+D*D)/N)**(-1/3); GL=2*(1/R+R**2*(.5+D*D*g)); r=1-D
    lo,hi=3.,6.
    for _ in range(200):
        m=(lo+hi)/2
        if m*m/4-4/m<GL: lo=m
        else: hi=m
    Q2=(g-c)/r+g if r>0 else 3*c            # c(C Pi+Delta^{-3/2}) at phi=pi: C=-1, S=0, c Delta^{-3/2}=g
    return need(R,lo,1/R+2*R*R+R*R*Q2)+(lo,)
if __name__=="__main__":
    v=[(at(i/2000),i/2000) for i in range(0,2000)]
    print("at L_1, D in (0,1): F needs f>%.4f (D=%.4f), G needs f>%.4f (D=%.4f); k_c from %.4f to %.4f"%(max((a[0],d) for a,d in v)+max((a[1],d) for a,d in v)+(min(a[2] for a,_ in v),max(a[2] for a,_ in v))))
    print("limit D=0, circle R=1, k=4, phi != pi: F needs f>%.4f, G needs f>%.4f"%need(1.,4.,3.))
