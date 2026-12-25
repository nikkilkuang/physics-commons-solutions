#!/usr/bin/env python3
"""Check E5: exponent bookkeeping in sections 9.3, 9.4 (gauge index s=1) and 11.6 (s=2,3,4), and in Lemma 11.6 (s -> s+1, s=1,2,3).
 The iteration works with bounds |k| <= C t^-a r^(a-s+eps):  s=1, 2<=a<=5 in section 9;  s=2, 3<=a<=6, s=3, 4<=a<=7 and s=4, 5<=a<=8 in section 11.6.
 For 1 <= r <= t the inequality  t^-A r^B <= t^-A' r^B'  holds iff  A >= A'  and  A-B >= A'-B'  (it suffices to look at r=1 and r=t).
 Every inequality used in Proposition 9.3, Proposition 9.5 and the proof of Theorem E (and in their versions in 11.6) is linear in (a,a',eps); it is verified in exact
 rational arithmetic at the vertices of the polytope {s+1<=a<=s+4, a<=a'<=min(a+1,s+4)} for eps = 1/1000 and 1/10^6, hence on the whole polytope.
 Those of Lemma 11.6 are linear in (a,kappa',eps) and are verified at the vertices of {s+2<=a<=s+5, 2<=kappa'<=3}.
 The iterations themselves are run for sample values of z_0."""
import sys
from fractions import Fraction as F
ok=True; cnt=0
def chk(n,b):
    global ok,cnt; cnt+=1
    if not b: ok=False; print("  [FAIL]",n)
le=lambda A,B,A1,B1: A>=A1 and A-B>=A1-B1          # t^-A r^B <= t^-A1 r^B1 on 1<=r<=t
le_far=lambda A,B,A1,B1: A-B>=A1-B1                  # the same, needed only for r ~ t
for s in (1,2,3,4):
  for e in (F(1,1000),F(1,10**6)):
    for a,a1 in ((F(s+1),F(s+1)),(F(s+1),F(s+2)),(F(s+3),F(s+3)),(F(s+3),F(s+4)),(F(s+4),F(s+4))):
        chk("(1-chi) Upsilon(k)",le_far(a,a-s-1+e,a+1,a-s+2*e))
        chk("(Box-Boxhat) omega_1",le(a+1,a-s+1+2*e-1,a+1,a-s+2*e))
        chk("quadratic terms r^-2 k^2",le(2*a,2*a-2*s-2+2*e,a+1,a-s-1+2*e))
        chk("deltaE* Upsilon(k_1)",le(a+1,a-s-1+2*e,a+1,a-s-1+2*e))
        chk("(L-Lhat) k_1",le(a+1,a-s-1+2*e,a+1,a-s-1+2*e))
        chk("[Lhat,chi] k_1",le_far(a,a-s-2+2*e,a+1,a-s-1+2*e))
        chk("f_2",le(a+1,a-s-1+2*e,a1,a1-s-2+2*e))
        chk("growth of omega_1 positive",a-s+1+2*e>0)
        if a1<s+4: chk("growth of k_2 below r^4",0<a1-s+3*e<4)
        chk("k_3 on the shell r~t",min(a-(a-s+2*e),a1-(a1-s+3*e))>=s-3*e)
        for i in range(0,400):                      # p_sigma in [0,4); logarithms are absorbed in r^(e/2)
            p=F(i,100)
            if p+1<=a-s+1+3*e: chk("(9.7) first bound",le(a,p+1+e/2,a,a-s+1+4*e))
            else: chk("(9.7) second bound",le(s+p-3*e,p+1+e/2,a,a-s+1+4*e))
        chk("(9.7) q_sigma<=1",le(a,1+e/2,a,a-s+1+4*e))
        chk("c_sigma' dt omega_sigma",le(a+1,a-s+1+4*e,a1,a1-s+4*e))
        chk("coefficients of Y small",a-(a-s+4*e)>=1-4*e and a-1>=1)
        for j in range(1,9):
            chk("L_{Y'} u",le(2*a,2*a-2*s+(4+j)*e,a+1,a-s+1+12*e))
            chk("C L_{d_t} u",le(2*a,a-s+j*e,a+1,a-s+1+12*e))
            chk("C L_{rot} u",le(2*a-1,a-s+j*e,a+1,a-s+1+12*e))
            chk("dC u(xi,.)",le(2*a,a-s+1+j*e,a+1,a-s+1+12*e))
        chk("L_{Y'} g_b",le(a,a-s+4*e,a,a-s+8*e)); chk("L_{C xi} g_b",le(a,F(1),a,a-s+8*e))
        chk("L_Y k is admissible (j=5)",le(a+1,a-s+1+5*e,a,a-s+5*e))
        chk("remainder of (9.9)",le(a+1,a-s+1+12*e,a1,a1-s+12*e))
        chk("quadratic terms in Prop. 9.5",2*a>=a+1 and 2*a-1>=a+1)
        chk("Y is of the form (11.13)",le(a,a-s+1+4*e,a,a+4*e))
    for i in range(0,301):                          # M_s(a'') from Prop. 9.5: a'' in [s+1,s+4], l=2,3
        c=s+1+F(i,100)
        for l in (2,3):
            if l<=c-s+e: chk("h_l, first bound",le(c,F(l),c,c-s+e))
            else: chk("h_l, second bound",le(l+s-e,F(l),c,c-s+e))
