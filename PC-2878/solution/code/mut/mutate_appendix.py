"""Planted errors for algebra_appendix.py (evidence for solution.md, section 10; not part of the proof).
Each pair changes one coefficient or sign in one formula of a temporary copy; at least one check must then give False.

    python3 mutate_appendix.py           about 1 minute with 6 processes; expected last line: planted errors: 44, not found: 0"""
import os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'algebra_appendix.py')
src = open(F, encoding='utf-8').read()
M=[("(u-I*kb)/4, -Gam","(u+I*kb)/4, -Gam"),("-I*R/2*(u-I*k)-2*c*(h+R*hR+I*hf)\nzero","-I*R/2*(u+I*k)-2*c*(h+R*hR+I*hf)\nzero"),("R*(k-u2+(u1**2+u2**2)/(2*kb)+4*c*h/kb)-4/k","R*(k-u2+(u1**2+u2**2)/(2*kb)+2*c*h/kb)-4/k"),
("+4/k-R*(k-u2)-2*c*(h+R*hR+I*hf)))","+4/k+R*(k-u2)-2*c*(h+R*hR+I*hf)))"),("(R*hR+ell*h+I*hf)","(R*hR+h+I*hf)"),("-8*R*J+8*c*R*(h+R*hR)))","-6*R*J+8*c*R*(h+R*hR)))"),("+4*R*J-8*c*R*(h+R*hR)))","+4*R*J-8*c*R*(h-R*hR)))"),
("(1+R**2*(k-u2)/2+c*R**2*hR)","(1+R**2*(k-u2)/2+2*c*R**2*hR)"),("-2*P**3*rho**4*l*a+P**2*rho**3*b, 2","-P**3*rho**4*l*a+P**2*rho**3*b, 2"),("+8*P**3*rho**4*l*a-2*P**2","+4*P**3*rho**4*l*a-2*P**2"),("-64*P**4*rho**4*l*a+16*P**3","+64*P**4*rho**4*l*a+16*P**3"),
("-3*P**2*rho/2+(1-de)","-3*P**2*rho+(1-de)"),("-8*P**2*rho**2*Hh*(U1-I*U2)/n,","-8*P**2*rho**2*Hh*(U1+I*U2)/n,"),("+rho*P*l*(U1-I*U2)/2-2*P**2","+rho*P*l*(U1-I*U2)-2*P**2"),("-X**3*P*Y*S/2, 2-X**2/2","+X**3*P*Y*S/2, 2-X**2/2"),("+8*X**2*P+4*X**6*P**2-2*X**6","+8*X**2*P+2*X**6*P**2-2*X**6"),
("-4*X**2*P-2*X*P*lX*Y*S","-2*X**2*P-2*X*P*lX*Y*S"),("-64*P**2*X**2-32*X**6","-64*P**2*X**2-16*X**6"),("+X**5*P/4*tau-3*P/4","+X**5*P/4*tau-P/4"),("-2*q+y2/4+rr*V2-2*I*chf","-2*q+y2/4-rr*V2-2*I*chf"),("-2*chf*v1+V2*((k-6*rr)","+2*chf*v1+V2*((k-6*rr)"),("rr*(q-rr*V2/2)","rr*(q+rr*V2/2)"),
("(-q+rr*V2+y2/4))","(-q+rr*V2+y2/2))"),("(2*(rho-4)-b2))\nN","(2*(rho-4)+b2))\nN"),("-bb**2/4+rho*P*l","-bb**2/2+rho*P*l"),("+(rho-4)*du/8))","+(rho-4)*du/4))"),("     - (1-U2+l**2*n/2+4","     - (1-U2+l*n/2+4"),("(3-3*D+D**2)/ND*(1+D))","(3-3*D+D**2)/ND*(1-D))"),("-3*C**2+2*rt*C**3))","-3*C**2+rt*C**3))")]
M+=[("-cc*sp.re(sp.expand(q0))-cc**2/2))","-cc*sp.re(sp.expand(q0))-cc**2))"),("(kin(q0, P0)-cc*sp.re","(kin(q0, P0)+cc*sp.re"),("-ka**2*Khat/(4*R))","-ka**2*Khat/(2*R))"),("+C0/2-ka**2*Khat","+C0-ka**2*Khat"),("+2*cc+ka**2*Gs","+cc+ka**2*Gs"),
("Xq-R*(P0+I*cc-I*(q0+cc))","Xq-R*(P0+I*cc+I*(q0+cc))"),("-ka*Z**2/R**3-cc-cc*ka","-ka*Z**2/R**3+cc-cc*ka"),("cc*ka*Z**2/R*(hR+I/R*hf)))","cc*ka*Z**2/R*(hR-I/R*hf)))"),("(2*sp.sqrt(2))+cc*z/sp.sqrt(2)\nparts","(2*sp.sqrt(2))-cc*z/sp.sqrt(2)\nparts"),
("Kprime-mu/8*Khat","Kprime-mu/4*Khat"),("(2*sp.sqrt(2))+cc*a/sp.sqrt(2))","(2*sp.sqrt(2))+I*cc*a/sp.sqrt(2))"),("(dot(wz, dz)-dot(z, dw))/8)","(dot(wz, dz)-dot(z, dw))/4)"),("-2*r*(kbar-K*U2)-4*(1/r","-2*r*(kbar-K*U2)+4*(1/r"),("-4*(1/r-r**2+r**2*b)))","-4*(1/r-r**2+2*r**2*b)))"),("(a+b-2*rho*P*l*a))-2*r*","(a+b-rho*P*l*a))-2*r*")]


def one(task):
    n, (a, b) = task
    if src.count(a) != 1:
        return False, '%2d PATTERN FOUND %d TIMES: %s' % (n, src.count(a), a)
    name = os.path.join(T, 'm%02d.py' % n)
    with open(name, 'w', encoding='utf-8') as f:
        f.write(src.replace(a, b))
    out = subprocess.run([sys.executable, '-B', name], capture_output=True, text=True).stdout.splitlines()
    bad = [line.rsplit(None, 1)[0].strip() for line in out if line.endswith('False') and not line.startswith('all true')]
    return bool(bad), '%2d %s  %d failing: %s' % (n, 'found' if bad else 'NOT FOUND', len(bad), '; '.join(bad[:2]))


with tempfile.TemporaryDirectory() as T, ThreadPoolExecutor(6) as ex:
    results = list(ex.map(one, enumerate(M, 1)))
for good, line in results:
    print(line)
missed = sum(not good for good, line in results)
print('planted errors: %d, not found: %d' % (len(M), missed))
sys.exit(missed > 0)
