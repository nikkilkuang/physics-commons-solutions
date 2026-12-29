from check_wormhole import ring, R0, R
from concurrent.futures import ProcessPoolExecutor
if __name__ == '__main__':
    jobs = [(160, 1., 12, 1), (160, 2., 12, 1), (160, 4., 12, 1), (160, .5, 12, 1)]
    with ProcessPoolExecutor(4) as ex:
        for q in ex.map(ring, jobs): print(f"n={q[0]} T={q[1]}: |Upsilon_n|/R_0 on r=R in [{q[4]:.4f}, {q[3]:.4f}], integral (B3.2) {q[6]:.3f}")
