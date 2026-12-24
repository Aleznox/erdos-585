# Erdős #585 — a(18) ≥ 62

`a(n)` is the maximum number of edges in a simple graph on `n` vertices
with no two edge-disjoint cycles on the same vertex set (OEIS A402994).
Erdős #585 asks for the asymptotic order of `a(n)`, which is open.

## Claim

**a(18) ≥ 62**, by the explicit graph in `verify_erdos585.py`:
18 vertices, 62 edges, degree sequence
4, 5⁷, 6⁷, 7, 8, 16, 17, and no nonempty 4-regular subgraph.
That suffices: two edge-disjoint cycles on a common vertex set would
union to a 4-regular spanning subgraph of that set.

Previously located values: OEIS A402994 lists exact values through
`n = 14`; `a(15) = 48`, `a(16) = 53` were reported in December 2026
and `a(17) = 58` was verified on erdosproblemaday.com on 2026-12-23
(submission powkqv). No value or lower bound for `n = 18` was located
on the problem page, in OEIS A402994, or in web/GitHub search on
2026-12-24. No claim of absolute bibliographic novelty. (Adding a
vertex of degree at most 3 to the 17-vertex graph gives only 61.)

## How it was found

The graph is the published 58-edge graph on 17 vertices (Albayrak's
construction, as in PanoramicaSystems/erdos585-order17,
`computation/input/L17.g6`) plus a new vertex joined to vertices
0, 9, 15, 16. Enumerating all 2,380 four-subsets of possible
neighbours showed only 21 keep the graph 4-regular-subgraph-free and
no 5-subset does, so degree 4 is the best extension of that specific
graph. The graph is also maximal for the 4-regular property: adding
any of its 91 non-edges creates a nonempty 4-regular subgraph
(checked with CP-SAT; not part of the claim).

## Verification

```
python3 verify_erdos585.py
```

Standard library only, seconds. It runs a positive control (`K5` is
detected as 4-regular), checks the 62-edge graph has no nonempty
4-regular subgraph by exact backtracking from the definition, and a
sensitivity control (adding edge (0,1) to the 17-vertex part creates
one). Ends with PASS/FAIL.

## Scope

A finite lower bound for `n = 18` only. It does not determine `a(18)`
exactly (a general CEGIS search for a 63-edge example was still
running when this was packaged) and says nothing about the
asymptotic order.

License: MIT.
