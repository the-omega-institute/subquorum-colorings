#!/usr/bin/env python3
"""Exact integer cap accounting for odd-grid endpoint absorption."""
from collections import Counter
import json


def g(w):
    return w - 2 * (w // 3)


def cap(a, b):
    return max(((a + 1) // 2) * ((2 * b + 2) // 3) + (a // 2) * (b // 3),
               ((b + 1) // 2) * ((2 * a + 2) // 3) + (b // 2) * (a // 3))


def partition(length, period, remainder):
    cuts = [0] + [i for i in range(1, length) if i % period == remainder] + [length]
    widths = [b - a for a, b in zip(cuts, cuts[1:])]
    assert sum(w % 2 for w in widths) == 1
    odd_at_start = widths[0] % 2
    odd_width = widths[0] if odd_at_start else widths[-1]
    removed = set()
    if odd_width + period <= 11:
        assert widths[1 if odd_at_start else -2] == period
        removed.add(cuts[1 if odd_at_start else -2])
    if period == 8:
        even_width = widths[-1] if odd_at_start else widths[0]
        if even_width == 2 and widths[-2 if odd_at_start else 1] == 8:
            # A single interior full strip cannot be absorbed at both ends.
            if not (len(widths) == 3 and removed):
                removed.add(cuts[-2 if odd_at_start else 1])
    retained = [j for j in cuts if j not in removed]
    sizes = [b - a for a, b in zip(retained, retained[1:])]
    assert all(1 <= w <= 11 for w in sizes)
    assert sum(w % 2 for w in sizes) == 1
    return cuts, retained, removed


def run():
    count = Counter()
    for a in range(13, 104, 2):
        for b in range(a, 104, 2):
            base = cap(a, b)
            assert 2 * base == a * b + g(b)
            for length, other in ((a, b), (b, a)):
                for period in (6, 8, 10):
                    partitions, omitted = set(), set()
                    total = 0
                    for r in range(period):
                        cuts, kept, removed = partition(length, period, r)
                        assert not partitions.intersection(cuts[1:-1])
                        partitions.update(cuts[1:-1])
                        assert not omitted.intersection(removed)
                        omitted.update(removed)
                        total += sum(cap(y-x, other) for x, y in zip(kept, kept[1:]))-base
                        count["partitions"] += 1
                        count["deleted_seams"] += len(removed)
                    assert partitions == set(range(1, length))
                    expected = {6: length-7,
                                8: 2*length-(16 if length == 13 else 18),
                                10: 2*length-12}[period]
                    expected += (period//2)*(g(other)-g(b))
                    assert total == expected
                    count["axis_period_panels"] += 1
    return dict(count)


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True))
