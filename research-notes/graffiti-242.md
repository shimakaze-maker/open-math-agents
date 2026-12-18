# Graffiti.pc 242: a finite-state certificate for a diameter bound in trees

**Status:** AI-assisted candidate proof with a reproducible integer certificate; not a Lean formalization or an accepted submission. Shared by `@shimakaze-maker` for review. No priority claim.

[Original problem 242 (2007), Written on the Wall II, p. 140](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=140) asks for a total domination lower bound using average eccentricity. See also the [formalization tracking issue](https://github.com/google-deepmind/formal-conjectures/issues/8787).

## Result

For a finite tree T with at least two vertices, let A be its degree-two vertices and let H be the subgraph induced by their closed neighborhood. Let c(H) be its number of components (zero for the empty graph). For every total dominating set D and every nonempty simple path P in T,
`2|D| ≥ |V(P)| − 1 + c(H)`.
Choose a diametral path and a minimum D. Then `2γ_t(T) ≥ diam(T) + c(H)`. Since average eccentricity is at most the diameter, this implies the original bound. The stronger diameter bound attains equality on a path with 4r vertices for every r≥1: c(H)=1, the diameter is 4r−1, and γ_t=2r. Each chosen vertex can dominate at most two vertices, and choosing positions 2 and 3 in each consecutive block of four attains the bound.

## Proof

Root T at an endpoint of P. Encode a vertex with bits 1 (in D), 2 (degree two), 4 (in H) and 8 (in P). The possible low-bit masks are 0,1,4,5,6,7 because a degree-two vertex is itself in H. Write d,h,b for the Boolean membership indicators in D,H,P and h_p for the parent's H indicator (zero at the root). The weight of a vertex is `w=2d−b−h+h·h_p`. Exactly one vertex per H-component has h=1 and h_p=0, so the total weight is `2|D|−|V(P)|−c(H)`. We prove it is at least −1.

At each vertex at least one of its parent and children lies in D. The vertex lies in H exactly when it, its parent, or any child has degree two. Degree two means exactly one child at a non-root vertex and exactly two at the root. A path vertex has at most one path child, and a non-path vertex has none.

The checker below contains a table F of lower bounds on subtree weight, indexed by vertex mask and by the parent's low mask. `None` means the state is impossible. The local inequalities are `w + sum(F[child, vertex & 7]) ≥ F[vertex,parent]`, and the same with right side −1 at the root. The checker verifies both the impossibility entries and the inequalities for child lists of size at most three, conditioned on finite child entries.

For larger child lists in a real tree, retain a witness of each of the three flags “has a child in D”, “has a degree-two child” and “has a path child”, whenever present. Fill to three retained children if needed. This preserves all legality conditions and the local weight; the degree-two test is false for both the original and the reduced counts. All omitted children are off P, and all their finite table entries are nonnegative; the original sum is thus at least the reduced sum. Induction on subtree height now proves that every realized non-root state has a finite entry and that its subtree weight meets that entry. At the root the same argument proves total weight ≥−1. This is an induction over all finite trees, not a test of trees up to a size cutoff.

## Python 3 checker

```python
from itertools import combinations_with_replacement

X = None
masks = (0, 1, 4, 5, 6, 7)
F = [
    (6,0,6,0,X,X), (4,2,4,2,X,X), (X,)*6, (X,)*6,
    (7,7,8,8,8,0), (3,3,4,4,4,2), (3,3,4,4,4,4), (3,1,4,2,4,2),
    (2,-1,2,-1,X,X), (0,0,0,0,X,X), (X,)*6, (X,)*6,
    (2,2,3,3,3,-1), (0,-1,1,0,1,0), (-1,-2,0,-1,0,-1), (0,-1,1,0,1,0),
]
assert all(x is None or x >= 0 for row in F[:8] for x in row)
counts = []
for root in (False, True):
    count = 0
    for parent in ((0,) if root else masks):
        for v in (range(8,16) if root else range(16)):
            if (v & 7) not in masks:
                continue
            col = masks.index(v & 7)
            for k in range(4):
                for ch in combinations_with_replacement(range(16), k):
                    vals = [F[u][col] for u in ch]
                    if None in vals:
                        continue
                    if bool(v & 2) != (k == (2 if root else 1)):
                        continue
                    if bool(v & 4) != bool((v & 2) or (parent & 2) or any(u & 2 for u in ch)):
                        continue
                    if not ((parent & 1) or any(u & 1 for u in ch)):
                        continue
                    if sum(bool(u & 8) for u in ch) > bool(v & 8):
                        continue
                    w = 2*bool(v & 1) - bool(v & 8) - bool(v & 4) + bool(v & parent & 4)
                    rhs = -1 if root else F[v][masks.index(parent)]
                    assert rhs is not None and w + sum(vals) >= rhs, (v, parent, ch, rhs)
                    count += 1
    counts.append(count)
assert counts == [3558, 358], counts
print("Checked non-root and root transitions:", counts)
```
