"""Stationary moment proposals in physical coordinates about a nearest D orbit."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction as F
import json

from sympy import Matrix, eye, ones

from matrix_relax import plus


def fifth_root_ceiling(value, bits=36):
    value = F(value)
    denominator = 2**bits
    lo, hi = 0, denominator
    while F(hi, denominator)**5 < value:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if F(mid, denominator)**5 < value:
            lo = mid
        else:
            hi = mid
    return F(hi, denominator)


def comparison_gate(model, matrix, nearest, floor=F(0)):
    """Round both positive trace multipliers upward before expanding in X-I, Y-I."""
    m = Matrix(matrix)
    det = F(m.det())
    a = fifth_root_ceiling(det)
    b = fifth_root_ceiling(1/det)
    matrices = [a*m.inv(), b*m]
    const = sum(F(t.trace()) for t in matrices)-10-floor
    terms = [(1, {():const})]
    for k, A in enumerate(matrices):
        for i, j in model.coord:
            c = F(A[i,j])-int(nearest and i==j)
            if c:
                terms.append((c*(1+(i!=j)), [model.X,model.Y][k][i][j]))
    return plus(*terms)


def center_gates(model, mode):
    assert model.chart == 'D5' and mode in ('nearest','just_d','frame_centers')
    # A frame of D roots giving the opposite orientation.
    u = Matrix([[1,0,1,0,0],[1,1,0,0,0],[0,1,1,0,0],[0,0,0,1,1],[0,0,0,1,-1]])
    # Determinant-one transvection of the half-integer lattice.
    v = eye(5)
    v[0,1] = v[0,2] = 1
    # A pentagon vertex gives the A-extension reference of dual_peak.md.
    pentagon = (3*eye(5)+ones(5))/4
    if mode == 'frame_centers':
        return [comparison_gate(model,matrix,False,F(7,10)) for matrix in (u.T*u,v.T*v)] + [
            comparison_gate(model,pentagon,False,F(1,4))]
    tests = [comparison_gate(model,u.T*u,True), comparison_gate(model,v.T*v,True)]
    if mode == 'nearest':
        tests.append(comparison_gate(model,pentagon,False,F(1,4)))
    return tests


def proposal(task):
    from flat_support import DATA
    from matrix_conic import solve
    from matrix_gaps import run
    from matrix_variation import VariationalMatrix
    mode, lo, hi, obj, rev, grid, heat, floor, code, tight, conditioned, area = task
    fdir=DATA/'center_matrix'
    fdir.mkdir(exist_ok=True)
    name=f'{mode}_{obj}_{rev}_{lo:g}_{hi:g}_{grid}_{heat}_{floor:g}'+('' if code is None else '_sector'+(code or 'all'))+('_tight' if tight else '')+('_'+conditioned if conditioned else '')+(f'_area{area:g}' if area!=151/128 else '')
    witness=fdir/(name+'_dual.json')
    if not witness.exists():
        model=VariationalMatrix('D5',obj,rev,lo,hi,12,grid,[floor]*2,5,code,heat,2,
                                conditioned or code is not None,area,mode=='frame_centers',mode)
        if tight:
            from moment_sizes import bounds_for
            bounds=bounds_for(model.M,hi)
            model.ybounds=[(1.,1.)]+[(-float(v),float(v)) for v in bounds[1:]]
        z=solve(model,False,witness)
        if tight:
            rec=json.loads(witness.read_text());rec['tight_moments']=True
            witness.write_text(json.dumps(rec,separators=(',',':'))+'\n')
        (fdir/(name+'.json')).write_text(json.dumps(z)+'\n')
    g=run(json.loads(witness.read_text()),g=1801)
    (fdir/(name+'_gaps.json')).write_text(json.dumps(g)+'\n')
    return name,g['partial'],g['absolute_moment_loss'],g['shell_loss'],min(t[0] for t in g['unmarked'])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--mode',choices=['free','nearest','just_d','frame_centers'],default='nearest')
    p.add_argument('--bands',nargs='+',default=['.47,.54','.54,.60','.60,.68'])
    p.add_argument('--objectives',nargs='+',default=['Wilson','E3'])
    p.add_argument('--orientations',type=int,nargs='+',default=[0,1])
    p.add_argument('--grid',type=int,default=97)
    p.add_argument('--heat',type=int,default=7)
    p.add_argument('--floor',type=float,default=39/32)
    p.add_argument('--area',type=float,default=151/128)
    p.add_argument('--jobs',type=int,default=2)
    p.add_argument('--tight',action='store_true')
    p.add_argument('--conditioned',action='store_const',const='conditioned')
    p.add_argument('--conditioned-mesh',action='store_const',const='conditioned_mesh',dest='conditioned')
    p.add_argument('--sectors',nargs='+',default=['none'])
    args=p.parse_args()
    tasks=[(args.mode,*map(float,band.split(',')),obj,rev,args.grid,args.heat,args.floor,None if code=='none' else ('' if code=='all' else code),args.tight,args.conditioned,args.area)
           for code in args.sectors for band in args.bands for obj in args.objectives for rev in args.orientations]
    with ProcessPoolExecutor(args.jobs) as pool:
        for f in as_completed([pool.submit(proposal,t) for t in tasks]):
            print(f.result(),flush=True)
