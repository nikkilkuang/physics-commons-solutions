"""Independent check of the numbers in Section 4 (4.1, 4.3 Steps 3-4, 4.4), with exact rationals / mpmath intervals.
Written from the text, without use of checks/check_contact.py. Every line prints lhs, rhs and OK/FAIL."""
from mpmath import iv, mp
iv.dps=40
F=lambda a,b=1: iv.mpf(a)/iv.mpf(b)
sq,pi=iv.sqrt,iv.pi
bad=[]
def le(name,a,b):
    ok=(iv.mpf(a).b<=iv.mpf(b).a)
    print(f"{'OK  ' if ok else 'FAIL'} {name:78s} {float(iv.mpf(a).mid):.8g} <= {float(iv.mpf(b).mid):.8g}")
    if not ok: bad.append(name)
A=F(1,10**9)
eta1=24*sq(A)
le("eta_1 <= 1/800",eta1,F(1,800))
# (3a): s <= (A0+sigma)/(1-2 eta_1); reserve sigma/A0 <= 1e-4
le("(3a) 1.0001/(1-2 eta1) <= 1.003",F(10001,10000)/(1-2*eta1),F(1003,1000))
le("(3f) 2*24*sqrt(1.003) <= 49",48*sq(F(1003,1000)),49)
le("(3f) 49/80 <= 0.62",F(49,80),F(62,100))
le("(3f) 3+0.62+0.1 <= 4",3+F(62,100)+F(1,10),4)
le("(3g) 2 <= (23/16)^2",2,F(23*23,256))
le("4.3: 16/36^2 <= 1/80",F(16,36*36),F(1,80))
# Step 4 with the actual eta_1 and separately with the bound 1/800
for nm,e in (("actual eta1",eta1),("1/800",F(1,800))):
    le(f"(4.11a) 2eta1+0.7*38/37 + 1e-5 <= 0.7215 [{nm}]",2*e+F(7,10)*F(38,37)+F(1,10**5),F(7215,10000))
    le(f"(4.11b) 2eta1+38/37 + 1e-5 <= 1.0296 [{nm}]",2*e+F(38,37)+F(1,10**5),F(10296,10000))
    le(f"(4.11c) 0.967 <= 1-4eta1-1/37-1e-4 [{nm}]",F(967,1000),1-4*e-F(1,37)-F(1,10**4))
le("(4a) 37 <= 12 pi",37,12*pi)
le("(4d) 3pi*1.5A0 <= 1/4",3*pi*F(3,2)*A,F(1,4))
smax=F(1003,1000)*A
M=F(305000)
le("(4f) s^-/s: 1.0296/0.98 <= 1.051",F(10296,9800),F(1051,1000))
le("(4f) average over mu: 0.29*1.051/0.01 <= 30.5 (strictly less needed)",F(29,100)*F(1051,1000)*100,F(305,10))
le("(4f) |I_0| <= 30.5/3.05e5",F(305,10)/M,F(1,10**4)+F(1,10**20))
le("(4f) y_i^2/q_i: 9*3.05e5*s <= 0.00276",9*M*smax,F(276,10**5))
le("(4f) sqrt(0.00276) <= 0.0526",sq(F(276,10**5)),F(526,10**4))
le("(4f) half kappa*^2|Sigma_i| <= 0.0066",F(10296,10000)*F(1003,1000)/80/2,F(66,10**4))
num=2*pi+F(66,10**4)+F(526,10**4)*F(5,4)
le("(4f) q_i const: <= 6.424",num/(1-F(526,10**4)/5),F(6424,1000))
le("(4f) q_i slope: <= 3.04",3/(1-F(526,10**4)/5),F(304,100))
singmin=sq(1-F(99,100)**2)
le("(4f) 6.424+3.04*5sqrt(A0)/sin <= 6.428",F(6424,1000)+F(304,100)*5*sq(A)/singmin,F(6428,1000))
le("(*) 1.46 <= 3pi/6.428",F(146,100),3*pi/F(6428,1000))
le("(*) 3pi*1.5 <= 25",3*pi*F(3,2),25)
le("(4f) s^+ <= 1.5 A0",F(10296,7000)*F(1003,1000),F(3,2))
# (4g)
c=F(1031,1000)*iv.exp(F(75,10**4))
le("(4g) 1.46*51e-4 <= 0.0075",F(146,100)*51/10**4,F(75,10**4))
le("(4g) 1/(1-.99^2) <= 51",1/(1-F(99,100)**2),51)
upper=c*F(3,10)/F(173,100)*(1-iv.exp(F(173,100)*iv.log(F(1,30))))+F(1,100)*c*iv.exp(F(73,100)*iv.log(F(1,30)))
le("(4g) int s^+ (sharp form of the bound) <= 0.182",upper,F(182,1000))
low=F(967,1000)-F(2,100)*F(1051,1000)-F(7215,10000)
le("(4g) upper < lower",F(182,1000),low)
print("   margin: lower/upper =",float((low/upper).mid))
# 4.4 and 4.1
le("(4.4) 17/1360 <= 1/80",F(17),F(1360,80))
# c_eps for eps=0.1, v=0
eps=F(1,10); t0=(eps/8)**2/5; A0c=2*F(10)**12/t0**2; c1=12; C=12*(2*c1+12)*A0c+49
print("   C_eps/m_*^2 =",float(C.mid)," c_eps*m_* =",float((1/sq(1360*C)).mid))
# (h2) on the unit sphere: A(4pi-A) <= l^2, l<=1, A<=2pi  ->  A <= l^2/(4pi-A_max)
Am=2*pi-sq(4*pi**2-1)
le("(4.4) A_max <= 0.2",Am,F(2,10)); le("(4.4) 3.5pi <= 4pi-0.2",F(7,2)*pi,4*pi-F(2,10))
print("RESULT:", "ALL OK" if not bad else bad)
