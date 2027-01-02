"""Class-complete staged search, version 12: evo9 with one league for each combination of coil types; founders of a league are random starts of exactly this combination (code/classgen.py), given in the config as
family '@1,1 0,2 0,1 0,0'.  A design counts only as long as it stays in the combination of its league (cfg 'fine').  Leagues whose founders practically never stay in their combination are closed.
usage: CUDA_VISIBLE_DEVICES=g python evo12.py OUT SEED HOURS CONFIG.json"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evo9, gen, classgen
from evo9 import *
_rs = gen.random_start


def random_start(rng, fam, p):
    if fam[0] != '@': return _rs(rng, fam, p)
    while True:
        r = classgen.class_start(rng, fam[1:], p)
        if r is not None: return r


gen.random_start = random_start


class Classes(Staged):
    def choose(self):
        ns, nx = self.st.setdefault('nfs', {}), self.cfg.get('nclose', 1500); full = self.share
        self.share = {l: s for l, s in full.items() if ns.get(l, 0) < nx or len(self.st['f0'].get(l, [])) >= 12 + 0.004 * ns.get(l, 0)} or full
        r = super().choose(); self.share = full; return r

    def new_start(self):
        x, m, i = super().new_start()
        if m.get('op') == 'random' and 'lg' in m: n = self.st.setdefault('nfs', {}); n[m['lg']] = n.get(m['lg'], 0) + 1
        return x, m, i

    def top(self, n=7):
        L = super().top(n); i = L.index('rungs') + 1; j = L.index('restoring'); R = L[i:j]; b = {}
        for r in R: lg = r.split(':')[0][:-1]; b[lg] = min(b.get(lg, 0), float(r.split(' F ')[1].split('/')[0]))
        keep = set(sorted(b, key=b.get)[:24]); ns = self.st.get('nfs', {})
        return L[:i] + [r for r in R if r.split(':')[0][:-1] in keep] + ['leagues with clans', len(b), 'closed', sum(v >= self.cfg.get('nclose', 1500) and len(self.st['f0'].get(l, [])) < 12 + 0.004 * v for l, v in ns.items())] + L[j:]


def main():
    evo6.Bandit = Classes; evo6.main()


if __name__ == '__main__': main()
