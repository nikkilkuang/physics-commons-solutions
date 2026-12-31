# facts of sections 0-2 as they are used later: (i) index of a homogeneous quadratic field without common factor is in {-2,0,2};
# (ii) 3.5(1): (d,beta^p,beta^q,e) are local coordinates at alpha_T(d) (12x12 Jacobian), smooth family 'a'
import sys; sys.argv=['x']
exec(open('reviews/scratch_A/s8_smooth.py').read().split("if __name__=='__main__':")[0])
rng=np.random.default_rng(0); cnt={}
t=np.linspace(0,2*np.pi,20001); C_,S_=np.cos(t),np.sin(t)
for k in range(3000):
    a=rng.normal(size=6); p=a[0]*C_*C_+a[1]*C_*S_+a[2]*S_*S_; q=a[3]*C_*C_+a[4]*C_*S_+a[5]*S_*S_
    if np.min(np.hypot(p,q))<1e-2: continue
    an=np.unwrap(np.arctan2(q,p)); i=int(round((an[-1]-an[0])/(2*np.pi))); cnt[i]=cnt.get(i,0)+1
print('index of random quadratic homogeneous fields:',cnt)
xi=np.array([0.37,1.0])
def crit(pt,dv,a):
    y=np.array(pt,float)
    for it in range(30):
        J=jet(y[0],y[1],dv,a); g=np.array([xi[0]*J[1]+xi[1]*J[7],xi[0]*J[2]+xi[1]*J[8]])
        Hh=np.array([[xi[0]*J[3]+xi[1]*J[9],xi[0]*J[4]+xi[1]*J[10]],[xi[0]*J[4]+xi[1]*J[10],xi[0]*J[5]+xi[1]*J[11]]])
        s=np.linalg.solve(Hh,-g); y=y+s
        if np.linalg.norm(s)<1e-15: break
    return y
def coords(a,dv,p0,q0):
    p=crit(p0,dv,a);q=crit(q0,dv,a); Jp=jet(*p,dv,a);Jq=jet(*q,dv,a)
    D=q[0]-p[0]; sl=(q[1]-p[1])/D
    p2,q2=second(p,dv,a,sl); S=np.array([q2[2]/2,-q2[1]/D,q2[0]/(2*D*D)])
    e=(np.polyval(S,c0)+D*c0*np.polyval(Gp0,c0))/D
    return np.array([D,Jp[0],Jp[6],Jp[1],Jp[2],Jq[0],Jq[6],Jq[1],Jq[2],*e])
for dv in (0.0025,0.01,0.04):
    dat=np.load('reviews/scratch_A/T_a_%g.npy'%dv); z=dat[1:16]; a=z[:12]; p0=z[12:14]; q0=[z[12]+1,z[13]+z[14]]
    J=np.array([(coords(a+1e-6*v,dv,p0,q0)-coords(a-1e-6*v,dv,p0,q0))/2e-6 for v in np.eye(12)]).T
    print('d=%g: coordinates at alpha_T (D,beta^p,beta^q,e)='%dv,np.round(coords(a,dv,p0,q0),6),' det of the 12x12 Jacobian %.4g, smallest singular value %.3g'%(np.linalg.det(J),np.linalg.svd(J)[1].min()))
