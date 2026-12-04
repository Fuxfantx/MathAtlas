# Self-test 2 — at 100 catalogued results

Closed book. These questions target the complexity, geometry, dynamics and combinatorics
batches (roughly docs 102–160). Answer in one or two sentences, then check.

## Questions

1. State the Unique Games reduction theorem (parameters, alphabet, constraints).
2. Give the matrix multiplication exponent and the permanent determinantal lower bound.
3. What does the FPRAS for perfect matchings guarantee, and what entropy result accompanies it?
4. What is the competitive ratio of randomized k-server on arbitrary metrics?
5. What separation between sensitivity and block sensitivity is proved?
6. What is the computational complexity of Weisfeiler–Leman equivalence when dimension is input?
7. What is the best general bound on generalized star height proved in the Lean artifact?
8. Give the depth-five homogeneous circuit lower and upper bounds for `IMM_{n,n}`.
9. What is the exact Fourier-transform gate complexity (lower and upper)?
10. What approximation and time bound does the edit-distance algorithm achieve?
11. State the symmetric and general Mahler inequalities with equality cases.
12. Describe the nine-dimensional Borsuk counterexample.
13. What is the Hadwiger counterexample, and what positive list-coloring result accompanies it?
14. Give the van der Waerden lower bound and its consequence.
15. State the self-similar measure dimension formula.

## Answer key

1. For every `ε,δ∈(0,1/2)`, a deterministic poly-time reduction from 3SAT to nonempty
   unweighted bipartite unique games with value `≥1−ε` on satisfiable and `≤δ` on unsatisfiable
   inputs; alphabet a fixed `F₂^s`; every constraint is a translation.
2. `ω(F;1,1,1)=9/4` over every field (dual exponent `1/2`); border determinantal complexity of
   the `m×m` permanent is `Ω(m³)` (explicit `m³/(5529600e)` for `m≥1408`).
3. An FPRAS for counting perfect matchings in every finite simple graph, with exact zero
   detection; plus the Anari–Oveis Gharan–Vinzant entropy conjecture for matching marginals.
4. `O(log²(k+1))`, against oblivious request sequences, on every metric space.
5. Block sensitivity can be superquadratic: `bs(f) ≥ s(f)^α` for some fixed `α>2`, so
   `bs(f)/s(f)²` is unbounded.
6. With dimension as input, joint WL equivalence is EXPTIME-complete (even on subcubic graphs);
   deciding whether refinement identifies a graph is also EXPTIME-complete.
7. At most 3 (the paper's bound is 13; the Lean statement is stronger).
8. Lower `n^{√n/400}` over characteristic zero; upper `n^{√n+4}` over every field.
9. `Ω(n√log n)` binary linear gates lower; `O_ε(n(log n)^{1/2+ε})` upper.
10. Randomized `(1+ε)`-approximation in expected `N^{1+o(1)}` time, success probability `≥2/3`.
11. Symmetric `|K||K°| ≥ 4^n/n!`, equality for Hanner polytopes; general
    `inf_z |K||(K−z)°| ≥ (n+1)^{n+1}/(n!)^2`, equality for simplices.
12. Rank-one orthogonal projectors onto lines in `R⁴`, Frobenius metric: a compact subset of a
    9-dimensional affine space, diameter `√2`, not coverable by ten smaller-diameter sets.
13. Graphs with independence number `≤2` and `χ(G) > h(G)` (Hadwiger false in ordinary form);
    but `χ_list(G) ≤ C·h(G)` for a universal `C` (Linear List Hadwiger true).
14. `W(r,k) > k^{k⌊log₂ r⌋/100000}` for all large `k`, all `r≥2`; hence `W_r(k)^{1/k}→∞`.
15. `dim_H μ = min{1, h_RW/χ}`, with `h_RW` the entropy rate of random affine compositions and
    `χ` the Lyapunov exponent; signed/unequal ratios and exact overlaps allowed.
