"""Exact finite tests for the native-fiber density and adaptive oracle argument."""

import argparse
from collections import Counter
from fractions import Fraction
from math import comb
import json
from pathlib import Path
from random import Random

import numpy as np


def cube_edges():
    subsets = equal = sharp_degree = 0
    for dimension in range(5):
        n = 1 << dimension
        neighbors = [sum(1 << (x ^ (1 << i)) for i in range(dimension))
                     for x in range(n)]
        for mask in range(1,1 << n):
            size = mask.bit_count()
            out = [(adj & ~mask).bit_count() for x,adj in enumerate(neighbors)
                   if mask & (1 << x)]
            internal = dimension*size-sum(out)
            assert (1 << internal) <= size**size
            assert size >= 1 << (dimension-max(out))
            equal += (1 << internal)==size**size
            sharp_degree += size==1 << (dimension-max(out))
            subsets += 1
    return {"nonempty_cube_subsets":subsets, "internal_edge_equalities":equal,
            "maximum_boundary_equalities":sharp_degree}


def dot(a,b):
    return (a & b).bit_count() & 1


def color(secret,m,kind):
    if kind=="majority":
        return int(2*secret.bit_count()>m)
    n = (m-1)//2
    return (secret >> (2*n)) ^ dot(secret & ((1 << n)-1),secret >> n)


def decode(seed,b,m,kind):
    if kind=="majority":
        return seed if color(seed,m,kind)==b else seed ^ ((1 << m)-1)
    return seed | ((color(seed,m,kind) ^ b) << (m-1))


def fiber_bijections():
    total = 0
    for m in (3,5,7,9,11):
        for kind in ("majority","masked"):
            for b in (0,1):
                actual = [decode(seed,b,m,kind) for seed in range(1 << (m-1))]
                expected = {s for s in range(1 << m) if color(s,m,kind)==b}
                assert len(set(actual))==len(actual) and set(actual)==expected
                total += len(actual)
    return {"row_bijection_cases":total}


M = 5
LABELS = ((1,1),(1,3),(1,12),(1,17),(2,2),(2,6),(2,9),(2,21))


def observed_words(kind):
    # Exact marginal over the root and two child rows of a full height-two law.
    # The other 30 rows are independent on their prescribed fibers.
    result = []
    selectors = range(1 << (3*(M-1)))
    for b in (0,1):
        words = []
        for seed in selectors:
            root = decode(seed & 15,b,M,kind)
            rows = {x:decode((seed >> (4*x)) & 15,dot(root,x),M,kind) for x in (1,2)}
            value = sum(dot(rows[x],z) << j for j,(x,z) in enumerate(LABELS))
            words.append(value)
        # Independently enumerate actual row secrets with compatibility checks.
        direct = Counter()
        for root in range(32):
            if color(root,M,kind)!=b:
                continue
            for first in range(32):
                if color(first,M,kind)!=dot(root,1):
                    continue
                for second in range(32):
                    if color(second,M,kind)!=dot(root,2):
                        continue
                    values = {1:first,2:second}
                    direct[sum(dot(values[x],z) << j for j,(x,z) in enumerate(LABELS))] += 1
        assert Counter(words)==direct
        result.append(np.array(words,dtype=np.int16))
    return result


def bit(words,index):
    return (words >> index) & 1


