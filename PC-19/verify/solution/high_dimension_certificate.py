"""Rigorous cap crossing test for every real n>=26, including arbitrarily small poles.

Both meshes cover the full entrance-data box, with the zero inverse dimension
included. No external input or precomputed numerical orbit is needed.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
from ctypes import CDLL, POINTER, byref, c_double, c_int
from fractions import Fraction
from itertools import product
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

POINTER_DOUBLE = POINTER(c_double)
CAP = None
STEPS = None
LIMITS = (1.0, 0.5, 5/128)


def initialize(library, steps):
    global CAP, STEPS
    CAP = CDLL(library).uniform_high_cap
    CAP.argtypes = [POINTER_DOUBLE, c_int, POINTER_DOUBLE, POINTER_DOUBLE]
    CAP.restype = c_int
    STEPS = steps


def cover(item):
    # Each normalized interval has endpoints index/2^level and (index+1)/2^level.
    box = [(q, 2) for q in item]
    total = 0
    early = -2
    late = 2
    deepest = 0
    volume = Fraction()
    todo = [box]
    while todo:
        loc = todo.pop()
        values = []
        for (j, depth), limit in zip(loc, LIMITS):
            values.extend([limit*j/2**depth, limit*(j+1)/2**depth])
        upper, lower = c_double(), c_double()
        reached = CAP((c_double*6)(*values), STEPS, byref(upper), byref(lower))
        if reached == STEPS:
            assert upper.value < -1/16 and lower.value > 1/1024
            early = max(early, upper.value)
            late = min(late, lower.value)
            total += 1
            deepest = max(deepest, *(depth for _, depth in loc))
            volume += Fraction(1, 2**sum(depth for _, depth in loc))
        else:
            axis = min(range(3), key=lambda i: loc[i][1])
            j, depth = loc[axis]
            if depth >= 13:
                raise ArithmeticError(f"Uncertified box {values} at step {reached} of {STEPS}")
            for index in (2*j, 2*j+1):
                child = loc.copy()
                child[axis] = index, depth+1
                todo.append(child)
    assert volume == Fraction(1, 64)
    return total, early, late, deepest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refined", action="store_true")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    steps, order = (256, 7) if args.refined else (128, 6)
    compiler = shutil.which("c++") or shutil.which("clang++") or shutil.which("leanc")
    if not compiler:
        raise RuntimeError("The local certificate requires a C++17 compiler.")
    source = Path(__file__).with_name("high_dimension_flow.cpp").resolve()
    with TemporaryDirectory(prefix="horizon-uniform-dimension-") as temp:
        library = str(Path(temp)/"cap.so")
        subprocess.run([compiler, "-x", "c++", "-std=c++17", "-O2", "-shared", "-fPIC",
                        "-ffp-contract=off", "-fno-fast-math", "-fno-exceptions", "-fno-rtti",
                        f"-DHIGH_ORDER={order}", str(source), "-o", library], check=True)
        boxes = list(product(range(4), repeat=3))
        assert len(set(boxes)) == len(boxes) == 64
        with ProcessPoolExecutor(max_workers=args.workers, initializer=initialize,
                                 initargs=(library,steps)) as pool:
            results = list(pool.map(cover, boxes))
    count = sum(row[0] for row in results)
    depth = max(row[3] for row in results)
    print(f"Uniform high-dimensional cap, Taylor order {order}, {steps} steps: "
          f"{count} closed parameter boxes, maximum depth {depth}.")
    print("Early z < -1/16, then max(z,w) > 1/1024 on every complete step. "
          "Covered 0 <= 1/n <= 5/128, 0 <= a <= 1, 0 <= w_in <= 1/2.")
    print(f"Computed extrema of certified bounds: {max(row[1] for row in results):.12g}, "
          f"{min(row[2] for row in results):.12g}.")


if __name__ == "__main__":
    main()
