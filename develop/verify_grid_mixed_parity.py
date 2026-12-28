#!/usr/bin/env python3
"""Exact integer controls of mixed-parity residue families.

The theorem uses the written residue argument and independently established
all-length strip caps; this finite replay is not a proof premise.
"""
import json


def cap(m, n):
    return max(((m + 1) // 2) * ((2*n + 2) // 3) + (m // 2) * (n // 3),
               ((n + 1) // 2) * ((2*m + 2) // 3) + (n // 2) * (m // 3))


def g(w):
    return w - 2 * (w // 3)


def partition(n, modulus, residue):
    cuts = [0] + [j for j in range(1, n) if j % modulus == residue] + [n]
    widths = [b-a for a, b in zip(cuts, cuts[1:])]
    assert sum(widths) == n and all(0 < w <= modulus for w in widths)
    return widths


def main():
    counts = dict(rectangles=0, constant_panels=0, constant_strips=0,
                  general_even_panels=0, general_all_checks=0,
                  odd6_checks=0, even10_checks=0, odd10_checks=0,
                  combined20_checks=0)
    for a in range(2, 151, 2):
        for b in range(1, 150, 2):
            f, r = cap(a, b), a % 3
            counts["rectangles"] += 1
            assert 2*f == a*b + g(a)
            for residue in range(10):
                widths = partition(b, 10, residue)
                assert sum(w % 2 for w in widths) == 1
                assert sum(cap(a, w) for w in widths) == f
                counts["constant_panels"] += 1
                counts["constant_strips"] += len(widths)
            even6 = 0
            for residue in (0, 2, 4):
                widths = partition(a, 6, residue)
                excess = sum(cap(w, b) for w in widths) - f
                assert all(w % 2 == 0 for w in widths)
                assert excess == int(residue % 3 > r)
                even6 += excess
                counts["constant_panels"] += 1
                counts["constant_strips"] += len(widths)
            assert even6 == 2-r
            for k in range(1, 6):
                period = 2*k
                even = sum(sum(cap(w, b) for w in partition(a, period, res)) - f
                           for res in range(0, period, 2))
                counts["general_even_panels"] += k
                if a < period:
                    continue
                odd = sum(sum(cap(w, b) for w in partition(a, period, res)) - f
                          for res in range(1, period, 2))
                arithmetic = (k*(a//3) -
                              (a//2-k+1)*(period//3) -
                              2*sum((2*j)//3 for j in range(1, k)))
                assert even == arithmetic
                expected_twice = ((a-period+1)*g(period) -
                                  2*k*g(a) +
                                  2*sum(g(j) if j % 2 == 0 else max(g(b), g(j))
                                        for j in range(1, period)))
                assert 2*(even+odd) == expected_twice
                counts["general_all_checks"] += 1
                if k == 3 and b >= 5:
                    s = {0: 3, 2: 5, 4: 4}[a % 6]
                    assert s == 3+r
                    assert odd == 3*g(b)-s
                    assert even+odd == 3*g(b)-1-2*r
                    counts["odd6_checks"] += 1
                if k == 5:
                    assert 6*even == a-10*r+12
                    counts["even10_checks"] += 1
                    if b >= 5:
                        assert 6*odd == 30*g(b)+a-10*r-60
                        assert 3*(even+odd) == 15*g(b)+a-10*r-24
                        counts["odd10_checks"] += 1
                        counts["combined20_checks"] += 1
    print(json.dumps(counts, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
