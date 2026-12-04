> Raw, unique docstrings from `Outside/`. They are project prose, sometimes generated, and can
> lag the proof term. Check the `.lean` file and the theorem statement before citing.

### PEqualNP/Outside/L_clb_042.lean
Method: de Bruijn reachability, run once from each start state `s`. Wire layer `k` of start `s` at state `st` says some binary word starting with `s` reaches `st` after passing the first `k` window tables; one step costs three gates per state (two ANDs with the table input, one OR). A final OR chain over `s` asks for a return to the start state after `n` steps (cyclic closing).

### PEqualNP/Outside/L_gct_109.lean
# L-gct-109 A subspace `K` of doubly centred `3 × 3` complex matrices on which the permanent of `J + t` (`J` the all-ones matrix) is constantly `6` has dimension at most `1`. A doubly centred matrix is fixed by its top left `2 × 2` block `(a, b, c, d)`, and there `perm (J + t) - 6 = q a b c d + c a b c d`, a quadratic plus a cubic form. Both vanish on `K`. For `v w ∈ K` and a linear form `l`, the vector `l(w) v - l(v) w` lies in `K`, and its coordinates are linear in the six `2 × 2` minors of the coordinates of `v` and `w`. So `q` and `c` vanish on those combinations of the minors for every `l

### PEqualNP/Outside/L_gct_114.lean
# Row and column perturbations of the all-ones matrix Turn off one family of perturbations. Expanding the permanent over subsets of the active columns makes all nonempty injective sums vanish. Inclusion–exclusion then gives the same vanishing for diagonal products. On the product of the perturbation spaces, the sum of the column products of `c + x` is therefore `n * c ^ n`. The dimension bound for such a space follows by induction on the number of columns, using Rado's transversal theorem. Transposition gives the identical estimate on the other family. The three local helper sections below ada

### PEqualNP/Outside/L_lib_378.lean
## Toolkit: cyclic bit view of k-bit words, rotation / step bit lemmas, dependency windows, triangular injectivity and the counting endgame.

### PEqualNP/Outside/L_lib_707.lean
### Permanent helpers and Binomial Max-Term Inequality

### PEqualNP/Outside/L_lib_721.lean
## Semilinear helpers

### PEqualNP/Outside/L_lib_722.lean
## Evaluation of circuits, one gate at a time

### PEqualNP/Outside/L_lib_792.lean
Upper bounds

### PEqualNP/Outside/L_meta_10165.lean
# Shannon expansion as a straight-line program Helper for `L-meta-001`. The construction is made at an arbitrary wire offset: the function reads the first `k` wires of a wire list of length `m`, and the new gates are appended after wire `m - 1`. So two subcircuits are put one after the other without renumbering any gate.

### PEqualNP/Outside/L_meta_10528.lean
## Section 1: Self-contained circuit simplification, relabeling, and gate elimination

### PEqualNP/Outside/L_meta_10696.lean
Section 1: Self-contained circuit simplification, relabeling, and gate elimination

