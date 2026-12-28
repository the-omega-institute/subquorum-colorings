# Exact extremal dissociation and star-forming numbers over connected Heawood covers of every degree

## Theorem and scope

Let B(k) be the maximum of beta_2(G) over all connected k-sheeted graph covers G of the Heawood graph. Let T(k) be the corresponding maximum of SF_2(G), the upper minimal two-star-forming number. Then

    B(1)=7,                     T(1)=8,
    B(k)=T(k)=floor(42k/5)-1   if k>=2 and k==3 mod 5,
    B(k)=T(k)=floor(42k/5)     otherwise, for k>=2.          (1)

This is an exact infinite-family extremal envelope, not a claim that every cover attains it. The covers attaining (1) can be constructed connected in every positive degree. More strongly, for every k>=2, every k-sheeted Heawood cover, including disconnected ones, satisfies SF_2<=B(k), and the displayed bound is attained by a connected cover.

The immediately preceding fiber-ceiling theorem supplies the upper bound for beta_2, including the strict deficit in residue 3 modulo 5. The previous [full degree-three classification](HEAWOOD_TRIPLE_COVERS.md) is not needed here. The new lower construction uses five explicit connected base witnesses and an indefinitely repeatable five-sheet gluing operation.

Source definitions and suppliers are the protected `CUBIC_STAR_FORMING_GAPS.md` (blob 7cbe3ee195a722766de6f53e10630186286f54b6; Heawood beta_2=7 and SF_2=8), `SHARP_REGULAR_BIPARTITE_GAP.md` (blob f849002c3efe18208ea338522db2492be44d0013; cubic compensation), and the [Heawood fiber-ceiling proof](HEAWOOD_FIBER_CEILING.md) merged in [#8](https://github.com/the-omega-institute/subquorum-colorings/pull/8), main merge `8998569f2e398c4d0eaa023051c19e2fa96d75cc`, source blob `16c358b77c1f7bbe7d6964f9ea7fea635cbd5a51`. The original project studies the largest connected cubic gap; here the maximum of the two parameters separately is settled only within the Heawood-cover family. No claim about minimizing beta_2 or maximizing the gap over all covers at arbitrary degree follows.

## 1. Local fiber feasibility and an explicit deterministic construction

Use the nonzero binary vectors 1,...,7 for points and also for line normals. The flag (p,l) is an edge iff the parity of p AND l is zero. Sort the 21 flags lexicographically in (p,l), with edge indices starting at zero. The lifted vertices above a base vertex v carry labels 0,...,k-1.

Choose integer selected-fiber sizes s_v in [0,k]. Declare sheet labels 0,...,s_v-1 selected. For a base edge e={v,w}, let x_e be the desired number of selected-selected lifted edges. The necessary local inequalities are

    max(0,s_v+s_w-k) <= x_e <= min(s_v,s_w),
    sum_(e incident v) x_e <= s_v.                           (2)

The first line is exact because the lifted edges over e form one perfect matching between the k vertices in the two fibers. The second line states that each selected vertex may have at most one selected neighbor.

These conditions are also sufficient to realize a dissociation set on some k-sheet cover, prior to connectivity. Process edges in lexicographic order. At each endpoint v reserve the next x_e as-yet unused selected labels, and pair these reserved labels across e in increasing order. The second inequality ensures no selected label is reserved more than once at its base vertex. There are s_v-x_e still available selected labels at v and k-s_w outside labels at w; the first inequality guarantees enough outside labels. Pair those selected labels with outside labels at the opposite endpoint, in increasing order, and symmetrically pair the other endpoint's remaining selected labels. Any remaining outside labels on each side are equal in number k-s_v-s_w+x_e, and can be paired arbitrarily. This constructs one permutation matching over each base flag independently. All lifted vertices have the correct local incidence, and selected vertices have selected degree at most one. Thus (2) is sufficient for a cover without requiring a connected choice of matchings.

For the present extremal witnesses we take

    x_{vw}=s_v+s_w-k >=0,

so there are *no outside-outside edges*. Consequently the final outside-outside pairs are absent and all available outside labels are used exactly once over each edge. Use the deterministic increasing-order allocation just described.

The following table gives the selected-fiber vectors for five base covers. The first seven entries are for points, the next seven for lines, both in label order.

| k | point counts | line counts | selected cardinality |
|---:|---|---|---:|
|2|2,2,2,1,1,1,1|1,1,1,0,1,1,1|16|
|3|2,2,2,2,1,1,2|2,2,1,1,2,2,2|24|
|4|2,2,2,3,3,3,3|2,2,2,3,2,2,2|33|
|5|3,3,3,3,3,3,3|3,3,3,3,3,3,3|42|
|6|2,4,4,4,4,4,4|3,4,3,4,3,4,3|50|

For all rows, direct substitution into the 21 base edges checks every condition in (2), and the selected counts sum to the stated cardinality. For k=5, every flag has exactly one selected-selected pair, two selected-outside pairs and two outside-selected pairs, with no outside-outside pair. Each of the five displayed counts equals the desired extremal bound in (1).

## 2. Connectedness of the finite bases

A direct finite connectedness certificate can be given using the same voltage gauge as the preceding triple-cover theorem. In the lexicographically ordered base flags take the spanning tree with indices

    0,1,2,3,4,5,6,7,8,9,12,15,18,

and cotree indices

    10,11,13,14,16,17,19,20.

An edge's permutation sends its point sheet index to its line sheet index. Relabel each vertex's sheet coordinates by h_v, keeping point 1's relabeling the identity and propagating on the tree via h_l=h_p s_e^{-1} or h_p=h_l s_e. The tree permutations then become identity, and the transformed cotree permutations are h_l s_e h_p^{-1}. The cover is connected if these permutations generate a transitive action on the k sheets. This follows directly because lifted tree components are indexed by sheets and the normalized cotree edges connect those components according to the sheet permutations and their inverses.

For the deterministic sorted port allocation of Section 1, the following explicit normalized cotree permutation is a full k-cycle for each k from 2 through 5. The index j is zero based within the displayed list of eight cotree flags.

| k | j | permutation, as images of 0,...,k-1 |
|---:|---:|---|
|2|2|1,0|
|3|6|2,0,1|
|4|1|3,0,1,2|
|5|7|2,3,4,0,1|

For k=6 no single cycle is needed. The following normalized permutation images suffice:

| j | permutation |
|---:|---|
|0|4,1,2,3,0,5|
|3|5,2,1,3,0,4|
|5|1,3,4,5,2,0|
|7|2,5,3,0,1,4|
|1|0,2,5,1,4,3|

Starting at sheet 0, j=0 reaches 4, j=3 reaches 5, j=5 reaches 1, j=7 reaches 2, and applying j=3 followed by j=1 reaches 3. These reach all six sheets. Thus each base cover is connected. The permutations in the table are reproducible by the explicitly prescribed sorted port allocation and tree gauge; the companion replay verifies every listed image independently from the graph adjacency, as well as literal breadth-first connectivity.

## 3. Adding a five-sheet saturated block while preserving connectivity and every selected degree

Suppose a connected k-sheet Heawood cover G already has a dissociation set D with no outside-outside edges. Take its disjoint union with the above connected five-sheet base cover G_5 with its fixed dissociation set of size 42. They together form a (k+5)-sheet cover of the same base, initially disconnected.

Choose an edge in G. Order its endpoints (point, line); its two selected/unselected labels give one of the three types SS, SO, OS since outside-outside edges are absent. In G_5, over the very same base edge choose a lift of the same ordered type. Such an edge always exists by the per-flag counts (1,2,2) proved for G_5.

Write those two lifted edges as p--l in G and p'--l' in G_5. Delete them and add the crossed edges p--l' and p'--l. This swaps two entries in the permutation matching over that one base flag. All other edge matchings are unchanged. Thus the new graph is still a (k+5)-sheet cover. The new edges lie between previously disjoint components, so they cannot introduce a multiple edge. Because corresponding endpoints on both sides have the same selected/unselected status, every vertex retains exactly the same number of selected neighbors. The union D union D_5 is still dissociation, and no outside-outside edge has been created.

To justify connectedness, every base edge of the Heawood graph belongs to a six-cycle. Given a flag (p,l), choose another point q on l and a point r outside l. The lines pq=l, qr, rp are distinct, and give the required six-cycle. In any finite cover, the preimage of a simple base cycle is a disjoint union of cycles: each vertex above a base cycle vertex has exactly one lifted continuation in each of its two cycle directions. Hence every lifted edge above that cycle belongs to a cycle. In particular each of the two deleted edges is nonbridging in its respective connected cover. Their deletions leave the two components individually connected; the two new cross edges join them. The switched cover is connected.

Therefore the operation adds five sheets and exactly 42 selected vertices, preserving dissociation, the no-outside-outside property, and connectedness. This is a general graph argument, not a finite test of repeated gluing.

## 4. Exact dissociation envelope

The previously proved general fiber inequality gives beta_2<=floor(42k/5) for every cover. In residue k=3 mod5 it improves by one. The Heawood base k=1 has beta_2=7.

Every k>=2 can be written uniquely as k=k0+5r with k0 in {2,3,4,5,6} and r>=0. Start from the corresponding connected base witness, and perform the switch of Section 3 exactly r times. The resulting connected k-sheet cover contains a dissociation set of size

    d(k0)+42r.

The proposed upper envelope B(k) increases by exactly 42 when k increases by five, preserving the same correction in residue 3. The base table has d(k0)=B(k0) for all five residues. Hence d(k0)+42r=B(k), and all these upper bounds are attained by connected covers. This proves the beta_2 part of (1).

## 5. Exact star-forming envelope as well

First, any maximum dissociation set D in a graph is an inclusion-minimal two-star-forming set. An outside vertex x which has no two-star with two vertices of D would have at most one selected neighbor, and any unique selected neighbor would be selected-isolated. Adding x would preserve induced maximum degree at most one, contradicting maximality. Thus D forms. Removing any selected vertex v leaves v with either no selected neighbor or a unique neighbor that is now selected-isolated, so v is not covered. Every single deletion fails, and monotonicity of formation proves inclusion-minimality. In particular beta_2<=SF_2.

For a cubic bipartite graph of order 14k the protected compensation inequality reads

    7 SF_2 <= 42k + 2 beta_2.

For k>=2 use beta_2<=B(k) from the universal fiber ceiling. The deficit

    delta_B(k)=42k-5B(k)

is respectively 0,2,4,6,3 in residues 0,1,2,3,4 modulo 5. Thus delta_B<=6, giving

    7 SF_2 <= 7 B(k)+delta_B(k) < 7(B(k)+1).

Since SF_2 is an integer, every such cover satisfies SF_2<=B(k). The connected dissociation witnesses from Section 4 have beta_2=B(k), so also SF_2=B(k). Therefore the same envelope is exact for the maximum SF_2 among connected covers. The k=1 exception has SF_2=8 by the existing direct Heawood proof.

The argument does not assert SF_2=B(k) for every higher cover: only the universal upper bound and equality for the constructed extremal covers. Nor does it optimize SF_2-beta_2: extremal-value witnesses deliberately have zero gap for k>=2.

## 6. Exact replay

The companion [stand-alone standard-library script](../scripts/check_heawood_extremal_covers.py) builds the five base witnesses from the fiber table and sorted allocation. It checks all lifted adjacency rows, all selected induced degrees, the absence of outside-outside edges, the exact selected cardinalities, literal connectivity, and the normalized cotree permutation certificate. It also verifies the per-edge type distribution of the five-sheet block and constructs one explicit six-cycle through every base edge.

As independent finite controls of the general composition, it performs twenty successive joins for each base residue (100 connected covers, every degree 7 through 106), verifying 79,100 lifted vertices and 118,650 lifted edges, exact selected counts, and the no-outside-outside property. The full infinite theorem follows from the explicit local allocation, transitivity certificates, general nonbridge switch and the protected upper inequalities; it does not depend on checking further degrees.

The [recorded exact output](../output/heawood-extremal-cover-envelope.json) contains every base matching and all composed degree values. Reproduce with `python3 scripts/check_heawood_extremal_covers.py`. Independent mathematical review passed the local allocation inequalities, finite transitivity certificates, nonbridge edge switch, residue induction, compensation argument, and minimal-forming proof. No external priority, general cubic-gap optimum, or graph-level Lean proof is claimed here.
