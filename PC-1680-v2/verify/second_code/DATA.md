# Data for the inequalities (C1)-(C8) of Part 5 (constants only, no code)

All decimals below are the shortest decimal forms of binary64 numbers; "exact" means the binary64 number itself.  Use them as exact binary64 values.

* centre of D:  x_c = -0.26627094068047524,  j_c = 0.6349773266624049
* half-width scales:  F_33 = 0.42534474919988874 (x = x_c + F_33 z_1),  F_44 = 0.1265107874437668 (j = j_c + F_44 z_2)
* constant orbit frame e_a = sum_b F[b][a] d_b,  (d_0, d_1, d_2) = (d/dx^0, d/dphi, d/dpsi), a = 0,1,2:
    F[0] = [11.811457005279674, 0, 0]
    F[1] = [0.9121157217379463, 0.06111707187357978, 0.05528857776210039]
    F[2] = [1.346989735828403, -0.35500756390032795, 0.11057715552420078]
* e_3 = d/dz_1 = F_33 d/dx,  e_4 = d/dz_2 = F_44 d/dj
* scale of the PS metric in Part 5: k_PS = 1/u
* t_* = 0.945850540797048463206139247 +- 1e-26 (taken as given here; it is certified elsewhere).  N = 4096.
* matrix L (15 x 15):  file ../arb/ring_finite_basis.txt, 15 rows of 15 integers, entry = integer / 10^9.
    U_ab = i_ab (L f)_ab;  the slots (a,b), a <= b, are ordered (0,0),(0,1),(0,2),(0,3),(0,4),(1,1),(1,2),(1,3),(1,4),(2,2),(2,3),(2,4),(3,3),(3,4),(4,4);
    row = slot, column = component of f; i_ab = i if exactly one of a, b is in {3,4}, else 1.
* trial packets:  file ../arb/ring_packets_4096.txt.  A line "side s m" starts a packet: side -1 is sigma = 0.54, side 1 is sigma = 0.57,
    lambda = m / 2^40.  The following lines "i j c_0 ... c_14" give the coefficient vector (c_0,...,c_14)/2^44 of y_1^i y_2^j in p(y), y_i = sqrt(N w_i) z_i.
    p has values in the same R^15 as the amplitude f (that is, before L is applied).
