"""STEP X7 (rigorous).  Global existence and decay from scale invariantly small data on a complete cone (Lemma 8.6 of solution.md), and its hypothesis at the end of the
dispersing orbits.   L(u)=L0+(u-u0)/2, z=r/L, N=sup (r+L)|h_r|:  |Psi|<=N psi1, 2m/r<=N^2 psi2, psi1=1-ln(1+z)/z, psi2=(1/z)int_0^z psi1^2 (both increasing), gbar<=exp(N^2 int psi1^2 dz/z);
along rays d n^/d(-ln z)<=a n^+s,  a=(2w/y)/(1+z/gbar), s=((1+z)/z)(|Psi|/y)max(Psi^2,3w)/(1+z/gbar).  N0 is admissible if for some Nm>N0
   N0 e^A(inf)+int_0^inf s e^A dlnz < Nm,   A(z)=int_0^z a dlnz;     second weight (r+L)^2: int b e^A dlnz<1, b=((1+z)/z)^2(ln(1+z)-z/(1+z))max(Psi^2,3w)/(y(1+z/gbar)).
All integrals are upper Riemann sums of monotone factors.   usage: dispersal.py fate_pos.pkl exterior_pos.json out.json kappa"""
import sys,json,pickle,numpy as np
UP=1+1e-9
def closes(N0,Nm,M=40001,z0=1e-5,zM=1e9):
    """returns (left side of the closing condition, second-weight constant)"""
    z=np.exp(np.linspace(np.log(z0),np.log(zM),M)); h=np.log(zM/z0)/(M-1); f1=lambda z:np.where(z<1e-2,z/2-z**2/3+z**3/4,1-np.log1p(z)/z)*UP       # alternating series: upper bound
    p1=np.minimum(f1(z),1.); up=p1[1:]                               # on the cell [z_i,z_i+1]: psi1<=psi1(z_i+1)
    I=np.concatenate([[z0**3/12],z0**3/12+np.cumsum(up**2*np.diff(z))])*UP; p2=np.minimum(I/z,1.)*UP; ct=np.concatenate([[z0**2/8],z0**2/8+np.cumsum(up**2*h)])*UP
    P=Nm*up; w=Nm**2*p2[1:]; y=1-w; assert y.min()>0; G=np.exp(Nm**2*ct[1:])*UP; v=1/(1+z[:-1]/G); a=2*w/y*v; mx=np.maximum(P*P,3*w); s=(1+z[:-1])/z[:-1]*P/y*mx*v
    # z<z0: w<=N^2 z^2/12, Psi<=N z/2, y>.9 : int a<=N^2 z0^2/10, int s<=N^3 z0^2  ;  z>zM: psi<=1, gbar<=G_M (z/zM)^(Nm^2)
    A=Nm**2*z0**2/10+np.concatenate([[0],np.cumsum(a*h)]); tail=G[-1]/zM/(1-Nm**2)*UP; At=2*Nm**2/(1-Nm**2)*tail; Ainf=(A[-1]+At)*UP; Is=(Nm**3*z0**2*2+(s*np.exp(A[1:])*h).sum()+3.1*Nm**3/(1-Nm**2)*tail*np.exp(Ainf))*UP
    l=np.where(z[1:]<1e-2,z[1:]**2/2,np.log1p(z[1:])-z[1:]/(1+z[1:]))*UP; b=((1+z[:-1])/z[:-1])**2*l*mx/y*v; Ib=(Nm**2*z0**2+(b*np.exp(A[1:])*h).sum()+3.1*Nm**2/(1-Nm**2)*(2+np.log(zM)+1/(1-Nm**2))*tail*np.exp(Ainf))*UP      # ln(1+z)-z/(1+z) increasing
    return (N0*np.exp(Ainf)+Is)*UP,Ib
if __name__=='__main__':
    a=sys.argv; res=pickle.load(open(a[1],'rb'))['res']; ex=json.load(open(a[2])); ka=float(a[4]); assert ex['ok']; N=[]
    for v in res:
        f=v['fin']; assert v['ok'] and f is not None; xl,xh=f['xb']; ni=float(((f['x_hi']+ka*xh)*f['hx']).max()); ne=(1+ka*xh/xl)*ex['end']['%d,%d'%(v['k'],v['i'])]; N.append((max(ni,ne)*UP,ni,ne,v['k'],v['i'],float(f['hx'][0]*xh)))
    N0=max(N)[0]; best=min((t for t in np.linspace(1.02,2.,99) if N0*t<.9 and closes(N0,N0*t,8001)[0]<.995*N0*t),default=1.2); L,b=closes(N0,N0*best); ok=L<N0*best and b<1      # smallest admissible Nm
    print('%d cells, L0=%.2f r_b: N0<=%.4f (inside label b %.4f, outside %.4f); Nm=%.4f: closing condition %.4f<Nm, second weight %.3f<1  %s;  sup |h_r(0)| r_b at the end %.3f'%(len(N),ka,N0,max(v[1] for v in N),max(v[2] for v in N),N0*best,L,b,'OK' if ok else 'FAILS',max(v[5] for v in N)))
    lo,hi=N0,1.
    for _ in range(30):
        m=(lo+hi)/2; good=any(closes(m,m*t,8001)[0]<m*t for t in np.linspace(1.02,2.4,60) if m*t<.9); lo,hi=(m,hi) if good else (lo,m)
    print('largest admissible N0 about %.3f'%lo); json.dump(dict(ok=bool(ok),kappa=ka,N0=N0,Nm=N0*best,lhs=L,second=b,inside=max(v[1] for v in N),outside=max(v[2] for v in N)),open(a[3],'w'),indent=1)
