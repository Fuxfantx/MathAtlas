# P vs NP rapid index

One-line recognition cues for the `pequalnp-proofs` study. Keep this beside `pnp/05-glossary.md`.

1. **`L_` file** — one checked lemma (proof/refutation) for one posted gap.
2. **`R_` file** — a cut: `T1 → … → Tk → S`; checked, but children may be open.
3. **`V_` file** — value step: a concrete value, often an upper circuit plus a lower-bound certificate.
4. **checker** — `tools/check-lean.mjs`: build, kernel-recheck, exact statement, axioms, manifest.
5. **`decide +kernel`** — trusted finite evaluation; `native_decide` is forbidden.
6. **`omega`** — linear integer arithmetic; the usual final assembly.
7. **`Circuit`** — gates list + output; wire `n+j` is gate `j`; missing wire reads `false`.
8. **`size`** — number of gates; inputs free; NOT counted.
9. **`FanInTwo`** — AND/OR/NOT, each gate reads ≤2 wires.
10. **`Monotone2`** — AND/OR, fan-in ≤2, constants/copies allowed; NOT forbidden.
11. **`TopForm.IsAO2`** — AND/OR, exactly two inputs, no constants/copies.
12. **`AndCountCircuit`** — AND of two OR-sides; `size` is the AND count; OR free.
13. **`WellFormed`** — every side reads only earlier gates; only then is an `AndCountCircuit` a circuit.
14. **`Strict`** — AND/OR on two distinct earlier wires, NOT on one; the minimum-circuit model.
15. **`cc`** — strict minimum circuit size; `sInf` (0 on empty).
16. **`ReadTwo` / `tree2`** — read-2 proof tree for an incidence; leaves are the two endpoints.
17. **`EdgeOwnership.Owns`** — an AND gate true at `1_uv`, with no true AND in its cone.
18. **`HasStarProfile`** — every AND gate owns edges sharing a vertex.
19. **`EveryEdgeOwned`** — every edge of the graph function is owned by some AND gate.
20. **gate elimination** — fix an input, delete gates, charge an edge/cover unit, induct.
21. **good leaf / run** — the graph structures that make gate elimination go through.
22. **Shannon counting** — fewer circuit descriptors than truth tables ⇒ a hard function.
23. **Lupanov** — library of functions on `k` bits + multiplexer; `O(2^n/n)`.
24. **Shannon expansion** — split on one variable and recurse; `5·2^n` upper bound.
25. **switching lemma** — random restriction makes a wide DNF shallow; Håstad/parity.
26. **polynomial approximation** — constant-depth circuits ≈ low-degree polynomials; Razborov–Smolensky.
27. **sign rank** — inner-product sign matrix has high rank; Forster.
28. **Lindsey's lemma** — rectangle sum of the inner-product sign matrix is `≤ √(|A||B|2^n)`.
29. **discriminator** — a small-correlation gate gives a large advantage to one bottom gate.
30. **threshold counting** — Chow parameters/small weights bound the number of threshold circuits.
31. **LRAT/`enc2`** — CNF encoding of a small circuit; an UNSAT certificate proves a size lower bound.
32. **resolution** — clauses + resolvents; Haken/PHP lower bound.
33. **Res(⊕)** — resolution over affine equations over `ZMod 2`; rank/closure lower bounds.
34. **polynomial calculus** — derive `1` from polynomials; degree lower bounds via pseudo/moment reductions.
35. **degree-to-size** — short Res(⊕) refutation ⇒ low-degree PC refutation; approximators, rank retention.
36. **expander** — boundary-expander graph; random graph, union bound over 8 permutations.
37. **Tseitin** — parity constraints on graph edges; unsatisfiable with odd charge; Duplicator.
38. **rectangle/triangle dag** — communication-style simulation of Res(lin); rank/counting lower bound.
39. **cutting planes** — integer inequalities; complete via decision trees.
40. **SoS wall** — PSD kernel/pseudoexpectation blocks low-degree Sum-of-Squares refutations.
41. **MCSP** — minimum circuit size problem for a truth table; partial MCSP for partial tables.
42. **LGP** — last-gate problem: is a circuit minimal or one above minimum?
43. **minimum complex** — simplicial complex of gate sets of minimum circuits; facets/faces/forced.
44. **escape window** — least `k` such that every one-above set reaches a padded one by `k`-flips.
45. **cover promise** — vertex-cover promise used in meta-complexity; cover circuit `|E|+τ−1`.
46. **GCT subspace method** — dimension of a linear space through a zero inside `{perm=0}` bounds size.
47. **Hessian/adjugate** — Mignon–Ressayre-type conditions at singular points; no representation theory here.
48. **Bézout/polar system** — root-counting bound for smooth forms; `(r−1)(d−1) ≤ 11n`.
49. **riffle rank** — two-block tensor decomposition; `pairId (Fin 2)` has rank 3.
50. **BGS oracle** — diagonalization gives `P^B ≠ NP^B`; padding gives `P^A = NP^A`.
51. **natural proofs** — largeness + usefulness; in this repo `L093` is vacuous due to MOD 2.
52. **algebrization** — multilinear extension oracles; `NP^E ⊆ P^A`.
53. **`R_` cut discipline** — put the mathematics in the children; the parent is a short implication.
54. **symmetry certificate** — orbit tables + chunked `decide +kernel` + `from_certified_orbits`.
55. **`Convert`** — `Monotone2` circuit → `AndCountCircuit`, preserving function and `size ≤ nAnd`.
