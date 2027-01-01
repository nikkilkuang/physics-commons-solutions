#!/usr/bin/env python3
"""k4: A.4 Step 1, 'Two copies of the end' and the two-fold covers.
Signs of theta_+ = H + tr_Sigma K on the boundary of the region D between the two copies of the end,
before and after K -> K - eta*zeta_+ g + eta*zeta_- g (zeta_+ = 1 near MOTS components, zeta_- = 1 near MITS ones).
Conventions of A.4: MOTS component:  H_in + tr K = 0,  MITS component: H_in - tr K = 0  (H_in: normal into D).
EGP Theorem 4.2 needs  theta_+ < 0 on Sigma_in (normal into D)  and  theta_+ > 0 on Sigma_out (normal out of D).
AM Theorem 5.1 needs   theta_+ <= 0 on d^-            and  theta_+ > 0 (STRICT) on d^+ ."""
import sympy as sp
eta = sp.symbols('eta', positive=True)
trK = sp.symbols('trK', real=True)
R = sp.symbols('R', positive=True)
shift = {'MOTS': -2*eta, 'MITS': 2*eta}                 # tr_Sigma(-+ eta g) = -+ 2 eta
# MOTS component -> Sigma_in, normal into D
Hin = -trK
print("MOTS comp. in Sigma_in : theta_+ before", sp.simplify(Hin+trK), " after", sp.simplify(Hin+trK+shift['MOTS']), " (needed < 0)")
# MITS component -> Sigma_out, normal out of D: H_out = -H_in = -trK
Hin = trK
print("MITS comp. in Sigma_out: theta_+ before", sp.simplify(-Hin+trK), " after", sp.simplify(-Hin+trK+shift['MITS']), " (needed > 0)")
# coordinate spheres, K = 0 there; normal towards the chosen end
print("chosen copy, |Y|=R in Sigma_out, normal out of D: theta_+ ~", 2/R)
print("other copy,  |Y|=R in Sigma_in,  normal into D  : theta_+ ~", -2/R)
ok = (shift['MOTS'] < 0) == True and (shift['MITS'] > 0) == True
# the changed K keeps the strict DEC for small eta: mu-|J| depends continuously on (K,dK) and has a positive minimum on compact collars
print("ALL OK" if ok else "CHECK FAILED")
