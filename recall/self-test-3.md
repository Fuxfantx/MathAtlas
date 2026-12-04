# Self-test 3 — at 155 catalogued results

Closed book. Targets the combinatorics, ring theory and probability batches (roughly docs
161–238). Answer in one or two sentences, then check.

## Questions

1. What is the Sidorenko counterexample, and what is its forcing-conjecture consequence?
2. State the Harary–Hill and Zarankiewicz crossing-number formulas.
3. What is the sharp logarithmic exponent of `r(s,t)`?
4. What is the Hadwiger counterexample, and what positive list-coloring result accompanies it?
5. What is the nine-dimensional Borsuk counterexample?
6. State the Saxl/universal tensor-square result for symmetric groups.
7. What is the ℓ¹-Bass trace conclusion?
8. What is the Benjamini–Schramm nonuniqueness statement?
9. What does Lean actually prove for the honeycomb self-avoiding walk?
10. What is the Thorp shuffle mixing time, and what is the Lean-specific bound?
11. What is the exact factor-of-IID threshold for free Ising spins on the `d`-regular tree?
12. What does Lean prove for the `O(3)`/`O(4)` models vs. the paper?

## Answer key

1. A connected bipartite pattern on 35 vertices and 66 edges has homomorphism density below the
   random-graph lower bound; it also disproves the forcing conjecture (matching densities need not
   force quasirandomness), though Lean only formalizes the density counterexample.
2. `cr(K_n)=¼⌊n/2⌋⌊(n−1)/2⌋⌊(n−2)/2⌋⌊(n−3)/2⌋`;
   `cr(K_{m,n})=⌊m/2⌋⌊(m−1)/2⌋⌊n/2⌋⌊(n−1)/2⌋`.
3. `r(s,t)=t^{s−1}/(log t)^{s−2+o(1)}` for every fixed `s≥5`.
4. Graphs with independence number `≤2` and `χ(G)>h(G)` refute ordinary Hadwiger; but
   `χ_list(G) ≤ C·h(G)` for a universal `C` (Linear List Hadwiger).
5. Rank-one orthogonal projectors onto lines in `R⁴`, Frobenius metric, a 9-dimensional set of
   diameter `√2` not coverable by ten smaller-diameter sets.
6. For every `n∉{2,4,9}`, some irreducible representation of `S_n` has tensor square containing
   every irreducible; the staircase Specht-module case (Saxl) also holds.
7. The Hattori–Stallings trace of every idempotent matrix over `ℓ¹(G)` is supported on finitely
   many finite-order conjugacy classes, for every discrete group.
8. On nonamenable quasi-transitive graphs, `p_c < p_{2→2} ≤ p_u`, so there is an interval with
   a.s. infinitely many infinite clusters.
9. Only finiteness of critical bridge measures, existence of the infinite-length free energy,
   and strip estimates (`N^{−1/4}`, `N^{3/4}`); not the `n^{3/4+o(1)}` diameter law.
10. `Θ(d)` complete shuffles for `2^d` cards, with an explicit Lean bound of `16040400d` (paper
    proves `1600d`).
11. `tanh β ≤ 1/√(d−1)`, equality included, for `d≥3`.
12. Lean proves exponential decay of spin correlations for `n≥3` at every temperature on finite
    boxes; it does not construct the infinite-volume continuum limit or the O(4) mass asymptotic.
