# Mixed-parity cut bounds from exact strips

[Grid overview](GRID_RESULTS.md) · [Even-grid cut bound](GRID_STRIP_CUT_BOUND.md)

**Status.** Written bounds for feasible representative pairs on mixed-parity
rectangles, using existing exact all-length strip certificates. The unrestricted
grid coloring conjecture is not settled, and no new strip certificate or Lean
formalization is claimed.

Let $A$ be a positive even side length and $B$ a positive odd side length.
Write $g(w)=w-2\lfloor w/3\rfloor$. The correctly stated strip supplier formula
is symmetric and, in these parities, simplifies to
$$
F=F(A,B)=\frac{AB+g(A)}{2}.
$$
Indeed the two periodic construction scores are $AB/2$ and
$(AB+g(A))/2$, respectively. Let $(T,M)$ be a feasible representative
pair and $q=|T|+|M|-F$. Let $u$ count edges of $M$ parallel to the odd
side $B$, and let $v_e,v_o$ count edges parallel to $A$ crossing even and
odd seams, respectively. Seams are indexed from 1, and
$u+v_e+v_o=|M|$. Put $r=A\bmod 3$ and $\delta=2-r$.

## Constant-overhead bound

**Theorem.** For all such rectangles,
$$
10q\le u,\quad 3q\le v_e+\delta,\quad
13q\le |M|+\delta.
$$
Equivalently $|T|+\frac{12}{13}|M|\le F+\delta/13$. In particular,
when $A\equiv2\pmod3$ no additive correction is needed.

**Restriction rule.** Partition either side into contiguous strips of
width at most 10. Keep all singleton representatives and only those
matching edges that lie entirely in one strip. The occupied support
can only shrink inside a strip, so each retained singleton still has
at most one occupied neighbor. If a partition cuts $c$ matching edges
and its sum of exact strip caps is $F+E$, then
$$
|T|+|M|-c\le F+E,\qquad q\le c+E.
$$
The strip theorem gives these caps for every length and widths 1
through 10. Widths 1 and 2 use the path and ladder results, 3 through
7 Sahbi's strip results and 8 through 10 the independent all-length
transfer-vector certificates. See the [strip supplier](../develop/grid-strips-2026-09-27.md)
and [reproduction guide](REPRODUCE.md).

**Cuts along the odd side.** For each of the ten residues $a$ modulo
10, cut at all interior seams parallel to the even side with seam
index congruent to $a$. Every interior strip width is 10 and both
endpoint widths are at most 10. Since $B$ is odd and all seams have
the same parity, exactly one endpoint width is odd, the other even.
If there is no cut, $B\le10$ and there is just one odd strip.
With the other side $A$ even, an even strip width $w$ has cap $Aw/2$,
and an odd width has cap $(Aw+g(A))/2$. Thus the total cap for each
partition is exactly $F$. Each partition costs at least $q$ crossing
edges, and the ten seam families are disjoint and exhaustive along
$B$. Summing gives $10q\le u$.

**Cuts along the even side.** Use residues $a\in\{0,2,4\}$ modulo 6.
Every strip width is even, bounded by 6, with interior widths 6.
For widths $w_i$ summing to $A$, since $B$ is odd the sum of caps is
$$
F+\left\lfloor A/3\right\rfloor
       -\sum_i\left\lfloor w_i/3\right\rfloor .
$$
Only the first and last strips can have a nonzero remainder modulo 3.
If there is a cut, those remainders are $a\bmod3$ and $(A-a)\bmod3$,
so the correction is one exactly when $a\bmod3>r$ and zero otherwise.
If there is no cut, the correction is zero (and the corresponding
test is false for positive even $A$ with this residue set). The sum
of corrections over all three residue families is exactly $2-r$.
Their disjoint seam sets exhaust the even seams along $A$; hence
$3q\le v_e+\delta$. Combining the two orientations gives the theorem.

For any sub-quorum coloring whose class count exceeds $F$ by $d\ge1$,
Sahbi's representative construction has $q=d$. It must therefore have
at least $13d-\delta$ edge-containing classes, and at least $10d$
matching representatives parallel to $B$. The full target bound
already holds for candidates with $|M|\le12-\delta=10+r$, or
$|T|\ge F-11+\delta=F-9-r$, since
$12q\le F-|T|+\delta$. These are sufficient rejection criteria;
they do not show that every candidate meets them.

## Complementary wider-period bounds

When $A\ge10$, use the five even residues modulo 10 on the $A$ side
instead. The restriction is again over even-width strips but the cap
corrections need not vanish. Across all five partitions, exactly
$A/2-4$ full width-10 strips occur: their starts are all the even
indices from 0 through $A-10$. Every shorter even width 2, 4, 6, 8
occurs twice, once at a first endpoint and once at a last endpoint.
Consequently the total cap overhead is
$$
E_5=5\lfloor A/3\rfloor-
      3(A/2-4)-2(0+1+2+2)=\frac{A-10r+12}{6}.
