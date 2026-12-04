# Recall run 1 — round 19

Closed-book self-check over the five self-tests. I wrote the answers first, then checked against
the keys. This is a consistency check, not an independent examination.

## Questions and answers

1. **★ inequality?**
   `D.m * D.remainder ≤ D.logB^2 * D.budget`, i.e. `m·primeError ≤ (log b)²·f a log³ b`.

2. **Mahler constants and equality?**
   Symmetric `|K||K°| ≥ 4^n/n!`, equality Hanner polytopes; general
   `inf_z |K||(K−z)°| ≥ (n+1)^{n+1}/(n!)^2`, equality simplices.

3. **Randomized k-server competitive ratio?**
   `O(log²(k+1))` on every metric space against oblivious request sequences.

4. **FFT gate complexity?**
   `Ω(n√log n)` lower, `O_ε(n(log n)^{1/2+ε})` upper, for finite abelian groups of order `n`.

5. **Benjamini–Schramm nonuniqueness?**
   On nonamenable quasi-transitive graphs, `p_c < p_{2→2} ≤ p_u`; the interval has a.s.
   infinitely many infinite clusters.

6. **Thorp shuffle mixing and Lean bound?**
   `Θ(d)` shuffles for `2^d` cards (paper `1600d`); Lean's explicit bound is `16040400d`.

7. **What does Lean prove for the spacetime Penrose inequality?**
   A conditional/asymptotic reduction to asymptotically flat ends with Schwarzschild equality
   examples; not the general Bondi–Penrose inequality for disconnected weakly trapped boundaries.

8. **Quasitrace counterexample?**
   A separable unital `C*`-algebra with normalized 2-quasitraces that are nonadditive on a fixed
   pair (`Re(τ(a+b)−τ(a)−τ(b))≥1/144`); stably finite algebras can have properly infinite tensor
   products.

9. **Complete Crouzeix inequality?**
   `‖P[A]‖ ≤ 2 sup_{z∈W(A)}‖P(z)‖`, constant 2 sharp, matrix-valued polynomials, infinite
   dimensions.

10. **ETH-refuting counting bound?**
    Lean: `2^{O(n(log log n)²/√log n)}`; paper: `2^{n/(log n)^{1/2+o(1)}}`; polynomial space.

11. **Strongly polynomial LP + Hirsch?**
    Deterministic strongly polynomial LP for `Ax≤b` (Smale's 9th); polynomial Hirsch conjecture
    is false via simple rational polytopes with superpolynomial diameter.

12. **Lean/Mathlib versions?**
    GRH: Lean `v4.35.0`, Mathlib `56a0058…`. OAI: Lean `v4.34.1`, Mathlib `d13f23b…`.

13. **Hadwiger counterexample and positive list result?**
    Graphs with independence number `≤2` and `χ(G)>h(G)` refute ordinary Hadwiger; but
    `χ_list(G) ≤ C·h(G)` universally.

14. **Cannon's conjecture?**
    Every word-hyperbolic group with boundary `S²` acts properly cocompactly on `H³` with finite
    kernel; torsion-free ones are closed hyperbolic 3-manifold groups.

## Check

All 14 agree with the answer keys. The three least confidently recalled items were:

- the exact Lean Thorp bound `16040400d` (paper `1600d`);
- the Lean-vs-paper ETH exponents;
- the exact `p_{2→2}` placement in the Benjamini–Schramm inequality.

These are now added to the CORE anchor list below.

## Corrections / follow-ups

- No factual corrections were needed.
- Add to `CORE.md`: `16040400d` vs `1600d`; ETH Lean/paper exponents; `p_c < p_{2→2} ≤ p_u`.
- The rapid index (`recall/rapid-index.md`) is the better first-pass tool for a new task; the
  flashcards are for drilled constants.
