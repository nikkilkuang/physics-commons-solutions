"""Independent recomputation of all constants in Steps 3, 4 and Section 4.4 (own derivation, mpmath 40 digits, worst cases)."""
from mpmath import mp, mpf, pi, sqrt, exp, log, quad
mp.dps=40
A0=mpf(10)**-9
ok=True
def chk(name,val,rel,bound):
    global ok
    good={'<=':val<=bound,'<':val<bound,'>=':val>=bound,'>':val>bound}[rel]; ok&=bool(good)
    print(f'{name:70s} {mp.nstr(val,10):>16s} {rel:2s} {mp.nstr(mpf(bound),8):>12s} {"ok" if good else "FAIL"}   slack {mp.nstr(abs(val-bound)/(abs(mpf(bound)) if bound!=0 else 1),3)}')
eta1=24*sqrt(A0); chk('eta_1',eta1,'<=',mpf(1)/800)
e1=mpf(1)/800
# (4.8)
chk('(4.8) s/A_0 bound without o(1)',1/(1-2*e1),'<=',mpf('1.003'))
# (3f)
chk('(3f) coefficient 24*sqrt(1.003)*2',48*sqrt(mpf('1.003')),'<=',49)
chk('(3f) 49/80',mpf(49)/80,'<=',mpf('0.62'))
chk('(3f) sum',3+mpf('0.62')+mpf('0.1'),'<=',4)
chk('(3f) <n,N_T> - 1/5',sqrt(mpf(3))/2-mpf(1)/5,'>=',mpf(1)/2)
chk('(3g) (23/16)^2 vs s<=1.003 A_0',(mpf(23)/16)**2,'>',2)
# (4a)
chk('(4a) (1/2)^2/(3 pi)',mpf(1)/(12*pi),'<',mpf(1)/37)
# (4.11), reserves for delta_sigma/s
r=mpf('5e-5')
chk('(4.11) lambda=0.7',2*e1+mpf(38)/37*mpf('0.7')+r,'<=',mpf('0.7215'))
chk('(4.11) lambda=1',2*e1+mpf(38)/37+r,'<=',mpf('1.0296'))
chk('(4.11) lower: (1-2eta)-2eta-1/37 - 2 delta/s',1-4*e1-mpf(1)/37-2*r,'>=',mpf('0.967'))
# (4d)
chk('(4d) 3 pi 1.5 A0',3*pi*mpf('1.5')*A0,'<',mpf(1)/4)
chk('(4d) s^+ <= g/0.7 in units A_0',mpf('1.0296')*mpf('1.003')/mpf('0.7'),'<=',mpf('1.5'))
# (4f)
sm=mpf('1.0296')/mpf('0.98'); chk('(4f) s^-/s',sm,'<=',mpf('1.051'))
M=mpf('3.05e5'); chk('(4f) |I_0| <= 0.29*1.051/(0.01 M)',mpf('0.29')*mpf('1.051')/(mpf('0.01')*M),'<=',mpf('1e-4'))
c=9*M*mpf('1.003')*A0; chk('(4f) y^2/q',c,'<=',mpf('0.00276'))
chk('(4f) sqrt',sqrt(mpf('0.00276')),'<=',mpf('0.0526'))
# best split of sqrt(q) <= q/5+5/4 : equality at q=25/4
chk('(4f) sqrt q <= q/5+5/4 at q=6.25',mpf('6.25')/5+mpf(5)/4-sqrt(mpf('6.25')),'>=',0)
area=mpf('1.0296')*mpf('1.003')/80/2; chk('(4f) area term',area,'<=',mpf('0.0066'))
A=(2*pi+mpf('0.0066')+mpf('0.0658'))/(1-mpf('0.0106')); B=3/(1-mpf('0.0106'))
chk('(4f) const',A,'<=',mpf('6.424')); chk('(4f) slope',B,'<=',mpf('3.04'))
sg=sqrt(1-mpf('0.99')**2)
chk('(4f) q if l_i<=5 sqrt(A0)',mpf('6.424')+mpf('3.04')*5*sqrt(A0)/sg,'<=',mpf('6.428'))
chk('(*) 3pi/6.428',3*pi/mpf('6.428'),'>=',mpf('1.46'))
chk('(*) long curve: 25 vs 4.5 pi',mpf(25),'>=',mpf('4.5')*pi)
# monotone u^2/(a+bu): derivative sign
chk('(*) u^2/(a+bu) increasing: 2a+bu>0',mpf('6.424')*2,'>',0)
# (4g)
chk('(4g) s^+(0.7+)/s',mpf('0.7215')/mpf('0.7'),'<=',mpf('1.031'))
chk('(4g) exponent loss',mpf('1.46')/(1-mpf('0.99')**2)*mpf('1e-4'),'<=',mpf('0.0075'))
E=exp(mpf('0.0075'))
w=lambda l:(mpf('1.7')/mpf('0.3'))*(1-l)/(1+l)
I=quad(lambda l:mpf('1.031')*E*w(l)**mpf('0.73'),[mpf('0.7'),mpf('0.8'),mpf('0.9'),mpf('0.99')])
tail=mpf('1.031')*E*w(mpf('0.99'))**mpf('0.73')
print('   true value of the integral on (0.7,0.99):',mp.nstr(I,8),'  value at 0.99:',mp.nstr(tail,8))
up=I+tail*mpf('0.01'); chk('(4g) int s^+ (exact ODE bound)',up,'<=',mpf('0.182'))
lo=mpf('0.967')-mpf('0.02')*mpf('1.051')-mpf('0.7215'); chk('(4g) lower bound of int s^+',lo,'>=',mpf('0.2244'))
chk('(4g) contradiction',up,'<',lo)
# robustness: smallest exponent a (s'=-a s/(1-l^2)) for which there still is a contradiction
from mpmath import findroot
f=lambda a: mpf('1.031')*quad(lambda l:w(l)**(a/2),[mpf('0.7'),1])-lo
print('   contradiction survives as long as the rate constant is >',mp.nstr(findroot(f,0.8),6),'(text: 1.46)')
# 4.4
chk('(4.4) 17/1360',mpf(17)/1360,'<=',mpf(1)/80)
Am=2*pi-sqrt(4*pi**2-1); chk('(4.4) smaller area for l<=1',Am,'<=',mpf('0.2'))
chk('(4.4) 4pi-0.2 vs 3.5 pi',4*pi-mpf('0.2'),'>',mpf('3.5')*pi)
# c_eps for eps=0.1, J=0
t0=(mpf('0.1')/8)**2/5; A03=2*mpf(10)**12/t0**2; Ce=12*(2*12+12)*A03+49
print('   C_eps/m_*^2 =',mp.nstr(Ce,6),'  c_eps*m_* =',mp.nstr(1/sqrt(1360*Ce),6))
print('ALL OK' if ok else 'FAIL')