### PEqualNP/Outside/L_meta_11185.lean
The three pins x1 = x2 = x4 = false leave K4 on x0, x3, x5, x6. The binary-gate elimination and the kernel-checked four-input search are adapted from L-meta-11078 by MedicV2 (open-goat/pequalnp-proofs #14840). The witness merges the three false twins x0, x1, x2 into a single wire.

### PEqualNP/Outside/L_meta_12415.lean
Kit: lb_cert and gate elimination of the family 1 kit, built on the Run machinery of merged L-meta-927 (k-sandhu).

### PEqualNP/Outside/L_meta_12567.lean
Part 1. Straight-line programs over any carrier with three binary operations.

### PEqualNP/Outside/L_meta_140.lean
## Codes of functions of three variables

### PEqualNP/Outside/L_meta_1413.lean
## 1. Basic evaluation lemmas for Circuit.wires

### PEqualNP/Outside/L_meta_1483.lean
**L-meta-1483 — the Heawood graph needs 20 gates, unconditionally** The recorded statement of the gap (byte-exact, from `data/desk/gaps.json`) is the last theorem of this file: ``` ∀ C : PEqualNP.CircuitLowerBounds.Circuit, PEqualNP.MetaComplexity.Monotone2 C → (∀ x : Fin 14 → Bool, C.eval (List.ofFn x) = true ↔ ∃ u v : Fin 14, (SimpleGraph.fromRel (fun a b : Fin 14 => a.val < 7 ∧ 7 ≤ b.val ∧ (a.val + (b.val - 7)) % 7 ∈ ({0, 1, 3} : Finset ℕ))).Adj u v ∧ x u = true ∧ x v = true) → 20 ≤ C.size ``` It is a direct instance of the merged row `L-meta-614` (`n + tau ≤ size + 1` for a graph without i

### PEqualNP/Outside/L_meta_1484.lean
**L-meta-1484 — the plane of order three needs 38 gates, unconditionally** The recorded statement of the gap (byte-exact, from `data/desk/gaps.json`) is the last theorem of this file: ``` ∀ C : PEqualNP.CircuitLowerBounds.Circuit, PEqualNP.MetaComplexity.Monotone2 C → (∀ x : Fin 26 → Bool, C.eval (List.ofFn x) = true ↔ ∃ u v : Fin 26, (SimpleGraph.fromRel (fun a b : Fin 26 => a.val < 13 ∧ 13 ≤ b.val ∧ (a.val + (b.val - 13)) % 13 ∈ ({0, 1, 3, 9} : Finset ℕ))).Adj u v ∧ x u = true ∧ x v = true) → 38 ≤ C.size ``` It is a direct instance of the merged row `L-meta-614` (`n + tau ≤ size + 1` for a g

### PEqualNP/Outside/L_meta_168.lean
The gate-elimination argument adapts `MetaComplexity/Helpers/Elim.lean`. The helpers are private because this gap allows only `Mathlib` and `PEqualNP.Defs`.

### PEqualNP/Outside/L_meta_17134.lean
Normalization lemma reused from sanchan, merged L-meta-563 (PR #631), open-goat/pequalnp-proofs (lean/PEqualNP/Outside/L_meta_563.lean at upstream baseline 1ebe834). Apache 2.0 repository code; only the wrapper and private namespace names are changed. The checked proof uses only the base definitions.

### PEqualNP/Outside/L_meta_17200.lean
Closing file for L-meta-17200 (seat-clb-1, on rfrege-1's filer step from strategy, 26 Nov 2026). The checked L-meta-17187 at N = 5: every circuit with NOT gates representing the complement of the 5 by 5 matching has at least 10 gates, so none has at most 9. Not built on this machine: it imports an outside proof, so it goes through the public runner (law 17 (b)).

### PEqualNP/Outside/L_meta_17419.lean
Bit-parallel evaluation of a circuit on a family of input vectors. Vector number `k` of the family is read off bit `k`: every wire carries a natural number, its table, whose bit `k` is the value of the wire on vector `k`. A gate works on whole tables with the bitwise operations, so one pass over the gate list evaluates the circuit on all vectors at once. `outT_bit` says that bit `k` of the table of the output wire is the output of the circuit on vector `k`, with the conventions of the circuit definition: a wire that does not exist reads `false`, an AND gate reading no wire is `true`, a gate ma

### PEqualNP/Outside/L_meta_17509.lean
Core: strict binary DAGs, evaluation, and the shared definitions

### PEqualNP/Outside/L_meta_17539.lean
Erasing one gate

### PEqualNP/Outside/L_meta_178.lean
An embedding of `H` into `Gh` carries cycles to cycles of the same length, and three distinct neighbours of a vertex to three distinct neighbours of its image. A vertex with nonzero label has exactly the neighbours `a` and `b`, so a vertex of degree three maps to a vertex of label zero.

### PEqualNP/Outside/L_meta_18603.lean
### Section 1: Konig decomposition of a finite bipartite graph

### PEqualNP/Outside/L_meta_18717.lean
Tables.

### PEqualNP/Outside/L_meta_19010.lean
### Generic Graph Component Lower Bound

### PEqualNP/Outside/L_meta_19316.lean
This step rests on two checked steps, both on main and both by willakone: L_meta_19121 (the graph joining u to v when exactly one of u = i and v = j needs more than 2n - 2 AND/OR gates) and L_meta_19122 (the same graph has a circuit of at most 4 gates with NOT). Only `PEqualNP.Defs` is listed for this step, so both proofs are restated here, unchanged, as `SrcA` and `SrcB`; the new part is the last theorem of the file.

### PEqualNP/Outside/L_meta_19326.lean
## The promise search (new for the one-a-side 5 by 5 steps) Wire values are 25-bit vectors, bit `5 * u + v` being the value at `oneEach u v`.

### PEqualNP/Outside/L_meta_19337.lean
# L-meta-19337: no circuit with NOT gates of at most 5 gates represents the 4 by 4 graph with mask 301 The certificate and its check are in `PEqualNP.Library.LRAT.Floor301Cert` (seat-gct-2).

### PEqualNP/Outside/L_meta_19781.lean
Proof skeleton in the form of upstream `L_meta_19800` (Legoshi): an explicit AND/OR circuit of fan-in two with 30 gates, checked by `decide`.

### PEqualNP/Outside/L_meta_200.lean
`C` outputs the NOT of wire `w`, so `!x p || C x` is the NOT of `x p && wire w`. Keep the gates `gs`, then add an AND of input `p` and wire `w`, and a NOT of that AND.

### PEqualNP/Outside/L_meta_20798.lean
## The promise search (new for the one-a-side 4 by 4 steps) Wire values are 16-bit vectors, bit `4 * u + v` being the value at `oneEach u v`.

### PEqualNP/Outside/L_meta_24999.lean
Shannon expansion as a straight-line program Helper for `L-meta-001`. The construction is made at an arbitrary wire offset: the function reads the first `k` wires of a wire list of length `m`, and the new gates are appended after wire `m - 1`. So two subcircuits are put one after the other without renumbering any gate.

### PEqualNP/Outside/L_meta_25021.lean
Proof of `L-meta-25021`: On the one-a-side promise, if `A : Fin n → Fin m → Bool` (`2 ≤ n`, `2 ≤ m`) has no equal rows and no equal columns and is represented by a `FanInTwo` circuit `C` of size `≤ n + m - 2`, then `RepSizeAtMost A (2 * (n + m) - 7)`.

### PEqualNP/Outside/L_meta_25535.lean
### Straight-line circuits given by a gate function

### PEqualNP/Outside/L_meta_25761.lean
## Step 1: Invertibility of `mix` when `k % 3 ≠ 0`

### PEqualNP/Outside/L_meta_26298.lean
## Index-free semantic steps & canonical order

### PEqualNP/Outside/L_meta_2733.lean
## Core: strict binary DAGs, evaluation, and the shared definitions

### PEqualNP/Outside/L_meta_27469.lean
Circuit simplification and input relabeling.

### PEqualNP/Outside/L_meta_282.lean
### The 8 maximal independent sets of two triangles joined by edge (2, 3)

### PEqualNP/Outside/L_meta_3017.lean
## Section 1: Basic Circuit Evaluation & Monotonicity

### PEqualNP/Outside/L_meta_3652.lean
linear parts

### PEqualNP/Outside/L_meta_3716.lean
## Part 2: Point-single incidences under soundness up to `q` lines

### PEqualNP/Outside/L_meta_3939.lean
L-meta-3939. Put twenty NOT gates in front of any circuit (gate `j` reads wire `j`); after them wires `20 .. 29` repeat the ten inputs; the original gates are then shifted by `20`. NOT gates are not counted, the function on ten inputs is unchanged, and each wire below `20` is read by exactly one gate.

### PEqualNP/Outside/L_meta_4017.lean
L-meta-4017. The marking `d` is carried along every step of the relation: at an OR gate the mark of either operand marks the gate, and at an AND gate whose other operand is true on the unit input the mark of this operand marks the gate. So a mark on the first wire of a chain reaches the output.

### PEqualNP/Outside/L_meta_4580.lean
## Circuit evaluation helpers and monotonicity

### PEqualNP/Outside/L_meta_4805.lean
L-meta-4805: a monotone circuit with at most s gates agreeing with g on the rows makes some cube piece enc2 n s g rows ++ enc2Cube n s k satisfiable Adapted from lean/PEqualNP/Library/LRAT/Link.lean of the pequalnp-proofs repository (Apache-2.0), together with the wire helpers of lean/PEqualNP/MetaComplexity/Helpers/Shannon.lean of the same repository. The formula definitions are those of PEqualNP.Defs.LratEncoding. The road: 1. A circuit with at most `s` gates gives an abstract model (one operation in AND, OR, TRUE and two sources per gate, values on rows) valid on every row. 2. Among valid m

### PEqualNP/Outside/L_meta_4899.lean
### Part 1: Generic append-only `foldl` lemma

### PEqualNP/Outside/L_meta_539.lean
### Section 1: Graph and Subdivision Lemmas

### PEqualNP/Outside/L_meta_551.lean
### Section 2: Forest Function and Exact Lower Bound

### PEqualNP/Outside/L_meta_5857.lean
The circuit evaluation and routing lemmas follow the checked proof of L-meta-5869, which credits L-meta-1490 and L-meta-4901. The oriented old-edge stars use the centre selection from checked L-meta-6238. The raw-support union follows checked L-meta-6240. The four edge triples appear in L-meta-7465. Their contradiction is taken from our proof of that problem in PR 14942. The present proof derives those triples from the hypotheses of L-meta-5857 by checking small covers. The argument below supplies the exceptional-OR decomposition, matching-clause bound and finite symbolic gate calculation.

### PEqualNP/Outside/L_meta_5861.lean
## The 4-by-4 graph with mask 13260: two disjoint copies of K(2,2) Left vertices 0, 1 are joined to right vertices 2, 3, and left 2, 3 to right 0, 1.

### PEqualNP/Outside/L_meta_5971.lean
## Section 1: U2 Circuit Model and Translation from FanInTwo

### PEqualNP/Outside/L_meta_6081.lean
Petersen graph: for distinct x1, x2, x3 and values x4, x5 (not both true on an edge x2x3) there is an assignment whose edge function after setting x1 equals x1. The assignment is read from an explicit witness table of masks (an independent set containing a neighbour of x1, with the prescribed values at x2 and x3), and the table is checked by decide +kernel, one theorem per value of x1.

### PEqualNP/Outside/L_meta_6270.lean
## Section 1: Monotonicity of Monotone2 Circuits

### PEqualNP/Outside/L_meta_659.lean
### Part 1: Multi-output circuit predicate, relabeling, and 1-gate / 2-gate elimination

### PEqualNP/Outside/L_meta_6708.lean
### Cone properties

### PEqualNP/Outside/L_meta_6738.lean
A monotone fan-in-two AND/OR circuit becomes an AND-count circuit on one extra variable (the last one, always true) with at most as many gates as the circuit has AND gates. Each wire is tracked as a form: a set of variables and a set of earlier AND-count gates whose OR is the wire, or the constant true. OR gates take unions, an AND gate with two non-constant inputs adds one AND-count gate, and a constant-true output reads the extra variable. The translation (forms, records, the invariant and the evaluation lemmas) is copied from the merged L_meta_4682 by Chloe Brett, with its state record repl

### PEqualNP/Outside/L_meta_6782.lean
The incidence graph of the order-4 plane (difference set {0,5,7,17,20} mod 21) is vertex-transitive, and every non-incident point-line pair can be moved to (0, 22). Explicit automorphisms are given as permutation tables (with inverse tables), found by a small search: Tt v sends vertex v to 0 (a cyclic shift for points), St j fixes point 0 and sends line 21+j to line 22 when j is not in the difference set. Each table is checked by decide +kernel (bijection and adjacency preserved on all 42 x 42 pairs), in small chunks. For a non-incident pair (p, l) the automorphism is Tt p followed by St (Tt p

### PEqualNP/Outside/L_meta_700.lean
## Section 1: Bowtie graph and basic circuit semantics

### PEqualNP/Outside/L_meta_7029.lean
Every edge set has a cut containing at least half of it. Averaging over all two-colourings: for an edge s(x, y) with x different from y, flipping the colour of x is an involution on colourings that swaps cut and uncut, so summed over all colourings the number of cut edges of the set equals the number of uncut ones. Hence some colouring cuts at least as many edges as it leaves uncut, and its cut edges are the required subset.

### PEqualNP/Outside/L_meta_724.lean
# OR complexity of the two pentagons sharing an edge This file proves that no monotone circuit with at most seven OR gates computes the stated graph function. AND gates, intermediate fanout, and the location of the output wire are unrestricted by the lower bound.

### PEqualNP/Outside/L_meta_7889.lean
Removing the unique reader of input zero in a binary AND/OR circuit.

### PEqualNP/Outside/L_meta_8689.lean
Free complement: words held by an available set.

### PEqualNP/Outside/L_meta_8772.lean
With no gates the circuit outputs a single input bit (or false); some incident pair input has that bit off, so the circuit rejects an input it must accept.

### PEqualNP/Outside/L_meta_9687.lean
The test points: twice a point of the relaxation.

### PEqualNP/Outside/L_meta_984.lean
# Soundness framework for `OrCostYF` Abstract meet/run calculus, circuit compilation, bitmask (`Nat`) representation on `Y_F`, lexicographically minimal runs, pruning soundness (`isOnEdges`, operand restriction, `usesLast` commutation, stabilizer `Aut(H, F)`), 1-stage and 2-stage cut + probe soundness, terminal `M_d` soundness, base cases (`|E| ≤ 2`, `C_4`-free max-degree-2 graphs), and peel-and-embed reductions.

### PEqualNP/Outside/L_pcx_132.lean
## Section 4: Derived-Cut Components & Exact Conservation Laws

### PEqualNP/Outside/L_pcx_205.lean
Method: read the variables in order, remembering the first `w` and the last `w` read (at most `2w`), so every cyclic window clause fits at its last variable. A backward dynamic program over this scan keeps, for each step and each memory state that cannot be extended, one clause falsified by it; each comes from two children by at most one resolution step (three lines).

### PEqualNP/Outside/L_pcx_206.lean
Method: dynamic program over the scan, run backwards. For each step `i` and each assignment of the memory `keep i` under which the clauses placed at steps `≥ i` cannot be satisfied, the refutation holds a clause falsified by that assignment and supported on `keep i`. It comes from the two answers for the queried variable (a clause of step `i + 1` or an input clause of step `i`) by at most one resolution step on the queried variable: at most three lines per memory state.

### PEqualNP/Outside/L_pcx_225.lean
# L-pcx-225: space-bounded resolution refutations of cyclic window CNFs Let `m = min w n`. Stage `i` remembers `K i`: the variables below `i` that are opening variables (below `w`) or among the last `w` ones. Every clause of `F` lives at its greatest variable `j`, inside `insert j (K j)` (a wrapped window has its low part in the opening). The `Dead`/`dead_step`/`one_state` machinery is adapted from L-pcx-206 (scan to resolution). Here the work is scheduled for clause space: the stages below `m` are a depth-first search holding one sibling clause per pending pivot, and for each full opening the

### PEqualNP/Outside/L_pcx_289.lean
## Section 1: Bit-level word algebra on `Fin k → Bool`

### PEqualNP/Outside/L_pcx_291.lean
Two endpoint probes determine one open digit. Average the decoder errors over public seeds, then encode each good row by its message and its bit-error support.

### PEqualNP/Outside/R_meta_4504_1.lean
# Reduction for `L-meta-4504` The target is the edge function of the Petersen graph minus a vertex, on eight inputs, and the claim that no AND/OR/NOT circuit of fan-in two with at most thirteen gates computes it. The target function is monotone: every gate of it is an AND or an OR of variables, so no NOT gate can appear in its own formula. The cut separates the two ways a hypothetical small circuit can spend its gates on negation: * `monotone` — the circuit uses no NOT gate at all. This is the combinatorial heart of the step: a monotone circuit of at most thirteen gates cannot collect the ten 
