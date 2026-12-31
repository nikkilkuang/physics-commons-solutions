#!/bin/bash
A=0.16666666666666666; N=num
cmpf(){ d=$(diff <(command grep -a -v -E 'wall|^real|^user|^sys|^$' $N/$1 | sed 's/threads=[0-9]*//') <(command grep -a -v -E 'wall|^$' o_$1 | sed 's/threads=[0-9]*//') | command grep -a -c '^[<>]'); echo "$1: differing lines $d"; }
tp(){ o=$1; shift; timeout 170 python3 two_patches.py "$@" > o_$o 2>&1; cmpf $o; }
tp out_tp_a16_11_1e-5_dt01.txt $A 1 1 1e-5 0.1 6 7 1 0.1
timeout 170 python3 pairing_nonlinear.py $A 1 1 1e-6 0.1 8 7 0.5 0.2 nobase > o_out_pairing_c.txt 2>&1; cmpf out_pairing_c.txt
timeout 290 python3 two_patches.py 0.1 1 1 1e-6 0.1 8 7 0.5 > o_out_tp_a10_11_1e-6_ref05.txt 2>&1; cmpf out_tp_a10_11_1e-6_ref05.txt
echo done; date -u
