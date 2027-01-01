#!/bin/bash
# compiles the C kernels.  CC may be any C11 compiler with pthreads; "python3 -m ziglang cc" (pip install ziglang) was used.
cd "$(dirname "$0")"; CC=${CC:-$(command -v cc || echo "python3 -m ziglang cc")}
$CC -O3 -march=native -ffast-math -shared -fPIC -o libtm.so tm.c -lpthread -lm
$CC -O3 -march=native -ffast-math -shared -fPIC -o libtmd.so tmd.c -lpthread -lm
cd hpt; for n in ${ORDERS:-2 3 4}; do python3 gen_cd.py $n && $CC -O2 -march=native -ffast-math -shared -fPIC -o libpmcd$n.so pmcd$n.c -lm; done
ls -la ../*.so *.so
