# A nine-tenths mixed-matching bound from exact strips

[Grid overview](GRID_RESULTS.md) · [Reproduction](REPRODUCE.md)

**Status.** A written argument using the already certified all-length strip
equalities, with independently reconstructed finite transfer-vector premises.
It does not prove the general coefficient-one grid bound. The previous
residual-geometry proof of the five-sixths bound is unchanged.

## Cut averaging theorem

Let $m,n$ be positive even integers and let $(T,M)$ be a feasible
representative pair on $P_m\square P_n$, as in the grid overview. Write

$$
q=|T|+|M|-mn/2 .
$$

An edge of $M$ crossing a column seam $j$ joins columns $j$ and $j+1$;
analogously a row seam joins rows $j,j+1$. Index from 1. Let $H_{\rm even}$
and $V_{\rm even}$ be the numbers of horizontal and vertical matching edges
crossing even seams, respectively.

**Theorem.** Using the exact strip equalities for widths $2,4,6,8,10$,

$$
q\le \frac{\min(H_{\rm even},V_{\rm even})}{5},\qquad
|T|+\frac9{10}|M|\le\frac{mn}{2}.
$$

**Proof.** Fix one orientation, say column seams, and one even residue
$r\in\{0,2,4,6,8\}$ modulo 10. Cut at every interior seam $j$ with
$j\equiv r\pmod{10}$. All resulting strips have positive even widths in
$\{2,4,6,8,10\}$: interior widths are 10, and the first and last widths
are at most 10. If there is no seam, the original width is at most 10.

Restrict $T$ to each strip and keep only matching edges internal to it.
The restricted matching stays disjoint from the restricted singletons.
Each surviving singleton's occupied neighbors form a subset of its
original occupied neighbors, so feasibility is preserved. The other
dimension is even; by the existing strip theorem each restricted score
is at most half its strip area. Sum over the strips. If $c_r$ is the
number of matching edges crossing this partition's seams, then

$$
|T|+|M|-c_r \le mn/2,\quad\text{hence}\quad q\le c_r .
$$

The five residue classes of seams are disjoint, and their crossing-edge
counts sum to $H_{\rm even}$. Therefore $5q\le H_{\rm even}$. Cutting rows
instead gives $5q\le V_{\rm even}$. Horizontal and vertical matching edges
are disjoint subsets of $M$, so $10q\le |M|$. Rearrangement proves the
claimed bound. No choice of favorable representatives is required.

More generally, if exact even-strip caps are known for every width
$2,4,\dots,2k$, the same proof with the $k$ even residues modulo $2k$
yields $q\le\min(H_{\rm even},V_{\rm even})/k$ and coefficient
$1-1/(2k)$. Exactness for arbitrarily large initial families of even
widths would force the full coefficient-one bound for even grids.
This is a conditional implication, not a proof of new strip equalities.

For a sub-quorum coloring use Sahbi's existing representative
reduction: one edge for each edge-containing color class and a singleton
for each other color class. The representative score equals the number
of classes. Thus if the score exceeds $mn/2$ by an integer $d>0$, each
of the five even residue classes in *both* directions must carry at
least $d$ matching edges. In particular at least $10d$ color classes
contain an edge, improving the previous necessary $6d$ bound. If
$|M|\le9$ the half-area bound already holds. From
$10q\le |M|=mn/2-|T|+q$ we also get $9q\le mn/2-|T|$, so the full
bound holds when $|T|\ge mn/2-8$.

## Per-instance cut certificate

For a fixed pair and an axis of even length $L$, let $c(j)$ be the
number of matching edges crossing seam $j$, extended by $c(0)=0$.
The cheapest partition into even widths at most 10 can be computed by

$$
D(0)=0,\qquad
D(i)=\min_{\substack{j=i-2,i-4,\ldots,i-10\\j\ge0}}
\{D(j)+c(j)\}\quad (i=2,4,\ldots,L).
$$

