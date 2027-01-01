"""Energy and angular momenta from the Weyl tensor at infinity (boundary stress tensor) against E from the first law (tables6.py) and J1 from the horizon integrals, for stored ring solutions.
   The electric Weyl tensor is multiplied by the power of the conformal factor that makes it finite and extrapolated to infinity with polynomials.  This loses many digits on most grids (few nodes at distances large compared with the ring, or
   nodes very close to infinity).  So 20 extrapolations are made for every solution (polynomial degree 3,4,5,6,8; last nodes with conformal factor > .03,.07,.12,.2), the result is their median, and its error is judged by their interquartile range
   alone, without using the values it is compared with: a solution counts if this range is below 1 % (second line: 2 %) for E and for J1.
   Last columns: S/S*_K with E from infinity (S, J_i from the horizon), i.e. without use of the first law, and with E from the first law.
usage: check_energy.py [files or folders with .npz]      default: solution/data/start"""
import sys,os,glob,warnings; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); warnings.filterwarnings('ignore'); os.environ.setdefault('LOGV','1'); from ringsolve import *; import tables6 as t6; from gg_entropy import sstar
SET=[(o,d) for o in (.03,.07,.12,.2) for d in (3,4,5,6,8)]
def boundaries(s):
    """(E,J1,J2) at infinity for all settings (smallest conformal factor used, degree); nan where a line of constant x has too few nodes"""
    g=s.g; D=np.stack([(s.u1@d.T).T for d in g.D1],-1); idx=np.arange(g.N1).reshape(g.n1,g.m)[:,:-1].ravel(); T,O=compiled(s.spin)[3](D[idx],g.X1[idx],g.Y1[idx],s.par); T=np.array(T).reshape(g.n1,g.m-1,3); O=np.array(O).reshape(g.n1,g.m-1); t=g.s1[:-1]
    q,w=np.polynomial.legendre.leggauss(40); xq=-1+(g.xc+1)*(q+1)/2; w=w*(g.xc+1)/2*(2*pi)**2/2*(1-g.a**2)**2/(2*g.a**2*np.abs(xq)**3); P=interp(g.x1,xq); out=[]
    for omin,deg in SET:
        F=np.full((g.n1,3),np.nan)
        for i in range(g.n1):
            k=np.where(O[i]>omin)[0][-(deg+1):]
            if len(k)==deg+1: F[i]=interp(t[k],1.0)[0]@T[i,k]
        I=w@(P@F); out.append((I[0],-I[1],-I[2]))
    return np.array(out)
if __name__=='__main__':
    R,_=t6.ring_rows(); tab={}; [tab.setdefault((round(np.log(r['kap']),4),round(np.log(r['O1']-1),4),round(r['O2'],4)),r) for t in R for r in R[t]]; F=[]; D=[]; n=0; key=lambda z:(round(np.log(float(z['kap'])),4),round(np.log(float(z['O1'])-1),4),round(float(z['O2']),4)); seen=set()
    for a in sys.argv[1:] or [os.path.join(t6.data,'start')]: F+=sorted(glob.glob(os.path.join(a,'*.npz'))) if os.path.isdir(a) else [a]
    for f in F:
        z=np.load(f)
        if 'O1' not in z or 'logv' not in z or 'kap' not in z or 'uc' in z or 'u3' in z or float(z['O1'])<=1: continue
        q=tab.get(key(z))
        if q is None: continue
        n+=1; B=boundaries(Ring.load(f)); m=np.nanmedian(B,0); w=np.nanquantile(B,.75,axis=0)-np.nanquantile(B,.25,axis=0); D.append((q['kap'],q['O1'],q['O2'],m[0],w[0]/abs(m[0]),q['delta']+q['J1']+q['J2'],m[1],w[1]/abs(m[1]),q['J1'],q['S']/float(sstar(max(m[0],q['J1']+q['J2']+1e-9),q['J1'],q['J2'])[0]),q['ratio'],q['delta']))
    D=np.array(sorted(D)); s=np.maximum(D[:,4],D[:,7]); G=D[s<.01]; print('%d ring solutions, %d of them with a spread of the extrapolations below 1 %%, %d below 2 %%'%(len(D),len(G),(s<.02).sum()))
    print('|  κ  |  Ω₁  | Ω₂ | E at infinity | spread | E first law | J₁ at infinity | spread | J₁ horizon | S/S* with E at infinity | S/S* with E first law |')
    for d in G[np.unique(np.linspace(0,len(G)-1,min(30,len(G))).astype(int))]: print('| %.4f | %.4f | %.2f | %.5g | %.1e | %.5g | %.5g | %.1e | %.5g | %.4f | %.4f |'%tuple(d[:11]))
    for c in (.01,.02):
        for nm,m in (('one spin',D[:,2]==0),('two spins',D[:,2]>0)):
            k=m&(s<c)
            if k.any(): e=abs(D[k,3]/D[k,5]-1); j=abs(D[k,6]/D[k,8]-1); print('spread < %d %%, %s: %d solutions, E from %.2g to %.3g; relative difference (median, 90 %%, max): E %.1e, %.1e, %.1e; J1 %.1e, %.1e, %.1e'%(round(100*c),nm,k.sum(),D[k,5].min(),D[k,5].max(),np.median(e),np.quantile(e,.9),e.max(),np.median(j),np.quantile(j,.9),j.max()))
            if k.any() and c<.015: x=D[k,9]; y=D[k,10]; v=abs(x/y-1); i=int(np.argmax(x)); print('      S/S*: largest value with E at infinity %.4f (%.4f with the first law) at (%.3f,%.4f,%.2f); relative difference (median, 90 %%, max) %.1e, %.1e, %.1e'%(x[i],y[i],*D[k][i,:3],np.median(v),np.quantile(v,.9),v.max()))
