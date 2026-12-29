# position of the critical point of rho_bar_0 (f = 0) for the flat annulus used in check_b6_harmonics: half plane minus a disc |Z-p|<a on the real axis?
# rho_bar_0 = Re of the conformal map; computed here from first principles with the two-circle (bipolar) series
import re, sys
s = open('/tmp/refI_round4/checks/check_b6_harmonics.py').read()
print(s[s.find('"""'):s.find('"""', 5)+3][:3500])
