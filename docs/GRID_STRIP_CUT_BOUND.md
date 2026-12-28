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