By induction this charges exactly the internal seams of each partition,
once each: choosing the last strip $[j+1,i]$ adds $c(j)$ to the best
prefix. The same restriction argument proves $q\le D(L)$. Apply along
both axes and take the smaller result. Each of the five residue cuts is
an allowed partition, so this criterion is at least as strong as the
best residue template. It is an exact candidate rejection test, not a
general complexity or optimum claim.



## Strengthened per-instance certificate: endpoint promotion

The earlier restriction discards both endpoints of each cut edge. A strip
can sometimes recover one or both of those vertices as singleton
representatives, without changing any retained representatives.

Use zero-based coordinates, and a half-open strip interval $I=[j,i)$
of width at most 10 along the chosen axis. Retain $T_I=T\cap I$
and $M_I$, the matching edges internal to $I$. Let
$O=T_I\cup V(M_I)$ and let $C$ consist of the endpoints inside $I$
of matching edges whose other endpoint lies outside $I$.
These endpoints lie in the two boundary columns of the strip (one
column if its width is one). For $v\in C$, write
$d(v)=|N_I(v)\cap O|$.

**Exact local gain.** Keeping all retained representatives, a set
$U\subseteq C$ can be promoted to additional singleton representatives
if and only if
$$
d(v)+|N_I(v)\cap U|\le1\qquad(v\in U).
$$
The original singleton constraints are automatically preserved: the
occupied set $O\cup U$ is contained in the original occupied support,
and restriction cannot add neighbors. Disjointness from the retained
matching also holds, so the displayed tests are precisely the new
singleton requirements. Let $G(j,i)$ be the maximum cardinality of such
a promotion set. We optimize only within this retention rule, not
over arbitrary replacement of strip representatives.

Each transverse row has at most two candidate vertices. Encode
the selected subset by a two-bit mask, or one bit for width one,
fixing missing candidate bits to zero. A dynamic-programming state
$(a,b)$ records previous and current row masks and the greatest
number of chosen vertices attained with those masks, with earlier
rows already checked. Start with previous mask zero and any allowed
first mask, recording its population count. On appending next mask
$c$, each selected bit of $b$ has all its possible new neighbors
determined: its same-column bits in $a,c$, plus the other bit of
$b$ if the strip width is exactly two, and the fixed occupied
neighbor count $d(v)$. Test that the sum is at most one, shift to
$(b,c)$, add the population count of $c$, and maximize over equal
states. A final zero next mask checks the bottom row. This uses at
most 16 states and four possible transitions per row and computes
$G(j,i)$ exactly: each feasible set has a unique row-mask sequence,
and every accepted sequence checks each promoted vertex once.

**Exact partition certificate for any parity.** Let $L$ be the length
of the cut axis and $H$ the other side. Write $c(j)$ for the crossing
edge count at seam $j$, with $c(0)=0$, and $F(w,H)$ for the exact
cap of a strip of width $1\le w\le10$. For any admissible partition
the promoted strip representatives are feasible *within each strip*;
they need not form a feasible union on the uncut grid. Both endpoints
of a severed edge may be promoted if they lie in different strips
and satisfy their separate tests. Summing the exact strip upper bounds
gives
$$
|T|+|M|-\sum_{\text{internal seams }j}c(j)
 +\sum_{\text{strips }[j,i)}G(j,i)
\le \sum_{\text{strips }[j,i)}F(i-j,H).
$$
Therefore define
$$
D(0)=0,\qquad
D(i)=\min_{\max(0,i-10)\le j<i}
 \{D(j)+c(j)+F(i-j,H)-G(j,i)\}.
