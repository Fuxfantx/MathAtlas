# Self-test 5 — final synthesis

Closed book. Targets the last batches (operator algebras, Banach geometry, geometry/PDE,
complexity) plus a few cross-cutting facts.

## Questions

1. What is the free group factor isomorphism result?
2. State Kadison's similarity theorem.
3. What does the quasitrace counterexample show?
4. What is the ZFC Naimark counterexample?
5. What does Lean actually prove for the Grothendieck homotopy hypothesis?
6. State Tingley's theorem.
7. State the complete Crouzeix inequality and its constant.
8. What characterizes superreflexivity via Markov type?
9. What is the affine Bernstein range, and what happens in dimension ten?
10. State the symplectic ball-packing criterion in dimension at least six.
11. What are Yau's nodal bounds on surfaces, and what happens in dimensions 3–5?
12. What is the ETH-refuting counting bound?
13. What are the two main results of doc 380 (LP)?
14. What are the main outputs of Euclidean tensor geometry (doc 379)?
15. What does Lean prove for Navier–Stokes universal computation, and what is outside?
16. What inverse-problem uniqueness/nonuniqueness results are in docs 365 and 372?

## Answer key

1. All interpolated free group factors with parameters `r,s>1` (including `∞`) are normally
   trace-preservingly isomorphic; in particular `L(F₂)≅L(F₃)`.
2. Every bounded complex-linear unital homomorphism from a unital `C*`-algebra into `B(H)` is
   similar to a `*`-homomorphism, for arbitrary Hilbert spaces.
3. A separable unital `C*`-algebra with normalized 2-quasitraces that are nonadditive on a fixed
   pair (`Re(τ(a+b)−τ(a)−τ(b))≥1/144`), disproving Kaplansky's quasitrace conjecture.
4. A unital infinite-dimensional simple `C*`-algebra with a faithful tracial state and a unique
   irreducible representation up to unitary equivalence, but not compact operators; nonseparable.
5. Only the elementary-expansion theorem (attaching a disk along a boundary face is a weak
   equivalence); not the full comparison with spaces.
6. Every surjective isometry between unit spheres of nonzero real Banach spaces extends uniquely
   to a surjective real-linear isometry of the spaces.
7. `‖P[A]‖ ≤ 2 sup_{z∈W(A)}‖P(z)‖` for every bounded operator and matrix-valued polynomial;
   constant 2 is sharp.
8. Nontrivial Markov type (`p>1`) is equivalent to admitting an equivalent uniformly convex
   norm, i.e. superreflexivity.
9. Entire convex affine-maximal graphs are paraboloids in dimensions 3–9; a smooth nonquadratic
   entire example exists in dimension 10.
10. Balls of capacities `R_i` embed in a ball of capacity `R` iff `∑R_i^n<R^n` and
    `R_i+R_j<R` for every distinct pair.
11. `C√λ` nodal length on every fixed closed surface; the `O(√λ)` bound fails in dimensions 3
    and 4, and dimension 5 has growth faster than `λ^{1/2+ε₀}`.
12. Exact `k`-CNF solution counting in `2^{O(n(log log n)²/√log n)}` time (Lean), with the
    paper sharper at `2^{n/(log n)^{1/2+o(1)}}`; ETH is false.
13. Strongly polynomial-time linear programming (Smale's 9th), and a disproof of the polynomial
    Hirsch conjecture via simple polytopes with superpolynomial diameter.
14. Euclidean tensor prices, strict `VF⊊VBP⊊VP⊊VNP` over every field, Hamiltonian-cycle/
    permanent circuit lower bounds, FFT `n√log n`, `ω=9/4`, and integer-multiplication bounds.
15. Realization of finite families of prescribed maps on coding sheets by smooth incompressible
    flows on `T³`; the fixed-particle halting detector is outside.
16. 365: Calderón nonuniqueness for bounded conductivities (same Dirichlet-to-Neumann); 372:
    displacement-to-traction data uniquely determine both smooth Lamé moduli in 3D.
