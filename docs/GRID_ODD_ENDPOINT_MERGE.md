# Odd-by-odd grid bounds by absorbing endpoint strips

[Grid overview](GRID_RESULTS.md) · [Mixed-parity cut bounds](GRID_MIXED_PARITY_BOUND.md)

**Status.** Complete written bounds for feasible representative pairs, not a
proof of the full grid conjecture or a new strip certificate. These improve
residue cut accounting using the existing exact width-11 theorem.

Let \(13\le A\le B\) be odd, let \(g(w)=w-2\lfloor w/3\rfloor\), and
let \(r_A=A\bmod3,\ r_B=B\bmod3\). Put
\[
 F=(AB+g(B))/2,\qquad q=|T|+|M|-F
\]
for a feasible representative pair. Write \(M_A,M_B\) for the number of
matching edges parallel to the respective sides (so \(M_A+M_B=|M|\)).
If one side is at most 11 the existing exact strip theorem already settles
that rectangle. The corrected original two-orientation cap appears in the
[all-length strip supplier](../develop/grid-strips-2026-09-27.md)
(blob 32978a8750098a8a276d549112906951d4180153). For an odd side \(H\)
the cap on a width-\(w\) strip is \((Hw+g(w))/2\) if \(w\) is even,
and \((Hw+\max(g(w),g(H)))/2\) if \(w\) is odd. On odd arguments
\(g\) is nondecreasing: increasing the argument by two adds either zero
or two. Thus \(F\) is as displayed, and whenever \(H\ge13\), it dominates
every odd-width endpoint correction through width 11.

## 1. Simultaneous disjoint seam families

For an odd cut-axis length \(L\in\{A,B\}\), let \(H\) be the other side.
For a period \(p\in\{6,8,10\}\) and each residue \(r=0,\ldots,p-1\),
first cut at every interior seam of index \(r\bmod p\) (indices begin at 1).
There is a unique odd endpoint strip, because \(L\) is odd and the seams
share parity; all interior widths are \(p\). At length \(L\ge13\) the
partitions always have a cut. Across all \(p\) partitions, width \(p\)
occurs \(L-p+1\) times, once per possible start, and each width
\(1,\ldots,p-1\) occurs twice, once at each endpoint. The aggregate
cap overhead relative to \(pF\) is therefore
\[
 E_p(L,H)=\frac{(L-p+1)g(p)}2+
          \sum_{2\le w<p,\ w\ {\rm even}}g(w)
          +\frac p2(g(H)-g(B)).
\]
This counts the one odd endpoint contribution \(g(H)/2\) in every
partition, the remaining even corrections, and subtracts the original
odd-grid correction \(g(B)/2\).

**Endpoint absorption.** In any partition with odd endpoint width \(w\)
and \(w+p\le11\), erase its seam with the adjacent full width-\(p\)
strip, merging them. Such a full strip is present: \(L\ge13\), so the
first two endpoint widths cannot already comprise the entire length
when \(w+p\le11\). The new strip has odd width at most 11 and still
contributes \(g(H)/2\); the erased even strip saves \(g(p)/2\).
For \(p=6\), this applies in all six partitions (widths 1,3,5 twice),
saving six. For \(p=10\), width 1 occurs twice and is the only eligible
odd width, saving four. For \(p=8\), widths 1 and 3 each occur twice,
saving eight.

There is an extra period-8 saving: if the even endpoint width is 2,
absorb a neighboring full width-8 strip into width 10. This preserves
the exact cap and saves \((g(2)+g(8)-g(10))/2=1\). It applies in the
two width-2 endpoint occurrences. The only potential conflict with
odd absorption is when they share one full width-8 strip between the
endpoints. If both operations are eligible their endpoint widths sum
to 3 or 5, so \(L\) is \(3\) or \(5\) modulo 8. One interior full
strip then gives \(L=11\) or 13. At \(L=13\), select odd absorption,
which saves two rather than one; when \(L\ge15\) the two operations
cannot conflict. All retained widths are between 1 and 11 inclusive.

Hence the final aggregate cap overhead for these coarsened partitions is
\[
\begin{aligned}
 E'_6(L,H)&= L-7+3(g(H)-g(B)),\\
 E'_8(L,H)&=2L-18+2\,\mathbf 1_{L=13}+4(g(H)-g(B)),\\
 E'_{10}(L,H)&=2L-12+5(g(H)-g(B)).
\end{aligned}
\]
Let \(Z_p(L,H)\) count matching edges on the union of the specifically
erased seams in these \(p\) partitions. An original seam belonged to
exactly one residue family; erasure never adds a seam. Restrict
singletons and internal matching edges to each retained strip:
singleton occupied-neighbor counts cannot increase. Each strip's
representative score is bounded by its exact cap. Summing over a
partition, then over the disjoint residue seam families, gives the
**uniform axis inequality**
\[
 p q\le M_L-Z_p(L,H)+E'_p(L,H).
\]
The seam rebate is nonnegative; ignoring it is always sound. This is
a literal restriction argument, not a fractional relaxation of matching
feasibility. It does not require promoting endpoints or fixing the
actual optimal representatives.

## 2. Combined inequalities

Choose either period independently on each orientation. Because the
matching edges in the two orientations are disjoint, for
\(p,p'\in\{6,8,10\}\),
\[
 (p+p')q\le |M|+E'_p(A,B)+E'_{p'}(B,A)
              -Z_p(A,B)-Z_{p'}(B,A).
\]
In particular, discarding the rebates gives the following explicit bounds:
\[
\begin{aligned}
 12q&\le |M|+2A+2(r_A-r_B)-14,\\
 16q&\le |M|+3A+2(r_A-r_B)-19,\\
 20q&\le |M|+\tfrac{11A+B+10(r_A-r_B)}3-24.
\end{aligned}
\]
The middle uses period 10 along the shorter side, 6 along the longer;
the alternative orientation of periods 6 and 10 may be better near
the square and is included in the uniform family above. For example the
other 16 bound is \(16q\le |M|+ A+2B-19+5(g(A)-g(B))\).
The first two displayed bounds have a boundary correction entirely
independent of the longer side length (apart from its residue modulo
3). The last has weighted coefficient \(19/20\), with a linear boundary
correction. Period 8 supplies additional complementary bounds for small
positive excess: the endpoint merger reduces the old unmerged overhead
by eight or ten rather than four for period 10. Compare all nine choices,
or use the exact retained seam rebates, rather than assuming one
inequality dominates uniformly.

This is a new both-odd parity extension of the [even](GRID_STRIP_CUT_BOUND.md)
and [mixed-parity](GRID_MIXED_PARITY_BOUND.md) arguments. It does not
assert coefficient one, or new equalities beyond the known strip widths.
Sahbi's arXiv:2609.25128v1 is credited for the original conjecture,
representative reduction and strip method; the exact width-11 supplier
is credited for the necessary all-length cap.

## 3. Independent verification

Run `python3 develop/verify_grid_odd_endpoint_merge.py` for an exact
integer replay of the original two-orientation strip cap (not an
assumed parity simplification), endpoint merger, maximum strip widths,
and disjoint deleted seams. It covers 6,486 axis/period panels,
51,888 partitions and 30,174 seam deletions on odd side pairs through
103. A separately written exact JavaScript audit covers 30,906
axis-period panels, 247,248 partitions and 144,024 endpoint merges
through side 213. The finite checks corroborate the uniform argument;
the general theorem rests on the proof and the established width-11
transfer certificate.