$$
It follows that
$$
q=|T|+|M|-F(L,H)\le D(L)-F(L,H).
$$
Choose the final strip to prove the recurrence by induction on $i$;
the seam charge is paid exactly once at the left of each strip, and
the gain correctly depends on both boundaries. Negative costs are
harmless since indices always increase. For even-by-even rectangles,
one may restrict the widths to $2,4,6,8,10$: all caps are half-area
and cancel, giving the earlier recurrence with the improvement
$-G(j,i)$ added. With all widths 1 through 10 the cap-based recurrence
works for **all parities**, and includes every previously admissible
residue partition. Since $G\ge0$, it never weakens the old certificate
for the same allowed partitions. With fixed maximum strip width $w$,
a matching partner map and membership sets permit local scanning
of a strip in $O(Hw)$ time. The total work is $O(HLw^2)$ along an
axis, hence linear in the grid area for fixed $w$.

**Strict witness.** On a $12\times12$ grid use the following ten
matching edges (one-based coordinates, even-checkerboard endpoint
first):
$$
\begin{array}{lll}
(1,3)-(1,2)&(2,4)-(2,5)&(4,6)-(4,7)\\
(1,9)-(1,8)&(5,11)-(5,10)&(3,11)-(2,11)\\
(5,1)-(4,1)&(6,2)-(7,2)&(8,4)-(9,4)\\
(11,1)-(10,1)&&
\end{array}
$$
Take $T$ to be all black checkerboard vertices except the ten matched
black endpoints. The white endpoints have pairwise Manhattan distance
greater than two, so no singleton is adjacent to two occupied white
vertices. Thus the pair is feasible, with $|T|=62$, $|M|=10$, and
$q=0$. Each internal even seam $2,4,6,8,10$ on both axes crosses
exactly one matching edge. A partition into even widths at most ten
must make at least one cut, and a single-cut partition exists. Hence
the old best cut bound is 1 on both axes.

In any such partition the severed black endpoint can be promoted:
its own white partner lies in another strip, and pairwise white
separation precludes another occupied white neighbor. The promoted
black vertices are mutually nonadjacent. We can therefore recover at
least one singleton per cut edge, taking a single-cut partition to
cost zero. The sound inequality and the actual $q=0$ force the
new optimum to equal zero on both axes. This strictly strengthens
the candidate certificate; it is not a new global grid optimum.

The independent [promotion checker](../develop/verify_grid_endpoint_promotion.py)
compares the row-mask gain with direct subset enumeration and the
partition recurrence with exhaustive compositions. Its
[compact exact output](../output/grid-endpoint-promotion.json)
covers 600 feasible pairs, including mixed and both-odd parities,
23,194 local gain checks, 1,468 axis programs, 451 strict improvements,
and the exact witness above. The finite replay corroborates the
uniform argument; it is not its premise. No new strip equality,
full grid conjecture resolution or Lean formalization is claimed.

## Supplier evidence

The exact strip theorem is the full-vector transfer translation in
[the all-length proof](../develop/grid-strips-2026-09-27.md). The archived
width logs and two separate integer implementations are in
[the reproduction guide](REPRODUCE.md). At the pinned main source
48728b42d39ab3de5de251c61da5a404ec418a69 the five widths have period 2 and
doubled increments $4,8,12,16,20$, with starts $2,3,6,9,12$ respectively.
The finite readouts at the initial even lengths equal half the area.
The universal inference uses the all-length transfer induction, not an
extrapolation from the finite controls.

The proof refines the mixed-matching estimate using existing exact strip
suppliers; the full unrestricted target and optimality of the new
coefficient remain open. Attribution of the original conjectures and
representative framework remains with Sahbi; the existing proof and
collaboration byline are unchanged.

## Fresh reproducibility check

At the pinned source, the archive audit and both integer implementations
were rebuilt and run for widths 2, 4, 6, 8, 10 from the empty initial state.
All five checkers regenerated 30 finite readouts and both complete
certificate vectors, then independently reconstructed the endpoints from
the second program. The corresponding state counts are 18, 236, 3105,
40855 and 537561. The recorded evidence is
[strip-cut-bound.json](../output/strip-cut-bound.json).
The optional coordinate control `python3 develop/verify_grid_strip_cut.py`
checks 1200 feasible pairs, 25939 strip restrictions, and 2400 axis
dynamic programs. These controls do not replace the written universal proof.
