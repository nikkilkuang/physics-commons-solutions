"""Parameter domain D={0<a,b<1, kappa^2>0} (LNO eq. (kappa2)): connectedness and the bounds |a-b|<1/3, 1/3<T<3.  sg=a+b, p=ab."""
import sympy as sp
sg,p,a,e=sp.symbols('sigma p a eta'); k2=-9*p**2+6*p*(sg+1)**2-(sg+1)**3*(sg-sp.Rational(1,3))
# d kappa^2/dp = 6(sg+1)^2-18p > 0 for p<=sg^2/4
assert sp.expand(sp.diff(k2,p)-(6*(sg+1)**2-18*p))==0 and sp.expand(6*(sg+1)**2-18*sg**2/4-(sp.Rational(3,2)*sg**2+12*sg+6))==0
print('kappa^2 increases with p=ab at fixed a+b (p<=(a+b)^2/4): PASS')
assert sp.expand(k2.subs({sg:2*a,p:a**2})-(1-a)**3*(3*a+1)/3)==0; print('diagonal: kappa^2=(1-a)^3(3a+1)/3 > 0: PASS')
q=sp.factor(k2.subs(p,(sg**2-sp.Rational(1,9))/4)); f=-sg**3+5*sg**2-7*sg-sp.Rational(23,3)
assert sp.expand(q-(sg-sp.Rational(1,3))*f/16)==0
crit=[c for c in sp.solve(sp.diff(f,sg),sg) if sp.Rational(1,3)<=c<=2]; assert max([f.subs(sg,x) for x in crit+[sp.Rational(1,3),2]])<0
print('|a-b|=1/3: kappa^2=(sigma-1/3)(-sigma^3+5sigma^2-7sigma-23/3)/16 < 0 for 1/3<sigma<2, hence |a-b|<1/3 on D: PASS')
print('min T=1+sigma-3|a-b| > 1-2|a-b| > 1/3 on D, because sigma=a+b>|a-b|: PASS')
# T<3: if max T=1+sigma+3|a-b|>=3 at a point of D, decrease |a-b| at fixed sigma to (2-sigma)/3; kappa^2 increases, so it would be >0 there
z=sp.expand(k2.subs(p,(sg**2-((2-sg)/3)**2)/4)+(sg-2)**2*(sg+1)**2/9); assert z==0
print('max T=3: kappa^2=-(sigma-2)^2(sigma+1)^2/9 < 0, hence T<3 on D: PASS')
# numerical scan as a cross-check of 1/3<T<3
import random; random.seed(1); n=0; lo=9; hi=-9
while n<200000:
    x,y=random.random(),random.random(); n+=1
    if -9*x*x*y*y+6*x*y*(x+y+1)**2-(x+y+1)**3*(x+y-1/3)>0: lo=min(lo,1+x+y-3*abs(x-y)); hi=max(hi,1+x+y+3*abs(x-y))
print('random scan: min T=%.4f, max T=%.4f'%(lo,hi)); assert lo>1/3 and hi<3; print('PASS')
