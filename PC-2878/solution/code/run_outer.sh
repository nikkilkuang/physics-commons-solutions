#!/bin/sh
# outer region: 40 slabs in D, single-threaded processes, $2 at a time (default 15); log in $1; status 0 only if all are PROVED
out=$1; j=${2:-15}; n=40; t=$(mktemp -d)
seq 0 $((n-1)) | xargs -P $j -I{} sh -c './outer 4 16 1 90 $(python3 -c "print({}/'$n',({}+1)/'$n')") 0 0.25 > '$t'/{}'
for i in $(seq 0 $((n-1))); do cat $t/$i; done > $out
k=$(grep -c '^PROVED' $out); echo "$k of $n slabs PROVED"; [ $k -eq $n ]