n93=cnt
# Lemma 11.6: M_s(a) => M_{s+1}(a), s=1,2,3.  k ~ t^-a r^(a-s+e); target for the curvature difference W: t^-a r^(a-s-3+x), x = total loss
for s in (1,2,3):
  for e in (F(1,1000),F(1,10**6)):
    for a in (F(s+2),F(s+5)):
      for kp in (F(2),F(3)):                         # kappa' in (2,3); a1>=kappa' is the weight of an earlier vector field Y
        x=8*e; T=(a,a-s-3+x); W1=(a,a-s-2+e); W2=(kp,kp-4+e)
        chk("|k| <= r^(-1+e)(r/t)^kappa'",le(a,a-s+e,kp,kp-1+e))
        for a1 in (kp,kp+3):
            chk("L_{Y'} Riem(g_b)",le(a1,a1+e-4,*W2)); chk("dC_sigma Riem(g_b)",le(a1,F(-2),*W2))
        b1=(a,a-s+1+e); b2=(kp,kp-1+e)
        chk("b from W, first bound",le(W1[0],W1[1]+3,*b1)); chk("b from k, first bound",le(a,a-s+e,*b1)); chk("b from W, second bound",le(W2[0],W2[1]+3,*b2)); chk("b is small",b2[0]-b2[1]>=1-e and b2[0]>0)
        chk("r^-3 b^2",le(b1[0]+b2[0],b1[1]+b2[1]-3,*T))
        chk("r^-3 k^2",le(2*a,2*a-2*s+2*e-3,*T))
        for w0 in (F(max(5,s+3)),F(max(6,s+4)),F(max(6,s+4))+F(1,2)): chk("Psi",le(a,a-w0+e,*T))
        chk("change of tetrad",le(W1[0],W1[1]-1+e,*T))
        chk("Gamma*W",le(W1[0],W1[1]-2+e,T[0],T[1]-1)); chk("dGamma*Riem(g_b)",le(a,a-s+e-1-3,T[0],T[1]-1))
        chk("traces, W",le(W1[0],W1[1]-1+e,*T)); chk("traces, Riem(g_b)",le(a,a-s+e-3,*T))
        for i in (1,2,3,4):
            q=a-s+1-i+x; chk("(11.15): integral dominated by r~upper end (exponent > -1)",q>-1); chk("(11.15): result",le(a,q+1-(5-i),*T)); chk("(11.15): initial values",le(a,F(-(5-i)),*T))
        chk("DRiem(k): r^-3 k",le(a,a-s+e-3,*T)); chk("DRiem(k): r^-2 k^2",le(2*a,2*a-2*s+2*e-2,*T))
        om=(a,a-s+1+e); kh=(a,a-s-1+x)
        chk("varpi: integrals dominated by upper end",a-s+e>0); chk("source exponent beats the homogeneous solution r^1",kh[1]>1)
        chk("(delta*_b-delta*_flat) varpi",le(om[0],om[1]-2,*kh)); chk("r^-1 Y k",le(2*a,2*a-2*s+2*e,*kh)); chk("varpi is of the form (11.13)",le(*om,a,a+e))
print("  %d inequalities verified (%d for Proposition 9.3 etc. with s=1,2,3,4, %d for Lemma 11.6)"%(cnt,n93,cnt-n93))
# the chain of gauges: M_1(a), a<min(w,5); Lemma 11.6; M_2(a), a<min(w,6); Lemma 11.6; M_3(a), a<min(w,7); Lemma 11.6; M_4(a), a<min(w,8).  w = rate of Psi.
for z,w in (("1.05",None),("1.5",None),("2",None),("2.95",None),("3",None),("3.2",None),("3.95",None),("4",None),("4.5",F(61,10)),("4.5",F(13,2)),("5",F(7)),("5.5",F(7)),("5.5",F(15,2))):
    z=F(z); w=w or 2+z; s=1; a=2+min(z-1,F(1))/10; n=0; path=[]
    while True:
        top=min(w,F(s+4))
        while a<top-F(1,50): a=min(a+1,top)-F(1,100); n+=1
        path.append("s=%d: a up to %.2f"%(s,float(a)))
        if w<s+4 or s==4: break
        chk("Lemma 11.6 applicable",s+2<a<w and w>=s+3); s+=1
    chk("the rate of Psi is reached",a>=w-F(1,50)); chk("last step possible: a<w<a'<min(a+1,s+4)",a<w<min(a+1,F(s+4))); chk("few steps",n<=8)
    print("  z_0=%s, rate of Psi %.2f: "%(float(z),float(w))+"; ".join(path)+"; %d steps"%n)
print("ALL OK" if ok else "FAILED"); sys.exit(0 if ok else 1)
