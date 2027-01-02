#!/bin/sh
# inner region and gluing: 100 slabs in D, single-threaded processes, $2 at a time (default 15); log in $1; status 0 only if all are PROVED
out=$1; j=${2:-15}; n=100; t=$(mktemp -d)
seq $((n-1)) -1 0 | xargs -P $j -I{} sh -c './inner 2 100 1 $(python3 -c "print({}/'$n',({}+1)/'$n')") 0 0.25 > '$t'/{}'
for i in $(seq 0 $((n-1))); do cat $t/$i; done > $out
k=$(grep -c '^PROVED' $out); echo "$k of $n slabs PROVED"; [ $k -eq $n ]
