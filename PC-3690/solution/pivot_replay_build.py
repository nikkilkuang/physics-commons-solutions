"""Identify the exact translation units and executables used in the reflection-chart replay."""
import hashlib
import json
import subprocess
from tempfile import TemporaryDirectory

from replay_pivot_coverage import FLAGS, OUT, ROOT

TARGET=ROOT/'.build'/'pivot_replay_pinned'
EXES=('batch_v2','batch_resume','batch_rational','batch_vertices')


def binary(path):
    with path.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()


def identify(build=False):
    compiler=ROOT/'.build'/'compiler'/'ziglang'/'zig'
    result={'compiler_version':subprocess.check_output([compiler,'version'],text=True).strip(),
            'executables':{}}
    TARGET.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=TARGET) as tmp:
        from pathlib import Path
        source=ROOT/'solution'/'pivot_batch.cpp'
        for exe in EXES:
            flags=['-std=c++17','-O3','-UNDEBUG','-ffp-contract=off','-DPIVOT_CERTIFY',*['-D'+f for f in FLAGS[exe]]]
            cmd=[str(compiler),'c++',*flags,str(source)]
            if build:subprocess.run([*cmd,'-o',str(TARGET/exe)],check=True)
            pp=Path(tmp)/(exe+'.ii')
            subprocess.run([*cmd,'-E','-P','-o',str(pp)],check=True)
            result['executables'][exe]=dict(flags=flags,source=str(source.relative_to(ROOT)),
                preprocessed_sha256=binary(pp),executable_sha256=binary(TARGET/exe))
    manifest=OUT/'ten_replay_build.json'
    if build:manifest.write_text(json.dumps(result,indent=2)+'\n')
    else:assert json.loads(manifest.read_text())==result
    return result
