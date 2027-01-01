p='reviews/review9b_analysis.md'; t=open(p).read()
a=t.index('**S1. Sec. 5.2'); b=t.index('**S2. Sec. 5.2'); s1=t[a:b]; t=t[:a]+t[b:]
t=t.replace('## MUST FIX\n\nNone found.\n','## MUST FIX\n\n'+s1.rstrip()+'\n')
t=t.replace('No FATAL finding and no MUST FIX. Lemmas','No FATAL finding. One MUST FIX: a wrong equation in the proof of Prop. 6, which does not change the result (S1). Lemmas')
t=t.replace('(about 0.3 % of my sampled equilibria, last_checks.txt)','(about 0.3 % of my sampled equilibria with |Omega_c1|>1; example in example_ergo.txt, 40 digits)')
open(p,'w').write(t)
