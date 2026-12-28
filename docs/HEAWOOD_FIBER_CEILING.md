# A fiber-integrality obstruction for all Heawood covers

## Main result

For every k-sheeted finite graph cover G of the Heawood graph, regular or not, the dissociation number satisfies

    beta_2(G) <= floor(42k/5).

If k is congruent to 3 modulo 5, the sharper inequality holds:

    beta_2(G) <= floor(42k/5) - 1.

In particular every three-sheeted Heawood cover has beta_2<=24 and has **SF_2=24**, without any voltage or finite graph enumeration. This also covers nonregular degree-three covers, absent from the separate cyclic classification. The uniform all-k strict ceiling statement at k=3 mod5 is an infinite-family theorem; it does not give an exact beta_2 for general k.

There is a further exact necessary fiber-parity structure at the cubic ceiling in all residue classes, described below.

The source model is the same Heawood incidence graph used in protected main `docs/HEAWOOD_DOUBLE_COVER_GAIN.md` (blob ff0b4098c063a85b4f6032f343966f8388ea5138) and `docs/CUBIC_STAR_FORMING_GAPS.md` (blob 7cbe3ee195a722766de6f53e10630186286f54b6). The strong SF consequence uses the protected triangle-free pullback theorem in `docs/COVERING_PULLBACK_AND_CUBIC_SEARCH.md` (blob e558a0e03a30d399a554dafd51d7a8e476620b25) and the cubic compensation inequality in `docs/SHARP_REGULAR_BIPARTITE_GAP.md` (blob f849002c3efe18208ea338522db2492be44d0013). Those are existing suppliers.

## 1. Exact deficit equation on base fibers

Write H for the Heawood graph, with adjacency matrix A in point/line order and incidence matrix B over the integers (not over F2). Let G be a k-sheeted cover of H, and D a dissociation set of cardinality d. Its induced graph is a matching plus isolates. Let z denote its number of isolates and r the number of graph edges with both endpoints outside D.

The k-sheeted graph is cubic on 14k vertices and has 21k edges. The selected internal edge count is (d-z)/2. The number of cut edges is 3d-(d-z)=2d+z. Subtracting these two contributions from total edges gives

    delta := 42k-5d = z+2r >= 0.                         (1)

In particular d<=floor(42k/5).

For each base vertex v let s_v count selected lifts above v, z_v count selected isolates above v, and for each base edge e let r_e count its lifted edges with both endpoints outside D. Every lifted base edge is a matching between its k endpoint-fiber vertices, because the cover is locally bijective. If e={v,w}, the number of its selected-selected edges is exactly

    s_v+s_w-k+r_e.

This follows by partitioning the k matching edges into selected-selected, selected-outside, outside-selected, and outside-outside; the difference between selected-selected and outside-outside is s_v+s_w-k.

The total induced selected degree in the v fiber equals s_v-z_v, since selected degrees are zero or one. Sum the edge identity over its three base neighbors, obtaining

    2s_v + sum_{w~v} s_w = 3k - f_v,
    f_v := z_v + sum_{e incident v} r_e.                 (2)

Thus in vector form (2I+A)s=3k 1-f. All f_v are nonnegative integers and sum_v f_v=z+2r=delta. No regularity or voltage model for the cover was used.

## 2. Strict upper bound when k=5m+3

Suppose d=floor(42k/5)=(42k-1)/5. Then delta=1. By (1) there is exactly one selected isolate, r=0, so f is a single unit vector concentrated at its base vertex v. Point-line symmetry lets v lie in the point part.

Write p and l for the seven point-fiber and seven line-fiber selected counts. Equation (2) is

    2p+B l=3k 1-e_v,       B^T p+2l=3k 1.

The Fano plane axioms imply B B^T=2I+J: every point lies on three lines and every pair on one common line. Multiply the first equation by two and eliminate l via the second (also B 1=3 1), getting

    (2I-J)p=-3k 1-2e_v.

Let S=sum p. Summing this relation gives -5S=-21k-2, hence S=(21k+2)/5. With k=5m+3 the equation is componentwise

    p_v=3m+1,    p_u=3m+2 for u != v.

Choose any Fano line avoiding v (there are four). Its three points each have count 3m+2. The line equation now requires

    2 l_L = 3(5m+3) - 3(3m+2) = 6m+3,

contradicting integrality. Thus no dissociation set attains the ordinary ceiling. This proof is purely symbolic and applies to all covers, not only connected or regular covers.

## 3. SF_2 at degree three

