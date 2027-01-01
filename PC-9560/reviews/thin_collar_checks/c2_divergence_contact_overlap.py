"""c2: (4.15) with ALL boundary pieces, on a set U with
   - a contact set T n S of positive area (d = 0),
   - an open piece where graph(phi) = T with the SAME outer normals of U and V (extra flux, dropped in the text),
   - an open piece where graph(phi) = T with OPPOSITE normals (no flux),
   - columns that meet T twice.
 U = ball {|x|^2+(d-c)^2 < R^2} n {d>0} in the metric dd^2 + h(d)^2 |dx|^2;  E_0 = complement.  T = sphere part u disc in S.
 Surface integrals: quadrature on the sphere (angle parametrisation) and on the disc.  Volume integral: Monte-Carlo-free 3d quadrature.  Everything is computed
 without using the column argument.  phi is not rotationally symmetric.
 Checked identity:  int_{T n V}<N,d_d> - int_{U^phi} J + int_{U n V} H_d dvol = int_{overlap, same normals} J   (>= 0).
"""
import numpy as np, sys
ok = True
R, c = 0.5, 0.3; a0 = np.sqrt(R*R-c*c)
def lower(r2): return c-np.sqrt(np.maximum(R*R-r2, 0))
def upper(r2): return c+np.sqrt(np.maximum(R*R-r2, 0))
def phi(x, y):
    """Lipschitz, 0 near the boundary of D_1; equals the upper cap on an open set, the lower cap on another one"""
    r2 = x*x+y*y; r = np.sqrt(r2)
    base = 0.95*np.clip((0.9-r)/0.5, 0, 1)*(1+0.25*np.sin(3*x+1)*np.cos(2*y))
    w = np.clip((0.40-np.hypot(x-0.05, y))/0.05, 0, 1)                    # window for the overlap with the upper cap
    up = np.minimum(base, np.where(r2 < 0.43**2, upper(np.minimum(r2, 0.43**2)), 9.))
    ph = w*up+(1-w)*base
    v = np.clip((0.06-np.hypot(x+0.44, y-0.05))/0.02, 0, 1)*(r2 < R*R)     # window for the overlap with the lower cap (there lower > 0, since |x| > a0)
    return (1-v)*ph+v*lower(np.minimum(r2, R*R))
def run(h, dh, lab, n=2400, m=60):
    global ok
    J = lambda d: h(d)**2; H = lambda d: 2*dh(d)/h(d); eps = 1e-9
    # x-grid for the graph pieces
    g = (np.arange(n)+.5)/n*2-1; X, Y = np.meshgrid(g, g, indexing='ij'); da = (2/n)**2; P = phi(X, Y); r2 = X*X+Y*Y; ins = r2 < R*R
    up = ins & (np.abs(P-upper(r2)) < eps); lo = ins & (np.abs(P-lower(r2)) < eps) & (P > 0)
    Uphi = ins & (P > 0) & (P < upper(r2)-eps) & (P > lower(r2)+eps)
    I1 = np.sum(J(P)[Uphi])*da; extra = np.sum(J(P)[up])*da; opp = np.sum(J(P)[lo])*da
    # T n V: contact disc
    con = (r2 < a0*a0) & (P > 0); F = np.sum(con)*da*J(0.0); cont = F
    # T n V: sphere, points (R sin t cos p, R sin t sin p, c + R cos t); N points INTO the ball; dA<N,d_d> = -J(d) * (dx dy with sign)
    nt, npn = 3000, 3000; t = (np.arange(nt)+.5)/nt*np.pi; p = (np.arange(npn)+.5)/npn*2*np.pi; st, ct = np.sin(t), np.cos(t)
    S1 = 0.; area = 0.; exc = 0.; gradT = 0.
    for pp in p:
        x, y, d = R*st*np.cos(pp), R*st*np.sin(pp), c+R*ct
        inV = (d > 0) & (d < phi(x, y)-eps)
        w = R*R*st*(np.pi/nt)*(2*np.pi/npn)                                  # euclidean area element
        hh = h(d)
        # conormal: euclidean inner normal n = (-st.., -ct); area element of T in g: |cof| ; <N,d_d>dA = h^2 * n_d * w ;  dA = sqrt(h^4 n_d^2 + h^2 |n_x|^2) w
        nd = -ct; dA = np.sqrt(hh**4*nd**2+hh**2*st**2)*w
        S1 += np.sum((hh**2*nd*w)[inV]); area += np.sum(dA[inV])
        cosN = hh**2*nd*w/dA; exc += np.sum((dA*(1-cosN))[inV]); gradT += np.sum((dA*np.sqrt(np.maximum(0, 1-cosN**2)))[inV])
    F += S1; area += cont
    # volume: Gauss-Legendre in d between max(lower,0) and min(upper,phi)
    gx, gw = np.polynomial.legendre.leggauss(m if m < 16 else 16); lo0 = np.maximum(lower(r2), 0); hi0 = np.minimum(upper(r2), P); L = np.where(ins, np.maximum(hi0-lo0, 0), 0)
    vol = 0.; volH = 0.
    for q, w in zip(gx, gw):
        d = lo0+(q+1)/2*L; vol += np.sum(J(d)*L)*da*w/2; volH += np.sum(H(d)*J(d)*L)*da*w/2
    lhs = F-I1+volH
    good = abs(lhs-extra) < 3e-3 and extra > 0.01 and opp > 1e-3 and cont > 0.01; ok &= good
    print(f'{lab}: contact {cont:.4f}, overlap same normals {extra:.4f}, overlap opposite {opp:.4f}, int<N,dd> {F:.5f}, int_U^phi J {I1:.5f}, int H {volH:.5f}; defect {lhs:.5f} = extra {extra:.5f}  {"ok" if good else "FAIL"}')
    a = area-I1; Hm = max(0., float(np.max(H(np.linspace(0, .95, 400))))); t1 = exc <= a+Hm*vol+3e-3; t2 = gradT <= np.sqrt(2*area*exc)+1e-9
    Z = np.sum((L > 0))*da; Jm = float(np.min(J(np.linspace(0, .95, 400)))); t3 = Z <= area/min(Jm, 1)+3e-3; ok &= bool(t1 and t2 and t3)
    print(f'      excess {exc:.4f} <= |T n V| - int_U^phi J + sup H * vol = {a+Hm*vol:.4f} {t1};  (4.17) {gradT:.4f} <= {np.sqrt(2*area*exc):.4f} {t2};  (4.18) {Z:.4f} <= {area/min(Jm,1):.4f} {t3}')
run(lambda d: 1+0*d, lambda d: 0*d, 'flat          ')
run(lambda d: 1+0.7*d, lambda d: 0.7+0*d, 'h = 1+0.7d    ')
run(lambda d: 1-0.8*d+0.9*d*d, lambda d: -0.8+1.8*d, 'h = 1-.8d+.9d2')
print('ALL OK' if ok else 'SOME FAIL'); sys.exit(0 if ok else 1)
