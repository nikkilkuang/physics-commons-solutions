"""Check the physical crossing packet directly in the original Lorentzian metric."""
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.special import expit

from check_ring_dirichlet import coefficients, metric_jets, PHASES, PRECISE_CONTACT, TENSORS
from enclose_ring_second import ring
from enclose_ring_physical_seed import REFERENCE, saved_packet, separated_series

HERE = Path(__file__).resolve().parent
N = 32768
FREQ = np.array([.23284483, .08356263])
WIDTH = np.array([.23, .16])
SLOPE = .69342720


def high_precision_phase():
    mp.mp.dps = 80
    polynomial, error = separated_series()
    def exact(value):
        a,b = value.as_integer_ratio()
        return mp.mpf(int(a))/int(b)
    with np.load(HERE/"ring_trial_32768.npz",allow_pickle=False) as data:
        center = [exact(v) for v in data["center"]]
        scale = [exact(data["frame"][k,k]) for k in (3,4)]
    contact = mp.mpf("0.9458505407970484632061392467978846986")
    largest = mp.mpf(0)
    for S,X,Y in ((-1,-1,1),(1,1,-1),(0,0,0),(.5j,.5,.25),(1j,-.25,.75)):
        shape = contact-(mp.mpf(".555")+mp.mpf(".015")*S)/N
        x = center[0]+scale[0]*mp.mpf(".23")*X
        j = center[1]+scale[1]*mp.mpf(".16")*Y
        gram = mp.matrix(ring(shape,x,j,root=mp.sqrt)[0].tolist())
        k = mp.matrix([0,2,-1])
        physical = N*(k.T*mp.lu_solve(gram,k))[0]
        model = sum(exact(v)*mp.mpc(S)**i*mp.mpf(X)**m*mp.mpf(Y)**n
                    for (i,m,n),v in np.ndenumerate(polynomial))
        largest = max(largest,abs(model-physical))
    assert largest < exact(error)
    print("80-digit full-metric phase compared with translated polynomial, largest discrepancy",
          mp.nstr(largest,8))


def cut_jet(y, scaled_width):
    s = np.abs(y)/scaled_width
    u = np.clip((s-.85)/.15, 0., 1.)
    value = (1-u)**3*(1+3*u+6*u*u)
    du = np.sign(y)/(.15*scaled_width)
    return value, -30*u**2*(1-u)**2*du, -60*u*(1-u)*(1-2*u)*du**2


def ground_cut(y, scaled_width):
    s = (np.abs(y)/scaled_width-.48)/.02
    cropped = (s <= 0).astype(float)
    interior = (s>0)&(s<1)
    a = s[interior]
    cropped[interior] = expit(1/a-1/(1-a))
    return cropped


def packet_jets(y, coefficients, harmonic=N, widths=WIDTH):
    y1,y2 = y.T
    def evaluate(derivatives):
        p = coefficients
        for axis,n in enumerate(derivatives):
            p = np.polynomial.polynomial.polyder(p,m=n,axis=axis)
        return np.polynomial.polynomial.polyval2d(y1,y2,p).T
    val = evaluate((0,0))
    first = [evaluate((1,0)),evaluate((0,1))]
    second = [evaluate((2,0)),evaluate((0,2))]
    scaled = np.sqrt(harmonic*FREQ)*widths
    cuts = [cut_jet(y[:,i],scaled[i]) for i in range(2)]
    field = val*(cuts[0][0]*cuts[1][0])[:,None]
    derivatives, hessians = [], []
    for i in range(2):
        c,dc,ddc = [v[:,None] for v in cuts[i]]
        other = cuts[1-i][0][:,None]
        coord = y[:,i,None]
        d = first[i]-coord*val
        dd = second[i]-2*coord*first[i]+(coord**2-1)*val
        derivatives.append(other*(dc*val+c*d))
        hessians.append(other*(ddc*val+2*dc*d+c*dd))
    row = ground_cut(y1,scaled[0])*ground_cut(y2,scaled[1])
    return field, derivatives, hessians, row


