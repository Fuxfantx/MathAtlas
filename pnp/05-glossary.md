# P vs NP repository — glossary

Terms as used by the Lean project. Keep this open when reading a statement.

## Complexity classes and machines

- **P** — languages decidable in polynomial time by a `Turing.FinTM2` machine
  (`Defs/Base.lean`).
- **NP** — languages with a polynomial-time decidable relation and polynomially long witnesses
  (`Defs/Base.lean`).
- **coNP** — complements of NP languages (`Defs/Classes.lean`).
- **EXP / NEXP** — deterministic/exponential-time and nondeterministic exponential-time
  analogues (`Defs/Classes.lean`).
- **Karp reduction** (`PolyTimeReducible`) — a polynomial-time many-one reduction.
- **NP-hard / NP-complete** — every NP language reduces to it / it is in NP and NP-hard.
- **DTIME(t)** — languages decided in `t(n)` steps.
- **P/poly** — languages with polynomial-size circuit families (`CircuitLowerBounds.PPoly`).
- **SIZE(s)** — languages decided by fan-in-two AND/OR/NOT circuits of size `s(n)`.
- **SIZE_DEPTH(s,d)** — the same with depth `d`.
- **AC0** — constant-depth, polynomial-size, unbounded fan-in AND/OR/NOT circuits.
- **ACC0** — AC0 with MOD `m` gates.
- **TC0** — constant-depth threshold circuits.
- **THRTHR** — depth-two threshold circuits (a threshold of thresholds).

## Circuits

- **Circuit** — a list of gates in evaluation order plus an output wire; inputs are wires
  `0…n−1`; gate `j` produces wire `n+j`; a missing wire reads `false`.
- **GateOp** — `and`, `or`, `not`, `mod m`, `maj`.
- **size** — number of gates (inputs free).
- **depth** — longest gate path; a missing wire counts as depth 0.
- **fan-in two** — each gate reads at most two wires.
- **Monotone2** — only AND/OR gates, fan-in at most two (no NOT).
- **FanInTwo** — AND/OR/NOT, fan-in at most two.
- **AND-count circuit** — a normal form where `size` is the number of AND gates; each gate is
  the AND of two OR-sides (`Defs/AndCountCircuit`).
- **strict circuit** — AND/OR gates read exactly two distinct earlier wires, NOT reads exactly
  one (`Defs/MinimumComplex`).
- **TopForm.IsAO2** — a canonical AND/OR fan-in-two form used in read-2 arguments.
- **ReadTwo / tree2 / Has2** — a read-2 proof tree for an incidence; leaves are the two
  endpoints, each read once or twice.
- **edge function** — `f_G(x) = OR_{uv∈E} (x_u ∧ x_v)` (`graphFun G ∅`).
- **graphFun** — the same edge function in the nested-cover module.
- **cover circuit** — `OR_{c∈T} (x_c ∧ OR_{v∈N(c)} x_v)` for a vertex cover `T`.
- **star profile** — every AND gate's owned edges share a vertex.
- **Owns / EveryEdgeOwned** — an AND gate owns an edge when it is true at `1_uv` and no earlier
  AND in its cone is; every edge is owned by some AND gate.
- **ReadTwice / read-2** — a circuit/proof tree where each input is read at most twice.

## Meta-complexity

- **MCSP** — minimum circuit size problem: given a truth table and a unary size bound, does some
  circuit of that size compute it?
- **Partial MCSP** — the same for a partial truth table, asking for a consistent total function.
- **HasCircuitSize(n,f,s)** — some fan-in-two AND/OR/NOT circuit of size ≤ `s` computes `f`.
- **Large(Q)** — a truth-table property holds on a `2^{-c(n+1)}` fraction of all tables.
- **UsefulAgainst(Q,s)** — no function with property `Q` has a circuit of size `s(n)`.
- **LGP** — last-gate problem: is a circuit minimal, or one gate above minimal?
- **Monotone2 / MonoLgpYes / MonoLgpNo** — the monotone restriction of LGP.
- **minimum complex M(f)** — simplicial complex whose facets are the gate sets of minimum
  circuits of `f`.
- **facet / face / forced vertex** — a maximal gate set / a subset / a vertex in every facet.
- **one-above set** — gate set of a circuit with `cc(f)+1` gates.
- **escape window** — least `k` such that every one-above set reaches a padded one by flips
  changing at most `k` functions.
