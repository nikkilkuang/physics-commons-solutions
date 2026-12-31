from d1_ode import *
import pickle, sys
from d5_follow import itinerary
for fn in sys.argv[1:]:
    F=field(pickle.load(open(fn,'rb')))
    I=saddle(F,*Z0['I']); JJ=saddle(F,*Z0['J'])
    a=arc((F,'S2J','u'))
    # eps on the section I'->I : W^u(S2) minus W^s(S1), height
    e1=[v for n,v in itinerary(F,saddle(F,*Z0['S2']),True,-1,nmax=2) if n=='JI'][0]
    e2=[v for n,v in itinerary(F,saddle(F,*Z0['S1']),False,1,nmax=2) if n=='JI'][0]
    w=[n for n,v in itinerary(F,I,True,-1,nmax=22,TL=14)]
    wp=[n for n,v in itinerary(F,JJ,False,1,nmax=22,TL=14)]
    print(fn,"W^u(S2)-W^s(S1) on JI: %.3e  (positive = above = side of f_12 = int gamma')"%float(e1-e2))
    print("   w :",' '.join(w)); print("   w':",' '.join(wp))
