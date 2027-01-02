"""Rebuild the nine comparison executables elsewhere and test their numerical platform."""
from hashlib import file_digest
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import re
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / '.build'
DATA = ROOT / 'solution/data'
PIVOT = DATA / 'pivot_charts'
MARKED = DATA / 'marked_tree'
COMPILER = BUILD / 'compiler/ziglang/zig'


def read(f):return json.loads(f.read_text())


def digest(path):
    with path.open('rb') as f:return file_digest(f,'sha256').hexdigest()


def compile_and_compare(src, flags, original, target, expected):
    assert '-UNDEBUG' in flags and '-ffp-contract=off' in flags and '-ffast-math' not in flags
    assert digest(original)==expected
    subprocess.run([COMPILER,'c++',*flags,src,'-o',target],cwd=ROOT,check=True)
    h=digest(target); assert h==expected,(src,original,h,expected)
    print(target.name,h,flush=True)
    return h


def main():
    compiler_version=subprocess.check_output([COMPILER,'version'],text=True).strip()
    reflection=read(PIVOT/'ten_replay_build.json');assert compiler_version==reflection['compiler_version']
    checked={}
    with TemporaryDirectory(dir=BUILD,prefix='comparison-independent-') as work:
        work=Path(work)
        for exe,v in reflection['executables'].items():
            flags=v['flags'];src=ROOT/v['source'];pre=work/'unit.ii'
            subprocess.run([COMPILER,'c++',*flags,src,'-E','-P','-o',pre],cwd=ROOT,check=True)
            assert digest(pre)==v['preprocessed_sha256']
            checked[exe]=dict(binary=compile_and_compare(src,flags,BUILD/'pivot_replay_pinned'/exe,work/exe,v['executable_sha256']),
                              translation_unit=digest(pre))
        for tag in ('first','vertices','pooled','shifted','convex7'):
            m=read(MARKED/'builds'/f'{tag}.json');pack=MARKED/'builds'/f'{tag}.tar.gz'
            assert m['compiler']==compiler_version and digest(pack)==m['archive_sha256']
            srcdir=BUILD/'marked_replay'/tag
            with tarfile.open(pack) as ar:
                assert set(ar.getnames())==set(m['files'])
                local=set()
                for f,h in m['files'].items():
                    assert Path(f).name==f and file_digest(ar.extractfile(f),'sha256').hexdigest()==h==digest(srcdir/f)
                    local.update(re.findall(r'^#include\s+"([^"\n]+)"',(srcdir/f).read_text(),re.M))
                assert local<=set(m['files'])
            rb=read(srcdir/'build.json');assert rb['archive']==digest(pack)
            src=srcdir/m.get('entry','pivot_marked_tree.cpp');pre=work/'unit.ii'
            subprocess.run([COMPILER,'c++',*m['flags'],src,'-E','-P','-o',pre],cwd=ROOT,check=True)
            checked[tag]=dict(binary=compile_and_compare(src,m['flags'],srcdir/'tree',work/tag,rb['executable']),
                              archive=digest(pack),files=len(m['files']),translation_unit=digest(pre))
        program=work/'format.cpp'
        program.write_text('''#include <cassert>
#include <cfenv>
#include <cfloat>
#include <cstdint>
#include <cstring>
#include <limits>
#if defined(__FAST_MATH__) || defined(NDEBUG)
#error invalid proof compilation mode
#endif
int main(){
static_assert(sizeof(double)==8 && FLT_RADIX==2 && DBL_MANT_DIG==53 && FLT_EVAL_METHOD==0);
static_assert(std::numeric_limits<double>::is_iec559);
assert(std::fegetround()==FE_TONEAREST);
volatile double a=0x1p-1022,b=0.5,c=0x1p-1074,d=2.0;
assert(a*b==0x1p-1023 && c*d==0x1p-1073);
volatile double u=1.0,v=0x1p-53,w=0x1.8p-52;
assert(u+v==1.0 && u+w==0x1.0000000000002p0);
std::uint32_t e=0x01020304;unsigned char x[4];std::memcpy(x,&e,4);assert(x[0]==4);
}''')
        for label,flags in [('fixed',reflection['executables']['batch_vertices']['flags']),('marked',m['flags'])]:
            target=work/f'format_{label}'
            subprocess.run([COMPILER,'c++',*flags,program,'-o',target],cwd=ROOT,check=True)
            subprocess.run([target],check=True)
    out=dict(compiler_version=compiler_version,compiler_sha256=digest(COMPILER),executables=checked,
             platform=['binary64','round to nearest, ties to even','gradual underflow','FLT_EVAL_METHOD=0','little endian'])
    (MARKED/'comparison_build_audit.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