$$
Thus $5q\le v_e+E_5$, yielding
$15q\le |M|+E_5$ with the odd-side bound. The new estimate is
complementary to the constant-overhead inequality, not uniformly stronger.

For $A\ge6$ and odd $B\ge5$, instead use the three **odd** residues
$1,3,5$ modulo 6 along the even side. Each partition has two odd
endpoint widths $w_1,w_2$ in $\{1,3,5\}$ and any interior widths 6.
Because both endpoint rectangles have odd sides, their exact score is
$(Bw_i+\max(g(B),g(w_i)))/2=(Bw_i+g(B))/2$:
$g(B)\ge3$ and $g(w_i)\le3$. If there are $t$ interior width-6 strips,
then $A=6t+w_1+w_2$, $g(A)=2t+g(w_1+w_2)$. The total cap overhead is
$g(B)-g(w_1+w_2)/2$. Across the three partitions the sum of
$g(w_1+w_2)/2$, denoted $S$, is respectively $3,5,4$ for
$A\bmod6=0,2,4$. To see the count, the possible sums are 6 for
each residue when $A\bmod6=0$; 2 once and 8 twice when it is 2;
4 twice and 10 once when it is 4. Thus $S=3+r$ for $r=A\bmod3$.
Summing gives
$$
3q\le v_o+3g(B)-S .
$$
Combining with the ten odd-side residues and the earlier three even
residues gives
$$
16q\le |M|+3g(B)-1-2r.
$$
Combining instead with the five even residues when $A\ge10$ gives
$$
18q\le |M|+E_5+3g(B)-S .
$$
These inequalities imply weighted coefficients $15/16$ and $17/18$
with explicit side-length-dependent additive terms. They can improve
the rejection bound for high excess but do not supersede the 12/13
bound's constant additive correction for small excess. In every case
the disjoint seam families used in the combined inequality count an
edge at most once. No assumption is made about the distribution of
matching edges within a color class beyond the representative reduction.

Finally, for $A\ge10$ use all ten residues modulo 10 on the even side,
the five even and the five odd. Across the odd-residue partitions
there are $A/2-5$ full width-10 strips, starting at the odd indices
from 1 through $A-11$. Each odd endpoint width 1, 3, 5, 7, 9 occurs
twice. For odd $B\ge5$, $g(B)\ge3$ dominates all five endpoint
values. Each such endpoint strip contributes $g(B)/2$ above half
area; a full width-10 strip contributes 2. Subtracting five copies
of $g(A)/2$ gives the total odd-residue overhead
$$
E_o=5g(B)+2(A/2-5)-5g(A)/2
   =5g(B)+(A-10r-60)/6 .
$$
Hence $5q\le v_o+E_o$. Taking all ten residues on the odd side and
all ten on the even side proves
$$
\boxed{20q\le |M|+5g(B)+(A-10r-24)/3.}
$$
This is a $19/20$ weighted coefficient with an explicit additive
boundary term, while the theorem's $12/13$ bound still has a constant
additive term independent of dimensions.

The same counting gives a future-width implication without additional
strip calculations. If exact caps are available for **all** widths
through $2k$, for even $A\ge2k$ and odd $B$, then using all $2k$
residues along both axes yields $4kq\le |M|+E_{\rm all}$ with
$$
E_{\rm all}=(A-2k+1)g(2k)/2
 +\sum_{\substack{1\le j<2k\ j\text{ even}}}g(j)
 +\sum_{\substack{1\le j<2k\ j\text{ odd}}}\max(g(B),g(j))
 -k g(A).
$$
Here all full-width strips occur $A-2k+1$ times (one for every start);
every smaller width occurs twice at endpoints. Along the odd side
every even-period residue family has exactly one odd strip and
therefore zero correction. This is conditional on the specified strip
caps; it produces no new width certificate.

When either side is at most 11 the existing exact strip results already
establish $|T|+|M|\le F$; the additional finite-width inequalities above
are therefore primarily relevant beyond that independently solved range.

## Reproducibility and scope

These arguments use exact integer strip caps and count every seam once.
They are independent written consequences of the existing all-length
suppliers, not an extrapolation from finite controls. The exact
[residue checker](../develop/verify_grid_mixed_parity.py) recomputes the
original two-orientation formula and the cap sums for all congruence
families. Its compact output is in
[grid-mixed-parity.json](../output/grid-mixed-parity.json).
The finite check is corroborating evidence only. No global optimum,
historical priority, wider strip certificate or Lean claim is made.
