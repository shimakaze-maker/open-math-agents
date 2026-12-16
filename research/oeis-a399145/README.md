# No triple crossings for vertex-aligned regular polygons (OEIS A399145)

**Statement.** Inscribe one regular polygon of each size 3 through n in a common circle, with a common vertex. No three sides from distinct polygons meet in the relative interiors of all three sides. In particular the number of distinct proper crossings is
\[
2\sum_{3\le p<q\le n}\bigl(p-\gcd(p,q)\bigr).
\]
This addresses the vertex-aligned [OEIS A399145](https://oeis.org/A399145).

This AI-assisted research note is posted for independent review in [@shimakaze-maker’s research repository](https://github.com/shimakaze-maker/open-math-agents). Its finite part is checked by exact rational arithmetic. It is not a Lean formalization or an announcement of priority.

## 1. The six gaps

Normalize the circumference to 1. If three distinct chords have a common interior point, their endpoints pairwise alternate. No endpoints coincide: two distinct chords sharing an endpoint cannot also intersect in their interiors. The three short arcs associated with the sides have lengths 1/p, 1/q, 1/r, for three distinct integers at least 3. Their lengths sum to at most 1/3 + 1/4 + 1/5 < 1, so cut the circle outside their union. On the resulting interval the three arcs pairwise overlap without containment. They have a common interior, their order of left endpoints is also their order of right endpoints, and their endpoints may be written A,B,C,D,E,F in order, with chords AD, BE, CF.

Let g1,...,g6 be the successive positive circular gaps, g6 wrapping from F to A. The three widths are w1 = g1+g2+g3, w2 = g2+g3+g4, and w3 = g3+g4+g5. They are three distinct positive reciprocals of integers at least 3. All gaps are rational because the polygons share a vertex: each endpoint has angle a rational multiple of a turn measured from that vertex.

We apply [Poonen and Rubinstein, *The number of intersection points made by the diagonals of a regular polygon*, Theorem 4 and Tables 3–4](https://math.mit.edu/~poonen/papers/ngon.pdf). In the classification, permute the alternating triples (g1,g3,g5) and (g2,g4,g6) within themselves, and allow their exchange. The cases are the trivial family (equal alternating multisets), four affine families, and 65 sporadic rows.

## 2. A complete finite exclusion

The trivial case cannot occur: g6 exceeds each of g1, g3, g5. If g6 ≤ g1 then 1 = g6+w1+w3−g3 < 2w1+w3 ≤ 1; if g6 ≤ g5 the argument is symmetric. If g6 ≤ g3, use 1 = w1+w2+w3−g2−2g3−g4+g6 < 1.

In an affine family and a fixed interleaving, discard it if a constant width is not an allowed reciprocal. The maximum of the nonconstant widths is piecewise affine. Its minimum over the closure of the allowed parameter interval occurs at an endpoint or a pairwise intersection of the width lines. The [exact checker](check_a399145.py) verifies in every remaining interleaving that this minimum is at least 1/6. Thus some nonconstant width must be one of 1/3, 1/4, 1/5 or 1/6. Solving those finitely many linear equations and substituting back gives no three distinct admissible widths. This is an exhaustive reduction over the full parameter intervals, not a sample of polygon sizes.

Over all 65 sporadic rows and their interleavings, the checker finds just one candidate up to reflection:
\[
(g_1,\ldots,g_6)=(1/10,1/12,1/15,1/20,13/60,29/60),\qquad
(w_1,w_2,w_3)=(1/4,1/5,1/3).
\]
The starting endpoints of the square and triangle sides differ by g1+g2 = 11/60. With a common vertex, any difference between a square and a triangle vertex is in (1/12)Z modulo 1, since their angle grids have steps 1/4 and 1/3. But 11/60 is not in (1/12)Z. Reflection only changes the sign of this obstruction when using the corresponding endpoints. This eliminates the last case.

## 3. Counting crossings

For p < q, both open arcs cut off by a side of the p-gon have length greater than 1/q. Each contains a q-gon vertex. Its convex boundary therefore meets the supporting line in two points on the circular chord. A meeting at a chord endpoint is precisely a common vertex and is not a proper crossing. Each common vertex contributes two such excluded incidences, one for each adjacent side of the p-gon. The vertex grids have exactly gcd(p,q) common vertices, so the pair contributes 2p−2gcd(p,q) proper crossings. Since no three distinct polygons meet in a proper crossing, summing over pairs counts each point once.

## Reproduce

Run: python3 -B check_a399145.py

The checker uses only the Python standard library and fractions. It reports no candidate in any affine family, one sporadic candidate up to reflection, and the incompatible endpoint separation 11/60. The published chord classification supplies the completeness of the families and rows; the checker verifies their application here.
