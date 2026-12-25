"""helper: run FORM on generated source and return printed output"""
import subprocess, os, re, tempfile, shutil
FORM = os.environ.get('FORMBIN') or shutil.which('form') or '/workspace/tools/form_dl/form-5.0.2-x86_64-linux/form'
TFORM = os.path.join(os.path.dirname(FORM), 'tform')     # only used if threads > 0 (never by the scripts of this repository)
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.environ.get('LOVEWORK') or os.path.join(tempfile.gettempdir(), 'lovework')
def run(src, name, threads=0, timeout=3000):
    if not os.path.exists(FORM): raise RuntimeError('FORM not found: put `form` into the PATH or its location into the environment variable FORMBIN')
    os.makedirs(WORK, exist_ok=True)
    tmp = os.path.join(WORK, 'tmp_' + name); os.makedirs(tmp, exist_ok=True)
    f = os.path.join(WORK, name + '.frm'); open(f, 'w').write(src)
    cmd = [TFORM, '-w%d' % threads] if threads else [FORM]
    p = subprocess.run(cmd + ['-q', '-t', tmp, '-I', HERE + '/form', f], capture_output=True, text=True, timeout=timeout, cwd=WORK)
    if p.returncode: raise RuntimeError('FORM failed\n' + p.stdout[-3000:] + p.stderr[-2000:])
    return re.sub(r'\\\s*\n\s*', '', p.stdout)   # FORM continues long numbers with a backslash
def exprs(out):
    """parse 'name = ... ;' blocks"""
    res = {}
    for m in re.finditer(r'(\w+)\s*=\s*(.*?);', out, re.S):
        res[m.group(1)] = re.sub(r'\s+', '', m.group(2))
    return res
