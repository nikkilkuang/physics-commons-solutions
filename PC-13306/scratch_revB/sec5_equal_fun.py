import mpmath as mp
def sym(k, al):
    a = -mp.sqrt(mp.pi)*mp.gamma(al-mp.mpf(1)/2)/mp.gamma(al)
    return a, 2*mp.gamma(1-2*al)*mp.sin(mp.pi*al)*k**(2*al-1), 2*mp.sqrt(mp.pi)/mp.gamma(al)*(k/2)**(al-mp.mpf(1)/2)*mp.besselk(mp.mpf(1)/2-al, k)
