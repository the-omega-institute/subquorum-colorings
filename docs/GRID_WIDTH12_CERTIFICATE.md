# Exact width-12 grids and an eleven-twelfths mixed-direction bound

This note extends the archived exact strip certificates in
[develop/grid-strips-2026-09-27.md](../develop/grid-strips-2026-09-27.md).
The proof uses exactly the existing finite-frontier specification, with
the independently written local-transition implementation as a second
reconstruction. It is a computer-assisted width-specific result, not an
arbitrary-width proof or a claim of external priority.

## Width 12

For each positive integer n, the target formula simplifies to

    F(12,n) = 6n + 2 [n is odd].

Indeed, its first term is six times the sum of ceil(2n/3) and floor(n/3), which is 6n.
Its second is 8 ceil(n/2) + 4 floor(n/2).
Sahbi's periodic dissociation selection attains this value.

Use the existing frontier labels and doubled weights described in the
prior strip proof. For width 12, the complete reachable max-plus vectors
satisfy

    V_17(s) = V_15(s) + 24

entry-by-entry, with exactly 7,073,108 reachable states at both endpoints
and identical support. No scalar-only periodicity inference is used.
The initial terminal optima at lengths 1 through 16 are respectively

    8,12,20,24,32,36,44,48,56,60,68,72,80,84,92,96.

The row transfer Phi is independent of the length and
Phi(V+c)=Phi(V)+c. Therefore for every n>=15,

    V_(n+2) = V_n + 24.

The exact terminal optimum consequently increases by 12 every two rows.
The closed formula has the same recurrence, and the initial values agree.
Thus all positive lengths satisfy

    beta_2(P_12 × P_n) = psi_sq(P_12 × P_n) = Omega(P_12 × P_n) = F(12,n).

This is a complete width-specific proof by homogeneity and an exact
full-vector translation, using the existing representative reduction and
lower construction.

## Even grids

Combine this with the verified strip caps for even widths 2,4,6,8,10.
For positive even sides m,n, define q=|T|+|M|−mn/2.
Cut each axis in turn at all internal even seams congruent to r modulo 12,
where r∈{0,2,4,6,8,10}. Restriction preserves feasibility and discards
exactly c_r matching edges. Each strip has even width at most 12 and
therefore cap half its area. Hence q≤c_r in each of the six partitions.
Summing in both directions yields

    6 q ≤ H_even, 6 q ≤ V_even, 12 q ≤ |M|,

or equivalently

    |T| + (11/12)|M| ≤ mn/2.

Consequently a positive excess d requires at least 12d edge-containing
color classes; the half-area bound follows whenever |M|≤11, or
|T|≥mn/2−10. For the final claim, 12q≤|M|=mn/2−|T|+q implies
11q≤mn/2−|T|. This strictly improves the earlier nine-tenths estimate
without claiming coefficient one.

The general cut averaging argument is the previously recorded conditional
theorem; the new mathematical premise is the exact all-length width-12
certificate. We do not recount the cut averaging argument as a separate
new discovery.

## Mixed-parity consequences

For an even side A and an odd side B, put g(w)=w−2 floor(w/3),
r=A mod 3, and F=(AB+g(A))/2. The existing mixed-parity cut
calculation has a useful new simplification at period 12.

Along the odd side, the twelve seam residues modulo 12 each produce
exactly one odd strip and all other strips even. Their total cap is
always F, so 12q≤u, where u counts matching edges parallel to B.
Along the even side use the six even residues modulo 12. The only
nonzero remainders modulo 3 occur at first and last strips. Their
total overhead is at most 2(2−r), with equality for A≥12: each residue modulo 3 occurs twice among
the six even residues. Therefore

    18q ≤ |M| + 2(2−r),

or |T|+(17/18)|M|≤F+(2−r)/9. This improves the previous
constant-overhead 12/13 bound; it is exact coefficient 17/18 when r=2.

For A≥12 and odd B≥11, every smaller-width odd endpoint has
g(w)≤5≤g(B). Use all twelve residues on the even side, as in the
existing complementary period theorem. The total overhead is

    E = 2(A−11) + (2+2+2+4+4) + 6g(B)−6g(A)
      = 6g(B)−8−4r,

because the interior width is 12, g(12)=4, and
g(A)=(A+2r)/3. Combining the twelve residues along both axes gives

    24q ≤ |M| + 6g(B)−8−4r.

This gives a 23/24 coefficient with explicit boundary correction
independent of A. For smaller sides the full exact strip equality
already applies. These are direct consequences of the established
mixed-parity restriction and the new width-12 equality, rather than
a claim of a general mixed-parity solution.

## Odd-by-odd consequences

For odd positive sides A,B with A,B≥13, put h=max(g(A),g(B)),
F=(AB+h)/2 and q=|T|+|M|−F. Cut along A at every internal seam in each
of the twelve residue classes modulo 12, and repeat along B. The sum
of the strip caps for each partition bounds its restriction.

Across the twelve A-partitions, every contiguous interval of width
12 occurs exactly once (its left endpoint determines its residue,
including residue zero), for A−11 full-width strips. Each endpoint
width w=1,…,11 occurs exactly twice, once at each end. All even
widths contribute a doubled cap correction g(w), and the even
endpoint widths 2,4,6,8,10 have correction sum 14. Since B≥13 is odd,
g(B)≥5≥g(w) for each odd endpoint width w≤11; each of the six
odd endpoint widths contributes g(B). Thus the sum of doubled cap
corrections is 4(A−11)+28+12g(B). Subtract the global doubled
correction 12h and divide by two. The total excess of the twelve
partition caps over 12F is

    E_A = 2A−8+6g(B)−6h.

The swapped count yields E_B=2B−8+6g(A)−6h. Every matching edge is cut
at most once across all 24 partitions, because each internal seam
occurs in exactly one residue in its direction. Summation gives the
exact boundary-corrected estimate

    24q ≤ |M| + 2(A+B)−16−6|g(A)−g(B)|,

equivalently

    |T|+(23/24)|M| ≤ F + (A+B−8−3|g(A)−g(B)|)/12.

If one side is odd and at most 11, the earlier exact strip
certificates already give equality. This extends the width-12
corollary to both odd sides; it does not resolve the arbitrary-width
representative problem. Independent direct floor/ceiling replay
checked all 14,400 ordered odd rectangles with sides 13,15,…,251
and all 120 axis seam counts.

## Reproduce

The deterministic endpoint vectors are regenerated from the existing
C++ source, rather than adding two >100-MB text vectors to the repository.
See `develop/verify_width12_certificate.py` for full independent checking
and pinned supplier/content digests. The finite outputs and vector
hashes are provided in [width12-certificate.json](../develop/width12-certificate.json).
