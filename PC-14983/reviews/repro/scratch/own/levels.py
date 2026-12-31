# Own evaluation of the level formulas (2)(a)-(c) of Prop. 5 without error terms, for the predicted columns of the second table in 6.4.
from fractions import Fraction as F
def case_b_or_c(li,lj,ein,e0):  # passage with reference orbit of level e0, eta_in>=e0
    assert ein>=e0; return F(lj)/F(li)*(ein-e0)+e0
def case_a(e): return e
def forward(l,eta):
    l1,l2,l3=map(F,l); eta=F(eta)
    # w starts on I->S1 (line 3) at level eta from E ; S1, M: case (a); I outer corner, line 2->3, reference E2 at level eta/2 ; S2 case (a) -> section S2->I' (line 1)
    e=case_a(case_a(eta)); e=case_b_or_c(l2,l3,e,eta/2); lev_S2I=case_a(e)
    e=case_b_or_c(l1,l2,lev_S2I,eta)                         # passage I': line 1->2, reference E at level eta -> section I'->I (line 2)
    return lev_S2I/l1, e/l2, eta/l2
def backward(l,eta):                                         # reversed time: I<->I', S1<->S2, M<->M', lines 1<->3
    l1,l2,l3=map(F,l); return forward((l3,l2,l1),eta)
for l,eta in (((3,1,4),40),((4,1,3),40),((F(3,2),1,F(17,10)),80)):
    f=forward(l,eta); b=backward(l,eta)
    print("l=%s eta=%s  forward: -ln dist on S2I'=%.4f, on I'I=%.4f, gate eta/l2=%.4f | reversed: on IS1=%.4f, on I'I=%.4f, gate=%.4f"%([str(F(a)) for a in l],eta,*map(float,f),*map(float,b)))
