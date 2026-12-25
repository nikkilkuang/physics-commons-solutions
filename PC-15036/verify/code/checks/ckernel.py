"""Compiles the C kernels of the checks on first use and returns the path.   get('d4dd') -> executable, get('pv_local') -> shared library.
Overrides: environment variables D4DD_BIN, PV_LIB (ready-made files), CC (compiler command, default: 'python -m ziglang cc' if installed, else cc).
d4dd.c uses error-free transformations and must NOT be compiled with -ffast-math."""
import os, sys, subprocess, shutil, importlib.util
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); from formrun import WORK
HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(WORK, exist_ok=True)
def get(name):
    env = {'d4dd': 'D4DD_BIN', 'pv_local': 'PV_LIB'}[name]
    if os.environ.get(env): return os.environ[env]
    src = os.path.join(HERE, name+'.c'); out = os.path.join(WORK, 'bin', name+('.so' if name == 'pv_local' else '')); os.makedirs(os.path.dirname(out), exist_ok=True)
    if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src): return out
    if os.environ.get('CC'): cc, arch = os.environ['CC'].split(), '-march=native'
    elif importlib.util.find_spec('ziglang'): cc, arch = [sys.executable, '-m', 'ziglang', 'cc'], '-mcpu=native'
    else: cc, arch = [next(c for c in ('cc', 'gcc', 'clang') if shutil.which(c))], '-march=native'
    tmp = out+'.%d' % os.getpid(); fl = ['-O3', arch, '-w']+(['-shared', '-fPIC', '-ffast-math'] if name == 'pv_local' else [])
    subprocess.run(cc+fl+['-o', tmp, src, '-lm'], check=True); os.replace(tmp, out); return out
if __name__ == '__main__': print(get('d4dd'), get('pv_local'))
