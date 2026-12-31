#!/bin/bash
A=0.16666666666666666; N=num
cmpf(){ d=$(diff <(command grep -a -v -E 'wall|^real|^user|^sys|^$' $N/$1 | sed 's/threads=[0-9]*//') <(command grep -a -v -E 'wall|^$' o_$1 | sed 's/threads=[0-9]*//') | command grep -a -c '^[<>]'); echo "$1: differing lines $d"; }
tp(){ o=$1; shift; timeout 170 python3 two_patches.py "$@" > o_$o 2>&1; cmpf $o; }
tp out_tp_a16_11_1e-2.txt $A 1 1 1e-2 0.1 12 6
tp out_tp_a16_11_1e-3.txt $A 1 1 1e-3 0.1 12 6
tp out_tp_a16_11_1e-3_ref2.txt $A 1 1 1e-3 0.1 12 6 2 0.1
tp out_tp_a16_11_1e-4.txt $A 1 1 1e-4 0.1 12 6
tp out_tp_a16_11_1e-5.txt $A 1 1 1e-5 0.1 12 6
tp out_tp_a16_12_1e-4.txt $A 1 2 1e-4 0.1 8 6
tp out_tp_a16_1m1_1e-3.txt $A 1 -1 1e-3 0.1 4 6
tp out_tp_a16_1m1_1e-4.txt $A 1 -1 1e-4 0.1 12 6
tp out_tp_a16_1m1_1e-5.txt $A 1 -1 1e-5 0.1 8 6
tp out_tp_a10_11_1e-4.txt 0.1 1 1 1e-4 0.1 12 6
tp out_tp_a10_11_1e-5_ref05.txt 0.1 1 1 1e-5 0.1 8 6 0.5
timeout 170 python3 pairing_nonlinear.py $A 1 1 1e-5 0.1 8 6 0.5 0.2 nobase > o_out_pairing_d.txt 2>&1; cmpf out_pairing_d.txt
timeout 170 python3 pairing_nonlinear.py $A 1 1 1e-5 0.1 8 6 1 0.2 nobase > o_out_pairing_b.txt 2>&1; cmpf out_pairing_b.txt
(timeout 170 python3 pairing_nonlinear.py $A 1 1 1e-3 0.1 8 6; timeout 170 python3 pairing_nonlinear.py $A 1 1 1e-4 0.1 8 6) > o_out_pairing_a.txt 2>&1; cmpf out_pairing_a.txt
echo done; date -u
