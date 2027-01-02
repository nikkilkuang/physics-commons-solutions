"""exact J (coarse/fine) and admission margins (JAX replica of check.py) for archive members"""
import os, sys, json
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, jax, jax.numpy as jnp
jax.config.update('jax_compilation_cache_dir', '/workspace/jax_cache')
import coilbase as cb, geom_exact as ge
Rc, Rf = cb.Resolution(False), cb.Resolution(True)
_f = jax.jit(lambda c, u: (Rc.J(c, u), Rf.J(c, u), ge.margins(ge.geometry(c))))
def evaluate(c, cur):
    a, b, m = _f(jnp.asarray(c), jnp.asarray(cur))
    return float(a), float(b), {k: float(v) for k, v in m.items()}
if __name__ == '__main__':
    arch = json.load(open(sys.argv[1] + '/archive.json'))
    for a in arch[:int(sys.argv[2])]:
        x = np.array(a['x']); c = x[:396].reshape(4, 3, 33); cur = np.concatenate([[1], x[396:]])
        jc, jf, m = evaluate(c, cur)
        print('%.3f J %.4e Jc %.4e Jf %.4e' % (a['F'], a['J'], jc, jf), ' '.join('%s=%.3g' % kv for kv in m.items()))
