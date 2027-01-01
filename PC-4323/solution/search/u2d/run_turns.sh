#!/bin/sh
# turning points on two grids each: n = number of minima of Gamma on the axis plus a ring (branches from the round solution), m = branches that leave the 2009 family at the zero mode cos(m phi)
T="python3 turn.py"
$T 1 34 44 1. .3 0:.55:.8 st/g1_008.npz .004 n1
$T 1 42 58 1. .2 0:.6:.87 st/g1_008.npz .004 n1
$T 1 38 60 1. .2 131:.6:.87 st/e3_004.npz .003 n2
$T 1 44 72 1. .15 131:.65:.9 st/e3_004.npz .003 n2
$T 3 48 48 .1 .2 - st/d3b_008.npz .003 n3
$T 3 56 64 .1 .2 - st/d3b_008.npz .003 n3
$T 4 40 40 .2 .3 - st/a44_013.npz .003 n4
$T 4 48 48 .12 .25 - st/a44_013.npz .003 n4
$T 3 44 40 .25 .5 - st/z3_013.npz .01 m3
$T 3 52 52 .2 .6 - st/z3_013.npz .01 m3
$T 4 44 40 .35 .2 - st/z4_010.npz .01 m4
$T 4 52 52 .35 .15 - st/z4_010.npz .01 m4
$T 5 44 40 .3 .5 - st/z5_010.npz .01 m5
$T 5 52 52 .2 .6 - st/z5_010.npz .01 m5
$T 6 44 40 .4 .4 - st/z6_008.npz .01 m6
$T 6 52 52 .2 .3 - st/z6_008.npz .01 m6
$T 8 44 40 .3 .5 - st/z8_008.npz .01 m8
$T 8 52 48 .3 .5 - st/z8_008.npz .01 m8
$T 12 44 40 .5 .5 - st/z12_008.npz .01 m12
$T 12 52 48 .5 .5 - st/z12_008.npz .01 m12
$T 16 44 40 .6 .3 - st/z16_008.npz .01 m16
$T 16 52 48 .6 .3 - st/z16_008.npz .01 m16
$T 24 44 40 .6 .15 - st/z24_007.npz .01 m24
$T 24 52 48 .6 .15 - st/z24_007.npz .01 m24
