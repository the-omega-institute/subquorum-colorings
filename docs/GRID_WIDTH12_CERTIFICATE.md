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

## Reproduce

The deterministic endpoint vectors are regenerated from the existing
C++ source, rather than adding two >100-MB text vectors to the repository.
See `develop/verify_width12_certificate.py` for full independent checking
and pinned supplier/content digests. The finite outputs and vector
hashes are provided in [width12-certificate.json](../develop/width12-certificate.json).