For k=3 the improved bound is beta_2<=24. The protected Heawood minimal forming eight-set pulls back to a minimal forming set of size 24 in any three-sheeted cover by the triangle-free pullback theorem. Every such cover is cubic bipartite on 42 vertices. Apply the proved compensation inequality:

    7 SF_2 <= 3*42+2 beta_2 <=174 < 7*25.

Therefore SF_2=24 exactly. This includes disconnected covers, connected cyclic covers, and connected nonregular covers. It needs no finite computation in the degree-three graph family.

## 4. General fiber-integrality criterion and ceiling deficit patterns

In fact (2) exposes a simple exact parity constraint for every dissociation set in every covering degree.

Let J be the all-ones 7-by-7 matrix. Since A² has diagonal blocks 2I+J,

    (2I+A)^(-1) = (2I-A) diag((1/2)I-(1/10)J, (1/2)I-(1/10)J).

Multiplication verifies this inverse exactly, because (2I+A)(2I-A)=4I-A² has diagonal blocks 2I-J. Thus 10 times the inverse has entries 10 delta_uv-2 if u and v are on the same side, and 3-5A_uv on opposite sides. Let F_side and F_other denote sums of the f entries on the side of a given v and on its opposite side. Solving (2),

    10 s_v = 6k - 10 f_v + 2 F_side - 3 F_other
                         + 5 sum_{w~v} f_w.           (3)

Since F_side+F_other=delta=42k-5d, the constant term simplifies to

    6k+2F_side-3F_other = 5(F_side+3d-24k).

Consequently (3) is integer-valued exactly when

    F_side+d+sum_{w~v} f_w == 0 mod 2                  (4)

at every vertex of both base sides. Identify points/lines with the nonzero vectors of F2^3 as usual. Their incidence function in F2 equals 1+p·l. Let X_P be the XOR of point labels having odd f_v, and X_L the analogous XOR on the line side. Then for a point p,

    sum_{l~p} f_l == F_L + p·X_L mod 2.

Because delta+d is even by (1), condition (4) at all points is precisely p·X_L=0 for all nonzero p, i.e. X_L=0. The dual argument gives X_P=0. Thus the exact criterion is

    the unique rational solution of (2) is integral
    iff the XOR of odd-deficit labels on each side is zero.             (5)

This is an equivalence for the fiber-count linear system only. It does not assert that integral bounded fiber counts necessarily admit a dissociation set.

At the ordinary cubic ceiling d=floor(42k/5), delta is 42k mod 5:

| k mod 5 | delta | all nonnegative deficit vectors f whose fiber solution is integral |
|---:|---:|---|
| 0 | 0 | f=0 |
| 1 | 2 | f=2e_v for any base vertex |
| 2 | 4 | all even f (two unordered unit-pairs, repetition allowed), or four unit entries on one side at the complement of a Fano line |
| 3 | 1 | none |
| 4 | 3 | three unit entries forming a Fano line on one side |

To see the small-support classification, in one side a nonempty set of distinct nonzero vectors of size one or two never XORs to zero. A three-set has XOR zero exactly when it is a Fano line. A four-set XORs to zero exactly when its complementary three-set is a Fano line (all seven nonzero vectors XOR to zero). Applying these to the odd supports on each side proves the table. In particular delta=1 is impossible, recovering Section 2. When delta=2 or 3, every permitted deficit is supported on one side, so r=0 in any actual ceiling-attaining dissociation set: an outside-outside edge contributes to both sides of f. Thus such a set has respectively two isolates in one fiber or three isolates above a Fano line.

The table gives 1,14,119,0,14 algebraically integral deficit patterns respectively for residues 0,1,2,3,4; at delta=4, 105 even patterns and 14 four-set patterns. Fiber range bounds 0<=s_v<=k or actual lift constraints can further remove algebraically integral candidates, e.g. the known k=1 Heawood case. No sufficiency for realizability is claimed.

## 5. Reproduction

The companion [checker](../scripts/check_heawood_fiber_ceiling.py) uses exact integer matrix multiplication to verify the displayed inverse, then checks all weak compositions of delta=0,1,2,3,4 into 14 deficits against the XOR criterion and the five structural pattern counts. It also checks the affine symbolic k=5m+3 solution as constant and slope integer vectors (times 10) for all possible isolate fibers, including the noninteger opposite nonneighbor coordinates. The [exact recorded output](../output/heawood-fiber-ceiling.json) gives 392 matrix entries, 196 affine checks and 3,060 compositions. Reproduce with `python3 scripts/check_heawood_fiber_ceiling.py`. These are supplements to the written proofs; no enumeration of covers or numerical spectral approximation is used. No external priority, global connected cubic sharpness, or grid coloring result is claimed.
