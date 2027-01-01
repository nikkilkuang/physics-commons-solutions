# referee's run environment: cap every multiprocessing pool at 4 workers (house rule of the review); numerics unchanged
import multiprocessing.pool as _p
_o=_p.Pool.__init__
def _i(self,processes=None,*a,**k): _o(self,min(processes or 4,4),*a,**k)
_p.Pool.__init__=_i