- **cover promise** — the promise version of vertex cover used in the meta-complexity route.

## Proof complexity

- **resolution** — clauses, resolvents, refutations; `IsRefutation`.
- **Res(⊕) / Res(lin)** — resolution over disjunctions of affine linear equations over `ZMod 2`.
- **bit PHP / functional PHP** — pigeonhole formulas with bit-encoded holes / one variable per
  hole.
- **polynomial calculus (PC)** — derivations of polynomials by addition and multiplication;
  `PCDerivable`, `PCRefutable`.
- **degree** — total degree of the polynomials in a PC derivation.
- **pseudo-reduction / moment reduction** — linear operators that kill the axioms and commute
  with multiplication by a variable; used for degree lower bounds.
- **degree-to-size** — simulation of a short Res(⊕) refutation by a low-degree PC refutation
  (and back), via approximators, echelon normal forms and rank retention.
- **cutting planes** — integer linear inequality proofs; complete for unsatisfiable CNFs via
  decision trees.
- **RUP** — reverse unit propagation; a clause derivable by trivial resolution from unit
  propagation.
- **Sherali–Adams / SoS** — LP/SDP hierarchies; a **pseudoexpectation** is a linear functional
  that is nonnegative on squares up to a degree.
- **rectangle dag / triangle dag** — a dag of rectangle/triangle covers used to simulate
  Res(lin) and prove communication/rank lower bounds.
- **Tseitin formula** — parity constraints on the edges of a graph; unsatisfiable with odd charge.
- **Duplicator game** — the `(k+1)`-pebble game; a Duplicator strategy rules out width-`k`
  resolution.
- **Erdős–Littlewood–Offord** — a 0/1 linear form takes a value on at most `C(k,k/2)` points;
  used for width lower bounds.
- **Sperner** — an antichain in the Boolean lattice has size at most the middle layer.

## GCT

- **determinantal expression** — `p` is the determinant of a matrix whose entries are affine
  linear forms in the variables.
- **border determinantal expression** — a limit of determinantal expressions.
- **orbit closure** — closure of the `GL` orbit of a polynomial; GCT compares the permanent and
  determinant orbit closures.
- **occurrence obstruction / multiplicity obstruction** — representation-theoretic obstructions
  to orbit closure containment. **Not formalized in this repo**: `Gct/` has no
  `Subrepresentation`/weights/multiplicity API; its GCT route is subspace/Hessian/Bézout.
- **subspace method** — lower bound on determinantal size from the dimension of a linear space
  through a zero inside the zero set.
- **tangent space** — the linear space of directional derivatives at a smooth point; a polynomial
  vanishing on a hypersurface has zero derivative along it.
- **Hessian** — second derivatives; the adjugate/Hessian conditions detect singular points.
- **Fermat lemma** — a complex linear space on which two power sums vanish has dimension at most
  `M/3` (via Kneser).
- **riffle rank** — a tensor decomposition rank for “riffle-basic” two-block functions.

## Barriers

- **relativization / BGS** — oracle separation showing that diagonalization-style proofs cannot
  settle P vs NP.
- **natural proofs** — a large, useful property of truth tables would break pseudorandom
  functions; a barrier to circuit lower bounds.
- **algebrization** — an algebraic oracle analogue of relativization; `NP^E ⊆ P^A` constructions.
- **padding** — enlarging a language/instance to move it between time/space classes.

## Lean and repository terms

- **`decide +kernel`** — kernel evaluation of a decidable finite proposition; trusted, unlike
  `native_decide`.
- **`native_decide`** — forbidden by the checker (compiles and runs native code).
- **`omega`** — linear integer arithmetic tactic; used for final inequalities.
- **`nlinarith` / `linarith`** — real/integer linear and nonlinear arithmetic.
- **`simp`** — simplification; the project prefers `simp only` in large proofs.
- **`maxRecDepth` / `maxHeartbeats`** — Lean limits; the only options allowed in a proof file.
- **`L_` file** — a proof of one posted lemma.
- **`R_` file** — a reduction/cut `T1 → … → Tk → S`.
- **`V_` file** — a value step / concrete certificate.
- **checker** — `tools/check-lean.mjs`; builds, kernel-rechecks, verifies the statement and
  axioms, emits a manifest.
- **manifest** — the checker's hash record of the source and dependencies.
- **cut** — a reduction step that splits a hard statement into smaller posted statements.
