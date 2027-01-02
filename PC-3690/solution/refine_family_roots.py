"""Repeat selected difficult root patches with a third, finer physical interpolant."""
from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor, as_completed

from critical_three_cover import read
from hermitian_local_cover import OUT, name
from hermitian_model_cover import run


def refine(job):
    j, key, lo, hi, mode, folder = job
    target = OUT/'fine_roots'/folder
    (target/name(7,j)).mkdir(parents=True, exist_ok=True)
    ans = run((7,j,key,lo,hi,9,target,False,18000,'sparse',mode,'fine-roots'))
    return j,key,folder,ans[3],ans[4]


def main():
    parser = ArgumentParser()
    parser.add_argument('patches', nargs='+', help='chart index and patch prefix separated by a slash')
    parser.add_argument('--jobs', type=int, default=4)
    args = parser.parse_args()
    tasks = []
    for spec in args.patches:
        chart, key = spec.split('/')
        j = int(chart)
        doc = read(OUT/(name(7,j)+'.json.gz'))
        rect = {k:(low,high) for k,kind,*data in doc['rows'] if kind=='patch' for low,high in [data]}
        lo,hi = rect[key]
        for mode,folder in [('chebyshev','models'),('bernstein','bernstein')]:
            tasks.append((j,key,lo,hi,mode,folder))
    with ProcessPoolExecutor(args.jobs) as pool:
        for future in as_completed(pool.submit(refine,t) for t in tasks):
            print(*future.result(),flush=True)


if __name__=='__main__':
    main()
