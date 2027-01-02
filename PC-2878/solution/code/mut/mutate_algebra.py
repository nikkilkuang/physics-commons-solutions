"""Mutation test of algebra_extra.py (evidence for solution.md, section 10; not part of the proof).
Each line changes one coefficient or sign in one formula of a temporary copy; at least one check must then fail."""
import subprocess,sys,os,tempfile
from concurrent.futures import ThreadPoolExecutor
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','algebra_extra.py'); s=open(F).read(); T=tempfile.mkdtemp()
M=[("-2*R*(Zx*W2-Zy*W1)","+2*R*(Zx*W2-Zy*W1)"),("-2*r*C**3-(1-r*C)**2","-3*r*C**3-(1-r*C)**2"),("(C*Pi-1/d**3)))","(C*Pi-2/d**3)))"),("ex(TC/r**2-Pi)","ex(TC/r**2-2*Pi)"),("1-3*S2/d**2","1-2*S2/d**2"),
("Pi+3*(C+r)/d**5","Pi+2*(C+r)/d**5"),("(1/d-1+r*C)/r**2)","(1/d-1-r*C)/r**2)"),("(C-(C+r)/d**3)/r","(C-C/d**3)/r"),("+2*Rr**2-c","+3*Rr**2-c"),("(1+De)/De**2)","(2+De)/De**2)"),
("(2*(rho-4)-b2)","(2*(rho-4)+b2)"),("-2*rho**2*(bb+l*a+I*e))/((1","-rho**2*(bb+l*a+I*e))/((1"),("(b2-l*P*n/2-4*P*rho**2*l*a)","(b2-l*P*n/2-2*P*rho**2*l*a)"),("eta=8*sp.pi*PP","eta=4*sp.pi*PP"),
("i1*sp.cos(et)+i2*sp.sin(et)","i1*sp.cos(et)-i2*sp.sin(et)"),("+rho**3*l*a+(rho-4)/P*d1/8","+rho**3*l*a+(rho-4)/P*d1/4"),("+2/p+2*I*us","+2/p-2*I*us"),("(-a[1],a[0],a[3],-a[2])","(-a[1],a[0],-a[3],a[2])"),("dot(II(m),v)/2)","dot(II(m),v))"),
("ex(Pi-(1-1/d**3)/r)","ex(Pi-(1-1/d**2)/r)"),("ex(TC/r**2-(1-1/d**3)/r)","ex(TC/r**2-(1-1/d)/r)"),("r**2/(1-r)))","r**2/(1+r)))"),("(w1*dz1+w2*dz2)","(w1*dz1-w2*dz2)")]
def one(t):
    n,(a,b)=t
    if s.count(a)!=1: return n,'PATTERN FOUND %d TIMES: %s'%(s.count(a),a)
    f='%s/m%02d.py'%(T,n); open(f,'w').write(s.replace(a,b)); o=subprocess.run([sys.executable,f],capture_output=True,text=True).stdout.splitlines()
    bad=[l for l in o if l.startswith('FAIL')]; return n,'%s  %d failing: %s'%('detected' if bad else 'NOT DETECTED',len(bad),'; '.join(bad[:2]))
with ThreadPoolExecutor(6) as ex:
    for n,r in ex.map(one,enumerate(M)): print(n,r)
print(subprocess.run([sys.executable,F],capture_output=True,text=True).stdout.splitlines()[-1])
