"""Re-evaluate marked rank-four Poisson witnesses in physical, unscaled kernels."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction
from functools import lru_cache
import json
from math import ceil, comb
from pathlib import Path
from time import perf_counter

from flint import arb, arb_poly, ctx

from ambient import bounds
from check_polar_survey import angular_ranges, gamma_value, kernel_data, matrix
from polar_proof import Proof
from quotient_heat import OUT

PI = arb.pi


def num(x):
    f = Fraction(str(x))
    return arb(f.numerator) / f.denominator


def magnitude(p, x):
    return sum((abs(c)*x**j for j, c in enumerate(p)), arb(0))


def range_poly(p, x):
    m = x.mid()
    c = p(arb_poly([m, abs(x-m).upper()]))
    return c[0] + arb(0, sum((abs(t) for t in list(c)[1:]), arb(0)).upper())


def mu(n):
    divisors = [k for k in range(2, n+1) if n % k == 0 and all(k % j for j in range(2, k))]
    return 0 if any(n % (p*p) == 0 for p in divisors) else (-1)**len(divisors)


def enum_count(s, x, proof, section):
    p = 1+s//2
    t = x/(p*PI())
    def pairs(r, dim):
        k = int((2*r).upper().floor().unique_fmpz())+1
        return min(arb((k**dim-1)//2), ((1+2*r)**dim-1)/2).upper()
    if p == 1:
        return pairs((t/proof.flo[s]).sqrt(), 4 if section else 5)
    a = proof.ar[s%2]
    if section:
        v = t/a
        return sum((sum(k for k in range(1, j+1) if j%k == 0)*pairs(v/j, 4)
                    for j in range(1, int(v.upper().floor().unique_fmpz())+1)), arb(0))
    d = (2*t/arb(3).sqrt()).sqrt()/proof.flo[s%2].sqrt()
    return sum((pairs(d/j, 5)*j*pairs(t/(j*a), 4)
                for j in range(1, int(d.upper().floor().unique_fmpz())+1)), arb(0))


def physical(r, plane, x):
    """Value at an endpoint, directly in terms of the upper incomplete gamma."""
    w = arb(x)
    total = (-w).exp()*r.p(w)
    for k, c in r.k.items():
        total += c*w.gamma_upper(arb(k))/(w**arb(k))
    return total*2*PI()/w if plane else total


def base_second(r, plane, l, h):
    a, b = arb(l), arb(h)
    x = a.union(b)
    f = r.p
    d = f.derivative()-f
    e = d.derivative()-d
    if plane:
        # Apply two derivatives to exp(-x) P(x)/x.
        y = range_poly(e, x)-2*range_poly(d, x)/x + 2*range_poly(f, x)/x**2
        for k, c in r.k.items():
            y += c*(gamma_range(k+2, l, h)+2*gamma_range(k+1, l, h)/x+2*gamma_range(k, l, h)/x**2)
        return (2*PI()*(-a).exp()*max(arb(0), y.upper())/a).upper()
    y = range_poly(e, x)
    for k, c in r.k.items():
        y += c*gamma_range(k+2, l, h)
    return ((-a).exp()*max(arb(0), y.upper())).upper()


@lru_cache(65536)
def gamma_range(k, l, h):
    return gamma_value(k, l).union(gamma_value(k, h))


class Replay:
    def __init__(self, w):
        self.spec = s = w['parameters']
        assert not s.get('fibres') and s['section'] >= 0
        steps = s['section']+1
        n = len(s['scales'])*steps
        c = w['coefficients']
        self.b = b = Proof(dict(obj=s['objective'], orientation=s['orientation'], lo=s['lo'], hi=s['hi'],
                                other=s['other'], degree=s['heat'], order=s['order'], mixed=s['mixed'],
                                coeff=c[:-n],ceiling=s.get('local_ceiling',False),local_energy=s.get('local_energy',-1)))
        local=s.get('local_ceiling',False)
        b.ar = [max(arb(1) if local else arb(151)/128, v) for v in b.ar]
        limits=(Fraction(9,8),Fraction(91,64)) if local else (Fraction(39,32),Fraction(7,5))
        assert b.N == 3 and limits[0] <= Fraction(str(s['lo'])) <= Fraction(str(s['hi'])) <= limits[1]
        self.offset = arb(0)
        self.relative = arb(0)
        self.scale = []
        for i, raw in enumerate(s['scales']):
            t = num(raw)
            assert 1 <= t <= 2
            V, W = arb_poly([]), arb_poly([])
            for j in range(steps):
                # P_{j,2}(x) = sum binom(j,h)(-2x)^h/(h+1)!.
                f = arb(1)
                co = []
                for h in range(j+1):
                    if h: f *= arb(-2)/(h+1)
                    co.append(comb(j,h)*f)
                coeff = num(c[-n+i*steps+j])
                V += coeff*arb_poly(co)
                W += (-1)**j*coeff*arb_poly(co)
                self.offset -= coeff/2
                self.relative += (-1)**j*coeff/(2*t*t)
            self.scale.append((t, V, W))
        self.special = {1-b.o: b.residual[1-b.o][0],
                        2+b.o: b.combination(2+b.o, [arb(1)]*(b.S+1))}
        self.tail_index = 7
        self.mob = [(j, mu(j)*j) for j in range(1, self.tail_index) if mu(j)]
        self.evaluation = {}
        self.derivatives = {}
        for _, v, w in self.scale:
            for p in (v, w):
                d = p.derivative()-p
                self.derivatives[id(p)] = (d, d.derivative()-d)

    def sec_value(self, s, x0, q0):
        key = (s, x0, q0)
        if key in self.evaluation: return self.evaluation[key]
        plane = s >= 2
        x, q = arb(x0), arb(q0)
        value = physical(self.special[s], plane, x0)
        for t, v, w in self.scale:
            if not plane:
                y = t*x
                value -= (-y).exp()*v(y)
                continue
            for d, a in self.mob:
                y = d*d*x*x/(4*PI()*t*q)
                value += a*(-y).exp()*w(y)/(t*t*q.sqrt())
        self.evaluation[key] = value
        return value

    @lru_cache(16384)
    def ordinary_data(self, s, l, h):
        return kernel_data(self.b.residual[s], l, h)

    def ordinary(self, s, l, h, parts):
        b = self.b
        E, P, C, M = self.ordinary_data(s, l, h)
        domains = angular_ranges(b, s, l, h)
        if s in self.special:
            # Orthogonal vectors or planes containing the marked shortest line.
            special = domains.pop(0)
            assert special[0] == (1. if s>=2 else 0.)
        corr = (arb(h)-arb(l))**2/8
        result = arb(0)
        for a, z in domains:
            edges = [a+(z-a)*i/parts for i in range(parts)]+[z] if a<z else [a,z]
            for left, right in zip(edges, edges[1:]):
                B = matrix(left, right, b.S)
                es, ps, cs = B*E, B*P, B*C
                for i in range(B.nrows()):
                    # Only an upper bound on the second derivative is needed.
                    curv = ps[i,0]+sum((abs(ps[i,j]) for j in range(1,ps.ncols())),arb(0))
                    curv += sum((max(arb(0),cs[i,j].upper())*v for j,v in enumerate(M)),arb(0))
                    low = min(es[i,0].lower(),es[i,1].lower())-max(arb(0),curv.upper())*corr
                    result = min(result, low.lower())
        weight = (-arb(l)).exp()*(2*PI()/arb(l) if s>=2 else 1)
        return max(arb(0), (-result*weight).upper())

    def omitted(self, t, p, low, high, start):
        n = max(0, p.degree())
        frac = (1+arb(1)/start)**(2*n+1)*(-low*(2*start+1)).exp()
        assert frac < 1
        return (arb(start)*magnitude(p,high*start**2)*(-low*start**2).exp()/
                ((1-frac)*t**2*self.b.qL.sqrt())).upper()

    def distinguished(self, s, l, h, qa, qb):
        plane = s>=2
        x, q = arb(l).union(arb(h)), arb(qa).union(arb(qb))
        sx = base_second(self.special[s], plane, l, h)
        sq, rem = arb(0), arb(0)
        for t, v, w in self.scale:
            if not plane:
                y = t*x
                d,e = self.derivatives[id(v)]
                sx += (-t*t*(-y).exp()*range_poly(e,y)).upper()
                continue
            beta = x*x/(4*PI()*t*q)
            rem += self.omitted(t, w, beta.lower(), beta.upper(), self.tail_index)
            d1,d2 = self.derivatives[id(w)]
            for d, a in self.mob:
                y = d*d*beta
                k = a*(-y).exp()/(t*t*q.sqrt())
                v0 = range_poly(w,y)
                v1, v2 = y*range_poly(d1,y), y*y*range_poly(d2,y)
                sx += (k*(2*v1+4*v2)/x**2).upper()
                sq += (k*(3*v0/4+3*v1+v2)/q**2).upper()
        lower = min(self.sec_value(s,xx,qq).lower() for xx in (l,h) for qq in set((qa,qb)))
        loss = (max(arb(0),sx.upper())*(arb(h)-arb(l))**2 +
                max(arb(0),sq.upper())*(arb(qb)-arb(qa))**2)/8 + rem
        return max(arb(0), (loss-lower).upper())

    def population(self, s, radius, section):
        return enum_count(s, radius, self.b, section)

    def finite(self, s, T, section, tol, depth):
        b = self.b
        floor = b.flo[s] if s<2 else b.ar[s%2]
        start = bounds(PI()*(1+s//2)*floor)[0]
        count = ceil((T-start)/.747)
        xs = [start+(T-start)*j/count for j in range(count)]+[float(T)]
        q0, q1 = ((bounds(b.qL)[0],bounds(b.qH)[1]) if section and s>=2 else (1.,1.))
        stack = [(l,h,q0,q1,0) for l,h in zip(xs,xs[1:])]
        bins = []
        while stack:
            l,h,qa,qb,k = stack.pop()
            N = self.population(s,arb(h),section)
            if section:
                w = self.distinguished(s,l,h,qa,qb)
            else:
                w = self.ordinary(s,l,h,1)
                if w*N>tol: w = self.ordinary(s,l,h,4)
            if k>=depth or w*N<=tol:
                bins.append((h,w.upper()))
                continue
            if section and s>=2 and (qb-qa)*h > 2.5*(h-l)*qa:
                m=(qa+qb)/2
                stack.extend([(l,h,qa,m,k+1),(l,h,m,qb,k+1)])
            else:
                m=(l+h)/2
                stack.extend([(l,m,qa,qb,k+1),(m,h,qa,qb,k+1)])
        # Integrate N({delta > y}) against dy, grouping equal bounds.
        payments = [(v,h) for h,v in bins if v>0]
        # Merge cells at a common outward-rounded per-charge loss.
        bins_by_value = {}
        for v,h in payments:
            upper = bounds(v)[1]
            bins_by_value[upper] = max(h,bins_by_value.get(upper,0.))
        levels=sorted(bins_by_value,reverse=True)
        total = arb(0)
        radius = 0.
        for v,nxt in zip(levels,levels[1:]+[0.]):
            radius=max(radius,bins_by_value[v])
            total+=(arb(v)-arb(nxt))*self.population(s,arb(radius),section)
        self.evaluation.clear()
        return dict(cells=len(bins),adverse=len(payments),mass=bounds(total)[1] if levels else 0.)

    def tail(self,s,T):
        # A deliberately coarse all-sublattice count for each unit radial bin.
        z=arb(T+1)
        def count(x):
            u=x/(PI()*(1+s//2))
            if s<2:return (1+2*u.sqrt())**5
            return (1+4*u.sqrt())**5*(1+3*u+2*u.sqrt())**5
        n=0;w=arb(0)
        for row in self.b.residual[s]:
            n=max(n,row.p.degree())
            w+=magnitude(row.p,z)+sum((abs(c)*gamma_value(k,T) for k,c in row.k.items()),arb(0))
        # 2 pi/x < 1 on this tail.
        ratio=(-arb(1)).exp()*(1+1/z)**(10+n)
        assert ratio<1
        val=count(z)*(-arb(T)).exp()*w/(1-ratio)
        if s in self.special:
            for t,v,w in self.scale:
                if s<2:
                    ratio=(-t).exp()*(1+1/z)**(10+max(0,v.degree()))
                    assert ratio<1
                    val+=count(z)*(-t*T).exp()*magnitude(v,t*z)/(1-ratio)
                else:
                    a=1/(4*PI()*t*self.b.qH)
                    high=z*z/(4*PI()*t*self.b.qL)
                    v0=self.omitted(t,w,a*T**2,high,1)
                    ratio=(-a*(2*T+1)).exp()*(1+1/z)**(10+2*max(0,w.degree()))
                    assert ratio<1
                    val+=count(z)*v0/(1-ratio)
        return val.upper()

    def marked(self, target):
        b = self.b
        r = b.combination(b.o, [arb(1)]*(b.S+1))
        stack=[(bounds(b.qL)[0],bounds(b.qH)[1],0)];least=1e90;count=0
        while stack:
            l,h,k=stack.pop()
            q=arb(l).union(arb(h))
            value=b.constant+self.offset+self.relative/q.sqrt()
            for n in range(1,b.N+1):
                x=PI()*q*n*n
                lo,hi=bounds(x)
                row=range_poly(r.p,x)
                for j,c in r.k.items():row+=c*gamma_range(j,lo,hi)
                value+=(-x).exp()*row
            if value>target:
                least=min(least,bounds(value)[0]);count+=1;continue
            if k>=27:raise ArithmeticError(('mark',l,h,bounds(value),bounds(target)))
            m=(l+h)/2;stack.extend([(l,m,k+1),(m,h,k+1)])
        return least,count

    def run(self, goal, tol, depth, verbose):
        b=self.b;total=arb(0);records=[]
        for s in range(4):
            for T in (87,109,131,157,191,239):
                tail=self.tail(s,T)
                if tail < num('.00000001'):break
            else:raise ArithmeticError(('tail',s))
            total+=tail
            row=dict(slot=s,T=T,tail=bounds(tail)[1])
            for special in ([False,True] if s in self.special else [False]):
                z=self.finite(s,T,special,num(tol),depth)
                row['section' if special else 'ordinary']=z
                total+=arb(z['mass'])
                if verbose: print(s,special,z,flush=True)
            records.append(row)
        lower,parts=self.marked(num(goal)+total)
        end=bounds(arb(lower)-total)[0]
        assert arb(end)>num(goal)
        return dict(lower=end,parts=parts,loss=bounds(total)[1],slots=records)


def case(task):
    file,goal,tol,depth,verbose=task
    ctx.prec=184
    z=json.loads(file.read_text())
    if not z.get('verified'):return file.name,'no primary'
    goal=z['certificate']['goal'] if goal is None else goal
    dest=OUT/'audit'/file.name
    if dest.exists():
        stored=json.loads(dest.read_text())
        if stored.get('goal')==goal and stored.get('witness')==z['witness']['coefficients']:
            return file.name,stored['lower'],'saved'
    start=perf_counter();machine=Replay(z['witness'])
    try:result=machine.run(goal,tol,depth,verbose)
    except ArithmeticError as err:return file.name,'open',str(err)
    result.update(goal=goal,seconds=perf_counter()-start,witness=z['witness']['coefficients'],
                  parameters=z['witness']['parameters'],tolerance=tol,depth=depth)
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps(result,separators=(',',':'))+'\n')
    return file.name,result['lower'],round(result['seconds'],3)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('files',type=Path,nargs='*');p.add_argument('--goal',type=float)
    p.add_argument('--tolerance',type=float,default=.00004);p.add_argument('--depth',type=int,default=13)
    p.add_argument('--jobs',type=int,default=1);p.add_argument('--verbose',action='store_true')
    a=p.parse_args()
    paths=a.files or sorted((OUT/'cover').glob('*.json'))
    with ProcessPoolExecutor(a.jobs) as ex:
        for f in as_completed([ex.submit(case,(t,a.goal,a.tolerance,a.depth,a.verbose)) for t in paths]):
            print('replay',*f.result(),flush=True)