def checks_on_words(words,idx):
    # A question has three witnesses. Three fair-coin outcomes check a short
    # conjunction. The fourth reads a different bit. Counts are out of four.
    result = []
    for witness in range(3):
        first = (idx + 2*witness) % 8
        second = (3*idx + witness + 1) % 8
        spill = (first + 4) % 8
        t1 = (idx >> (witness % 2)) & 1
        t2 = (witness + idx//2) & 1
        if idx < 4:
            first = idx//2
            t1 = idx % 2
            second,t2 = first,t1
        conjunction = (bit(words,first)==t1) & (bit(words,second)==t2)
        accept_count = 3*conjunction.astype(np.int16) + (bit(words,spill)==t2)
        assert np.all((accept_count<=1) | (accept_count>=3))
        result.append((accept_count,first,second,spill))
    return result


def density_and_paths():
    results = Counter()
    trans = []
    for kind in ("majority","masked"):
        roots = observed_words(kind)
        results["independent_seed_fiber_cases"] += sum(map(len,roots))
        profiles = sorted(set(roots[0]) | set(roots[1]))
        assert set(roots[0])==set(roots[1])
        profiles = np.array(profiles,dtype=np.int16)
        props = np.array([np.max([s[0] for s in checks_on_words(profiles,i)],axis=0)>=3
                          for i in range(11)])
        for words in roots:
            seeds = np.arange(len(words),dtype=np.int16)
            for idx in range(len(props)):
                witnesses = checks_on_words(words,idx)
                yes = np.max([r[0] for r in witnesses],axis=0)>=3
                for count,first,second,spill in witnesses:
                    good = count>=3
                    for d in range(12):
                        neighbor = seeds ^ (1 << d)
                        leaving = good & ~yes[neighbor]
                        if not np.any(leaving):
                            continue
                        # This simulation reads the complete seeds on each
                        # queried path even when their values were seen before.
                        group = d//4  # 0=root, 1=first child, 2=second child
                        reads = 3*int(group in (0,LABELS[first][0],LABELS[second][0]))
                        reads += int(group in (0,LABELS[spill][0]))
                        assert np.all((count-count[neighbor])[leaving]<=reads)
                        assert reads>=2
                        results["outgoing_good_witness_edge_tests"] += int(leaving.sum())
                if np.any(yes):
                    out = sum((~yes[seeds ^ (1 << d)]).astype(np.int16) for d in range(12))
                    assert int(yes.sum()) >= 1 << (12-int(out[yes].max()))
                    results["native_MA_density_tests"] += 1
        rng = Random(230)
        for test in range(90):
            allowed = np.ones(len(profiles),dtype=bool)
            positive = []
            direct = []
            true_answers = []
            previous = 0
            raw = [(rng.randrange(11),rng.randrange(1,5)) for _ in range(8)]
            instructions = [(0,0),(1,0)]+raw
            for j,(offset,delta) in enumerate(instructions):
                idx = (offset+(previous*delta if j>=2 else 0)) % 11
                if j>=2 and (test+j)%5==0:
                    index = idx%8
                    answer = bool(np.any(allowed & (bit(profiles,index)==1)))
                    direct.append((index,answer))
                    event = bit(profiles,index)==answer
                else:
                    answer = bool(np.any(allowed & props[idx]))
                    true_answers.append((idx,answer))
                    if answer:
                        positive.append(idx)
                        event = props[idx]
                    else:
                        assert not np.any(allowed & props[idx])
                        event = np.ones(len(profiles),dtype=bool)
                        results["negative_replies_forced_by_previous_answers"] += int(np.any(props[idx]))
                previous = int(answer)
                allowed &= event
            independently = np.ones(len(profiles),dtype=bool)
            for idx in positive:
                independently &= props[idx]
            for index,answer in direct:
                independently &= bit(profiles,index)==answer
            assert np.array_equal(independently,allowed)
            assert all(np.all(props[idx][allowed]==a) for idx,a in true_answers)
            fractions = [Fraction(int(np.isin(w,profiles[allowed]).sum()),len(w)) for w in roots]
            assert all(f>0 for f in fractions)
            trans.append((kind,test,*map(str,fractions)))
            results["feasible_adaptive_runs"] += 1
    return {**dict(results),"first_feasible_fiber_masses_each_kind":[trans[0],trans[90]]}


def amplification():
    cases = 0
    for exponent in range(1,61):
        k = 18*exponent+1
        error_num = sum(comb(k,i)*2**(k-i) for i in range(k//2+1,k+1))
        assert error_num*(1 << exponent) <= 3**k
        error = Fraction(1,1 << (exponent+4))
        assert (1-error)*Fraction(1,1 << exponent)>2*error
        cases += 1
    margins = []
    for scale in (48,80,128,192):
        m = (1 << scale)-1
        h = scale-1
        c = (m+1)//2
        for A,B in ((1,2),(3,2),(4,7),(7,4)):
            q,ell = m**A,m**B
            budget = q*(18*(3*(m-1)*h*q+ell+4)+1)
            # (16) and b_m<=c^{-1/2} give normalized bias < 1/3.
            assert 9*budget**2*64**h < c**h
            margins.append([scale,A,B,budget.bit_length()])
    return {"exact_amplification_tails":cases,"majority_integer_clock_checks":margins}


def disjunct_shifts():
    w = 3
    groups = 1 << (w-1)
    alphabet = 1 << w
    per_shift = [0]*alphabet
    changes = 0
    tested = 0
    for word in range(alphabet**groups):
        values = [(word >> (w*i)) & (alphabet-1) for i in range(groups)]
        accepted = [a for a in range(alphabet) if a not in values]
        assert len(accepted)>=alphabet-groups
        for a in accepted:
            per_shift[a] += 1
            changed_masks = []
            for j in range(groups):
                changed = word ^ ((a ^ values[j]) << (w*j))
                assert ((changed >> (w*j)) & (alphabet-1))==a
                diff = changed ^ word
                assert diff and all(diff & prior==0 for prior in changed_masks)
                changed_masks.append(diff)
                changes += 1
        tested += 1
    assert per_shift==[(alphabet-1)**groups]*alphabet
    # Check the completion operation against all bottom Hadamard replies,
    # on both incoming signs in an actual m=5 masked RFS row.
    row_checks = 0
    for s in range(32):
        for target in (0,1):
            modified = (s & ~1) | target
            modified ^= (color(s,5,"masked") ^ color(modified,5,"masked")) << 4
            assert color(s,5,"masked")==color(modified,5,"masked")
            assert dot(modified,1)==target
            assert all(dot(s ^ modified,x)==(dot(s,x) ^ dot(modified,x)) for x in range(32))
            row_checks += 1
    return {"cover_shift_words":tested,"passing_words_per_shift":per_shift,
            "disjoint_group_changes":changes,"sign_preserving_row_changes":row_checks}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify",action="store_true")
    args = parser.parse_args()
    data = {**cube_edges(),**fiber_bijections(),**density_and_paths(),**amplification(),
            **disjunct_shifts()}
    # Normalize tuples as they occur in the saved JSON.
    encoded = json.dumps(data,indent=2)+"\n"
    path = Path(__file__).with_name("adaptive_ma_oracle_checks.json")
    if args.verify:
        assert json.loads(encoded)==json.loads(path.read_text())
    else:
        path.write_text(encoded)
    print(json.dumps(data))


if __name__=="__main__":
    main()
