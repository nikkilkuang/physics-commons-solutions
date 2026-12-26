"""Independent multiprecision point integrations of the two physical radii at the small-pole cutoff.

Work in proper distance z using U=z a'/a, V=z b'/b, W=z²/a², K=z²/b².
The centers satisfy dU+2V=0. Midpoints are taken after steps, so this is a
refinement check. The rigorous uniform enclosures are in dimension_certificate.
"""
from flint import arb, ctx


def product_coefficient(left, right, order, endpoints=True):
    first, stop = (0, order + 1) if endpoints else (1, order)
    return sum((left[j] * right[order - j] for j in range(first, stop)), arb(0))


def pole_series(d, p, radius, order):
    """Evaluate the regular expansion in r=(z/p)^2."""
    lam = (d + 2) * p**2
    v1 = (1 - lam) / (d + 1)
    u1 = -(lam + 2 * v1) / (3 * d)
    u, v, w, k = [arb(1), u1], [arb(0), v1], [arb(1), -u1], [arb(0), arb(1)]
    for j in range(2, order + 1):
        def product(left, right):
            return product_coefficient(left, right, j, endpoints=False)
        uv = product(u, v)
        kj = -2 * product(v, k) / (2 * j - 2)
        vj = (kj - d * uv - 2 * product(v, v)) / (2 * j + d - 1)
        nw = -2 * product(u, w)
        uj = (-2 * vj + (d - 1) * nw / (2 * j) - d * product(u, u) - 2 * uv
              ) / (2 * j + 2 * d - 1 + arb(d - 1) / j)
        wj = (-2 * uj + nw) / (2 * j)
        for series, entry in zip((u, v, w, k), (uj, vj, wj, kj)):
            series.append(entry)
    return tuple(evaluate(poly, radius**2) for poly in (u, v, w, k))


def evaluate(poly, increment):
    result = poly[-1]
    for value in reversed(poly[:-1]):
        result = value + increment * result
    return result.mid()


def taylor(d, z, state, order):
    """Power series in (z_new-z)/z for the polynomial proper-distance equations."""
    u, v, w, k = ([s] for s in state)
    lam = (d + 2) * z**2
    for j in range(order):
        def product(left, right):
            return product_coefficient(left, right, j)
        uv = product(u, v)
        lc = lam if j in (0, 2) else 2 * lam if j == 1 else arb(0)
        # z d/dz = (1+t) d/dt, with t=(z_new-z)/z.
        uj = (1-j)*u[j] + (d-1)*w[j] - d*product(u, u) - 2*uv - lc
        vj = (1-j)*v[j] + k[j] - d*uv - 2*product(v, v) - lc
        wj = (2-j)*w[j] - 2*product(u, w)
        kj = (2-j)*k[j] - 2*product(v, k)
        for series, entry in zip((u, v, w, k), (uj, vj, wj, kj)):
            series.append((entry / (j + 1)).mid())
    return u, v, w, k


def center(d, p, step_den, order):
    radius = arb(1) / 32
    z = p * radius
    state = pole_series(d, p, radius, order)
    step = arb(1) / step_den
    for _ in range(3000):
        data = taylor(d, z, state, order)
        end = tuple(evaluate(poly, step) for poly in data)
        if d * end[0] + 2 * end[1] < 0:
            lo, hi = arb(0), step
            for _ in range(ctx.prec - 15):
                t = ((lo + hi) / 2).mid()
                val = d * evaluate(data[0], t) + 2 * evaluate(data[1], t)
                if val.mid() > 0:
                    lo = t
                else:
                    hi = t
            local = (lo + hi) / 2
            z *= 1 + local
            u, v, w, k = (evaluate(poly, local) for poly in data)
            break
        z = (z * (1 + step)).mid()
        state = end
    else:
        raise ValueError("no center reached")

    ratio = k / ((d - 1) * w)
    kap = arb(2) / d
    x = (ratio - 1) / (1 + kap * ratio)
    y = arb(d) / (d + 2) * (u - v) / z
    return x.mid(), y.mid()


def energy(d, x, y):
    kap = arb(2) / d
    return (-arb(2) / (d+2) * x.log1p() - arb(d) / (d+2) * (-kap*x).log1p()
            - (-kap*y**2 / (d+1)).log1p())


def sign_data(d, p, step_den, order):
    x, y = center(d, p, step_den, order)
    return y, (energy(d, x, y) - energy(d, arb(1)/(d+1), arb(0))).mid()


def logarithmic_slopes(d, p, delta, step_den, order):
    x, y = center(d, p, step_den, order)
    xp, yp = center(d, p*delta.exp(), step_den, order)
    xm, ym = center(d, p*(-delta).exp(), step_den, order)
    size = x*x + y*y
    eprime = (energy(d, xp, yp) - energy(d, xm, ym)) / (2*delta)
    angular = (x*(yp-ym) - y*(xp-xm)) / (2*delta*size)
    return (d*eprime/(2*size)).mid(), angular.mid()


def main():
    ctx.prec = 240
    p0 = arb(1) / 3
    cut = arb(2)**-18
    parameters = [("cut/2", cut/2), ("cut", cut), ("2*cut", 2*cut),
                  ("p0-2^-40", p0-arb(2)**-40), ("p0", p0),
                  ("p0+2^-40", p0+arb(2)**-40)]
    for label, p in parameters:
        c1 = sign_data(7, p, 8, 48)
        c2 = sign_data(7, p, 12, 60)
        assert all(abs(a - b) < arb("1e-33") for a, b in zip(c1, c2)), (p, c1, c2)
        if label == "p0":
            assert max(abs(q) for q in c2) < arb("1e-50")
        else:
            sign = 1 if p > p0 else -1
            assert all(sign*q > 0 for q in c2)
        print(label, "y =", c2[0].str(17, radius=False), "J-Jproduct =", c2[1].str(17, radius=False), flush=True)

    for label, p in [("cut", cut), ("cut/2", cut/2)]:
        # The smaller increment and finer integrations test sensitivity to
        # both finite-difference and proper-distance Taylor truncation.
        coarse = logarithmic_slopes(6, p, arb(2)**-15, 8, 52)
        fine = logarithmic_slopes(6, p, arb(2)**-20, 12, 64)
        assert all(abs(a-b) < arb("2e-6") for a, b in zip(coarse, fine))
        assert min(fine) > arb(1)/16
        print("d=6", label, "normalized energy and angle slopes =",
              *(a.str(14, radius=False) for a in fine), flush=True)

        coarse = sign_data(16, p, 16, 56)
        fine = sign_data(16, p, 24, 68)
        assert all(abs(a-b) < arb("1e-36") for a, b in zip(coarse, fine))
        assert max(fine) < 0
        print("d=16", label, "y and J-Jproduct =",
              *(a.str(17, radius=False) for a in fine), flush=True)


if __name__ == "__main__":
    main()
