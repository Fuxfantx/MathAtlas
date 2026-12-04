# Self-test 4 — at 206 catalogued results

Closed book. Targets the logic/group theory, mathematical physics, and operator algebra
batches (roughly docs 240–307). Answer in one or two sentences, then check.

## Questions

1. What is the rigidity statement for the Turing degrees?
2. What does the Partition Principle without Choice result say?
3. State Cannon's conjecture.
4. What is the Boone–Higman characterization?
5. What does Lean actually prove for the spacetime Penrose inequality?
6. What does Lean prove for the dimension-six MUB problem?
7. State the parity/QAC⁰ lower bound.
8. What is the free group factor isomorphism result?
9. What is Kadison's similarity theorem?
10. What does the quasitrace counterexample show?
11. What is the ZFC Naimark counterexample?
12. What is the coarse assembly failure?

## Answer key

1. Every order automorphism of the full Turing degrees is the identity.
2. If ZF is consistent, then `ZF + Partition Principle + choice for ordinal-indexed families +
   ¬AC` is consistent; a transitive symmetric model is constructed.
3. Every word-hyperbolic group with boundary `S²` acts properly cocompactly by isometries on
   `H³` with finite kernel; torsion-free ones are closed hyperbolic 3-manifold groups.
4. A finitely generated group has a decidable word problem iff it embeds in a finitely presented
   simple group; the target can be type `F_∞`.
5. A conditional/asymptotic reduction to asymptotically flat ends with Schwarzschild equality
   examples, not the general Bondi–Penrose inequality for disconnected weakly trapped boundaries.
6. At most five mutually unbiased bases in the model, plus a Fourier character-sum vanishing
   statement; not the claimed upper bound of three.
7. Constant-depth quantum circuits with polynomially many qubits cannot compute parity with any
   fixed positive worst-case advantage.
8. All interpolated free group factors (including `L(F_∞)`) are normally trace-preservingly
   isomorphic; in particular `L(F₂)≅L(F₃)`.
9. Every bounded unital complex-linear homomorphism from a unital `C*`-algebra into `B(H)` is
   similar to a `*`-homomorphism.
10. There is a separable unital `C*`-algebra with normalized 2-quasitraces that are nonadditive
    on a fixed pair, disproving Kaplansky's quasitrace conjecture and yielding stably finite
    algebras with properly infinite tensor products.
11. A unital infinite-dimensional simple `C*`-algebra with a faithful tracial state and exactly
    one nonzero irreducible representation up to unitary equivalence, which is not compact
    operators; nonseparable.
12. A bounded-geometry coarse disjoint union of finite graphs whose maximal coarse assembly map
    has an infinite-order kernel class, even after tensoring with `Q`.