def physical_residual(order, sigma, polynomial):
    nodes, weights = np.polynomial.hermite.hermgauss(order)
    y = np.stack(np.meshgrid(nodes,nodes,indexing="ij"),axis=-1).reshape(-1,2)
    z = y/np.sqrt(N*FREQ)
    weight = np.outer(weights,weights).ravel()/np.pi
    u,du,ddu,row = packet_jets(y,polynomial)
    f = np.loadtxt(HERE/"ring_finite_basis.txt")/1e9
    fi = np.linalg.inv(f)
    t = PRECISE_CONTACT-np.longdouble(str(sigma))/N
    norm2 = trace2 = signed = 0.
    for start in range(0,len(z),96):
        ids = slice(start,start+96)
        (kin,phase,spin,drift,zero),(metric,_,_) = coefficients(t,z[ids],True)
        # Direct rough-wave connection and independently differentiated Riemann.
        field = u[ids]
        value = (N*phase[None,:]*field.T).T
        value += np.einsum("nab,nb->na",fi@(spin+zero/N)@f,field)
        for i in range(2):
            value += np.sqrt(FREQ[i]/N)*np.einsum("nab,nb->na",fi@drift[i]@f,du[i][ids])
            value -= FREQ[i]*kin[:,i,None]*ddu[i][ids]
        value[:,0] -= SLOPE*(sigma-float(REFERENCE))*row[ids]
        norm2 += weight[ids]@np.sum(value**2,axis=1)
        h = np.einsum("na,a,aij->nij",field@f.T,PHASES,TENSORS,optimize=True)
        inv = np.linalg.inv(metric)
        trace = np.einsum("nij,nij->n",inv,h)
        trace2 += weight[ids]@abs(trace)**2
        contraction = np.einsum("nij,nij->n",h.conj(),inv@h@inv)
        signed += weight[ids]@(np.sqrt(-np.linalg.det(metric))*contraction.real)
    return np.sqrt(norm2),np.sqrt(trace2),signed


def natural_norm_check():
    points=np.array([[x*.23,y*.16] for x in (-1,0,.5,1) for y in (-1,-.5,0,1)])
    g,_,_=metric_jets(float(PRECISE_CONTACT-float(REFERENCE)/N),points)
    inv=np.linalg.inv(g)
    n=-inv[:,:,0]/np.sqrt(-inv[:,0,0,None])
    L=np.loadtxt(HERE/"ring_finite_basis.txt")/1e9
    h=np.einsum("a,a,aij->ij",L[:,0],PHASES,TENSORS)
    norms=[]
    for matrix in (inv,inv+2*n[:,:,None]*n[:,None,:]):
        mass=np.einsum("ij,nik,njl,kl->n",h.conj(),matrix,matrix,h,optimize=True)
        norms.append(np.sqrt(-np.linalg.det(g))*mass.real)
    assert norms[0].min()>.587 and norms[1].max()<2.314
    print("Direct Lorentzian ground minimum and reflected maximum on test grid",
          format(norms[0].min(),".10g"), format(norms[1].max(),".10g"))


def exact_polynomial_tests():
    y,a = sp.symbols("y a",real=True)
    for n in range(35):
        result = sum(sp.factorial(n)*sp.hermite(n-2*j,y)/
                     (2**n*sp.factorial(j)*sp.factorial(n-2*j)) for j in range(n//2+1))
        assert sp.expand(result-y**n)==0
    cutoff=(1-a)**3*(1+3*a+6*a**2)
    assert sp.expand(sp.diff(cutoff,a)+30*a**2*(1-a)**2)==0
    assert sp.expand(sp.diff(cutoff,a,2)+60*a*(1-a)*(1-2*a))==0
    print("Exact Hermite monomial transforms through degree 34 and quintic cutoff derivatives verified")


def main():
    exact_polynomial_tests()
    high_precision_phase()
    natural_norm_check()
    p = saved_packet().astype(float)*2.**-44
    for s in (.54,float(REFERENCE),.57):
        results = [physical_residual(n,s,p) for n in (24,36)]
        values = [r[0] for r in results]
        bound = 2e-9+.010*abs(s-float(REFERENCE))
        assert max(values) < bound
        print("Direct physical packet residual at shape displacement and orders 24, 36",
              s,*(format(v,".9g") for v in values))
        if s==float(REFERENCE):
            _,trace,signed=results[-1]
            assert trace<2e-7 and signed>.39
            print("Central trial trace L2 norm and Lorentz contraction at order 36",
                  format(trace,".8g"),format(signed,".10g"))


if __name__ == "__main__":
    main()
