# Written for the submission (not by the agent): arithmetic only. Prints the numbers of proof.md that are derived from the table of
# assemble.py (C_near, A, alpha, chat, C) by the formulas stated there, so that each appears in the output of run.sh quick.
from fractions import Fraction as Fr
from math import pi, sqrt
CE, CB, CE1 = Fr(2056, 225), Fr(8, 15), Fr(16, 225)          # graviton E, B; photon E (photon B = 0)
Cnear, A, alpha, chat = Fr(121, 5), Fr(-3388, 225), Fr(53, 45), Fr(-64, 5)   # graviton, electric tide
AE1, AB = Fr(-28, 225), Fr(32, 15)                             # photon A_E; graviton A_B
assert CE == Cnear + Fr(1, 4) * (alpha * chat + A) + Fr(1, 2) * A
rows = {'graviton E': (alpha, chat, A), 'graviton B': (alpha, Fr(0), AB), 'photon E': (Fr(-13, 180), chat, AE1), 'photon B': (Fr(-13, 180), Fr(0), Fr(0))}
print('table of proof.md Sec. 0, rows "1/4 (alpha chat + A)" and "+1/2 A": ' + '   '.join(f"{k}: {(al*ch + a)/4}, {a/2}" for k, (al, ch, a) in rows.items()))
print(f"beta_E in terms of M r_h^2 l_pl^2 (the scaling quoted in arXiv:2609.25875): C_E/(2 pi) = {(CE/2).numerator}/({(CE/2).denominator} pi) = {float(CE/2)/pi:.5f}")
print(f"one photon: C_E = {CE+CE1}   dk2/dln mu = 3 C_E/(8 pi) = {(3*(CE+CE1)/8).numerator}/({(3*(CE+CE1)/8).denominator} pi) = {float(3*(CE+CE1)/8)/pi:.4f} (l_pl/r_h)^2")
print(f"counterterm of lambda_E alone, scaling R^(6 eps): 6 (C_near/6 + A/8) = {Cnear + Fr(3, 4)*A}   vs C_E = {CE}   difference alpha chat/4 = {Fr(1, 4)*alpha*chat}")
print(f"(C_E/2 pi) / (1/(135 pi)) [arXiv:2011.03337 normalisation, their C_E = lambda_E/4] = 135 C_E/2 = {float(135*CE/2):.1f}")
print(f"operator identity, d = 3, c_R, E: -144/5 sqrt(pi) = {-144/5*sqrt(pi):.9f}")
print(f"relations: C_B = A_B/4: {CB == AB/4}   C_E - C_B = -4/7 A_E: photon {CE1 == -Fr(4, 7)*AE1}, graviton {CE - CB == -Fr(4, 7)*A}"
      f"   graviton C_E + C_B = {CE+CB} vs -4/7 A_E = {-Fr(4, 7)*A}, difference {CE+CB+Fr(4, 7)*A} = 2 C_B: {CE+CB+Fr(4, 7)*A == 2*CB}")
