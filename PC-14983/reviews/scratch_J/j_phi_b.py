# phi at my own point of Sigma for run (b) (b_state.json) to 12 digits, own saddles (Arb), and with the text's rounding
from j_model_b import *
setprec(400); M=ModelB().field([arb(v).mid() for v in json.load(open('b_state.json'))['p']]); lam={v:-M.S[v]['mm']/M.S[v]['mp'] for v in M.S}
L=(lam['S1']*lam['S2']*lam['M']).log(); L1=-(lam['S1']*lam['S2']*lam["M'"]).log(); print('ln lambda(gamma) =',L.str(12,radius=False),' |ln lambda(gamma1)| =',L1.str(12,radius=False),' phi =',(L/L1).str(12,radius=False))
