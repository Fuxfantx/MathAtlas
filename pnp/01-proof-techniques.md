# P vs NP repository — proof-technique taxonomy

This is the mathematical spine of the repository, organized by **proof technique**, not by file
order. Each entry gives the idea, where it is used, and how it is encoded in Lean. Paths are
relative to `pequalnp-proofs/lean/PEqualNP/`.

## A. Circuit lower bounds

### A1. Shannon counting / descriptor count

**Idea.** A fan-in-two circuit with `s` gates has a finite description (gate types, wiring,
output). The number of descriptions below `s` is smaller than the number of Boolean functions on
`n` bits for `s ≈ 2^n/(4n)`, so some function has no small circuit.

**Where.** `MetaComplexity/L001` (every function has a `5·2^n` circuit), `L002` (Shannon's
`2^n/(4n)` lower bound), `MetaComplexity/Helpers/Counting`, `Helpers/Shannon`;
`CircuitLowerBounds/Helpers/Shannon`, `ShannonBound`.

**Lean shape.** Encode circuits as lists of gates and count them with `Finset`/`List`; compare
with `2^(2^n)` truth tables. The proof is a counting inequality, not a diagonalization.

**Recognition.** "descriptor", "counting argument", "fewer circuits than functions".

### A2. Shannon expansion / Lupanov upper bounds

**Idea.** Expand `f(x_0,…,x_{n-1})` on the first variable, recursively; or split the variables
into a small library of functions on `k` bits and a multiplexer on the rest (Lupanov), giving
`O(2^n/n)` size.

**Where.** `MetaComplexity/L001`, `L003`, `Helpers/Shannon`, `Helpers/LupanovTwoLevel`,
`Helpers/LupanovCount`; `CircuitLowerBounds/Helpers/ShannonBound`.

**Lean shape.** An explicit gate-list construction, evaluated by induction on the recursion; the
size bound is an arithmetic lemma (`omega`/`nlinarith`).

**Recognition.** "Shannon expansion", "multiplexer", "library of functions".

### A3. Gate elimination on graph functions

**Idea.** For the edge function `f_G(x) = OR_{uv∈E} (x_u ∧ x_v)`, a circuit must spend gates to
"pay" for edges and vertex-cover vertices. On graphs with long threads/forests, a **good leaf**
or a **run** lets one fix an input and delete enough gates to charge one edge plus its share of
the cover. Induction on the graph gives the exact bound `|E| + τ(G) − 1` (all gates counted,
NOT gates allowed) for these classes.

**Where.** `notes/note-1-edge-function-exact-size.md` is the readable case study;
`MetaComplexity/Helpers/CycleCore`, `CyclePathGates`, `CycleUpper`; the `L-meta-102/104/106/107`
route; `Outside/L_meta_5274` and the many `L_meta` gate-elimination files.

**Lean shape.** `SimpleGraph`/`Finset` edge lists; a recursive "delete a vertex / fix an input"
construction; `omega` for the arithmetic; explicit circuits for upper bounds. The reusable
implementation is an **abstract interpretation** (`MetaComplexity/Helpers/Elim`): a status domain
`Stat := const c | wire j`, a per-op `simplify` doing constant folding and copy propagation, and
an invariant `Inv` tying new wire `j` to the old circuit at `Fin.snoc y b`; `elim_len_lt` gives the
strict size drop. If no gate reads the fixed input, `Support.supp_noread` proves independence
instead. `ForestBound` packages the graph induction (`F_eq`, `restrict_false`/`restrict_true`,
`cov_insert`/`cov_swap`, `ncard_del1/2`).

**Recognition.** "good leaf", "run", "fix an input", "gate elimination", "cover number".

### A4. Cover circuit / star circuit upper bound

**Idea.** Given a vertex cover `C`, compute
`OR_{c∈C} (x_c ∧ OR_{v∈N(c)} x_v)`. The circuit uses one AND gate per cover vertex and an OR
chain; its size is `|E| + |C| − 1` (with sharing of edges). It is monotone and has a **star
profile**: each AND gate's owned edges share the center `c`.

**Where.** `MetaComplexity/Helpers/CoverCircuitGraph` (size/exactness),
`CoverCircB`, `CoverCircB2`, `CoverCircuitList`; `Outside/L_meta_8545` (star circuit for every
graph and vertex cover); `Outside/L_meta_1599` (every edge is owned).

**Lean shape.** Explicit gate lists (`Circuit`/`List Gate`), an invariant over the owner lists,
and a proof that the last wire is the OR of the owner gadgets. `L_meta_8545` proves
`Monotone2`, computes `graphFun`, `HasStarProfile`, and size `≤ |E| + τ − 1`.

**Recognition.** "cover circuit", "star profile", "owner", "vertex cover".

### A5. Edge ownership, star profile, and matching lower bounds

**Idea.** For a circuit computing `f_G`, every edge `uv` is **owned** by an AND gate that is true
at the input `1_uv` and has no earlier AND true there. If every AND gate's owned edges share a
vertex (star profile), then a single gate can own at most one edge of a fixed matching. A matching
of size `ν` therefore forces at least `ν` AND gates. For the projective plane of order 4, the
incidence graph has a perfect matching of size 21.

**Where.** `Defs/EdgeOwnership` (`Owns`, `HasStarProfile`, `EveryEdgeOwned`),
`Outside/L_meta_1599` (every edge owned for any `AndOrOnly` circuit),
`L_meta_7141`/`L_meta_8363` (gate-erasure lemmas inside a star-profile circuit),
`L_meta_5274` (a fooling-set/AND-pattern lower bound for a 26-input graph),
the 42-input projective-plane files (`L_meta_17473`, `L_meta_17475`, `L_meta_17567`,
`L_meta_18099`).

**Lean shape.** `SimpleGraph (Fin n)`, `gateVal n C j (pairInput u v)`, `InCone`, then a finite
or combinatorial argument that distinct matching edges need distinct gates. The projective-plane
case is often finished by `omega` after a support-count inequality.

**Recognition.** "owns", "star profile", "EveryEdgeOwned", "matching", "pairInput".

### A6. Circuit normalization and AND-count conversion

**Idea.** `Monotone2` circuits (AND/OR, fan-in at most two, constants and copies allowed; defined
in `Defs/MetaComplexityLgpMono`) are converted into a **normal form** `AndCountCircuit`: each gate
is an AND of two OR-sides; `size` is the **AND count**, OR is free; only `WellFormed` circuits are
circuits (a side naming a later gate is ignored, not an error); sides may be empty/overlap; the
output may be a vertex or a gate; every circuit is false at `∅`. Normalization removes dead gates,
copies, constants, and re-labels wires, preserving the function and not increasing the AND count.
This lets a finite search over small `AndCountCircuit`s prove a lower bound for all `Monotone2`
circuits.

Do not confuse the models: `Monotone2` (≤2, constants/copies) is not `TopForm.IsAO2` (exactly two
inputs, no constants, no copies), and `IsLeastAO` is least only *within* `IsAO2`. There is no
4-cycle condition in `AndCountCircuit`; `MetaComplexity.L112` gives the lower bound `3 ≤ s` for
the 4-cycle edge function, and `Helpers.ExactCycle4.size_iff` gives the exact size `3` (while its
cover number is 2).

**Where.** `Defs/AndCountCircuit`; the `Convert` construction in `Outside/L_meta_17473` (for the
42-input projective-plane case: from a `Circuit` to an `AndCountCircuit` with `size ≤ nAnd`);
`TopForm` (`IsAO2`), `ReadTwo`, `NestedCoverCircuit`; `Outside/L_meta_17881` (delete an
unread/dead gate, `nAnd` drops by at most one).

**Lean shape.** A structure of `size`, `leftVars`, `leftGates`, `rightVars`, `rightGates`,
`outVars`, `outGates`; a `WellFormed` acyclicity predicate; an invariant `Inv U state` saying the
stored forms evaluate to the circuit's wires on input set `U`. `Convert` is proved by folding the
gate list and maintaining `Inv`.

**Recognition.** "AndCountCircuit", "normal form", "Convert", "WellFormed", "size ≤ nAnd".

### A7. Fooling sets / protocol partitions

**Idea.** For a function with many pairwise-incompatible false inputs, each false input induces a
different pattern of AND-gate values; if two false inputs had the same pattern, their OR would be
a true input but monotonicity would force the circuit false. Hence `2^{nAnd}` must be at least
the size of the family. This is a Karchmer–Wigderson/protocol-partition style lower bound.

**Where.** `Outside/L_meta_5274` (130 quadrangles; `nAnd ≥ 8` for a 26-input Singer graph);
related `L_meta` lower bounds using `ReadTwo` trees.

**Lean shape.** Define a map from a finite index type to `{j // gate j is AND} → Bool`; prove it
injective by constructing an OR of two falsifying inputs and using the circuit's correctness;
then `Fintype.card_le_of_injective` plus `2^a` arithmetic.

**Recognition.** "fooling set", "protocol partition", "AND-gate pattern", "injective".

### A8. Finite exhaustive verification / reflection

**Idea.** When the remaining space is finite and small (after normalization/symmetry), enumerate
it inside Lean and let the kernel compute. `decide +kernel` is the trusted evaluator; no
`native_decide` is allowed.

**Where.** 11,005 files use `decide +kernel` (619,074 occurrences); 3,015 files' last proof step is
a `decide` step. Examples:
`Outside/L_meta_16463` (exact 6-input circuit search), `L_meta_17473` (`Plane`, `root_cards`,
`root_neigh`), `MetaComplexity/Helpers/CoverCircuitGraph` (finite graph checks),
`MetaComplexity/Helpers/TableSearch` (truth tables as `Nat` bitmasks; `wires_tabs`, a DFS
`reach`, and `lower_of_search` turning `reach … = false` into `¬ HasCircuitSize n f k`;
`ExactMaj3.maj3_size` is an application).

**Lean shape.** `by decide +kernel`, `set_option maxRecDepth … in`, `set_option maxHeartbeats …
in`; a decidable proposition over `Fin n`, `Finset`, `List`, or a bounded quantifier.

**Recognition.** "decide +kernel", "finite case check", "kernel-checked search".

### A9. Symmetry / orbit reduction

**Idea.** A finite search over all labelled graphs/circuits is too large; quotient by
automorphisms. Prove a small set of orbit representatives (`SingleOrbit`, `PairOrbit`,
`AllFive`), then transport lower bounds along `AdjEquiv` graph isomorphisms. The base cases are
checked by `decide +kernel`; the transport is a general lemma.

**Where.** `Outside/L_meta_17473` (`Stage`, `SingleOrbit`, `PairOrbit`, `floor_image`,
`lower_transport`), `L_meta_17475` (same `Plane` reflection), `L_meta_17567`/`18099`.

**Lean shape.** `V ≃ V` with `AdjEquiv e : ∀ a b, G.Adj a b ↔ G.Adj (e a) (e b)`; `Finset.image`;
`Lower (activeGraph plane S) k` transported along `e`.

**Recognition.** "orbit", "AdjEquiv", "reflection", "representative", "transport".

### A10. Switching lemma / random restrictions

**Idea.** A DNF of width `w`, hit by a random restriction with `l` stars, becomes a small-depth
decision tree with high probability; hence a small-depth circuit for parity would collapse to a
small DNF, contradiction. The formal proof uses Razborov's encoding of restrictions and a
counting bound.

**Where.** `CircuitLowerBounds/Helpers/Switching/{Core,CoreBasic,CoreCount,CoreEncode,CoreSem}`,
`Switching/{Chain,Round,Wire,Bridge}`; `Library/L034` is Håstad's bound (`n ≤ (c log₂ s)^(d−1)`).
**Status: closed.** `CoreSem.switchingSem` proves `Plan.SwitchingSem`, `Chain.stmt034_of_switching`
turns it into `Plan.Stmt034`, and `Library/L034` applies it. Some headers still say “CONJECTURE
until the checker accepts” — they are stale; the proof term is the authority. The approximation
route (`L007`) is a separate checked proof of parity ∉ AC0.

**Lean shape.** Ordered DNFs as lists of terms; restrictions with stars; canonical decision-tree
depth; `card_bad`/`card_bad_ratio`; a semantic certificate predicate; a union bound over gates.

**Recognition.** "switching lemma", "restriction", "star", "canonical depth", "certificate".

### A11. Polynomial approximation (Razborov–Smolensky)

**Idea.** A constant-depth circuit with AND/OR/NOT/MOD `p` gates of size `s` agrees with a
low-degree polynomial over `ZMod p` outside an `s/2^l` fraction of inputs. Parity (or MOD `q`)
cannot be approximated that well by low degree, so it is not in AC0[p].

**Where.** `CircuitLowerBounds/Helpers/Approx`, `Smolensky0–3`, `ParitySmol`, `ParityAssembly`,
`SmolenskyAvg`.

**Lean shape.** A probabilistic choice replaced by a finite count over all subsets; the
"approximation statement" is an explicit `Prop`. `Helpers/Approx` bundles polynomials, an
exceptional set `E`, per-wire degree bounds `((p−1)l)^d` and the counting bound
`E.card * 2^l ≤ m * 2^n` in `Approximated`; `approximated_step` is one gate and `approx` is the
interface. `ParitySmol` + `ParityAssembly` finish `L007`; `Smolensky3` gives `L008`.

**Recognition.** "approximation method", "low-degree polynomial", "MOD p", "AC0[p]".

### A12. Sign rank, Lindsey's lemma, discriminator

**Idea.** The inner-product sign matrix has high sign rank (Forster). A depth-two threshold
circuit with few bottom gates would give a low-rank approximation/rectangle decomposition,
contradicting Lindsey's bound `|∑_{A×B} M| ≤ √(|A||B|2^n)`. The discriminator lemma turns a
small-correlation gate into a large advantage for one bottom gate.

**Where.** `CircuitLowerBounds/Helpers/Lindsey`, `SignRank`, `Discriminator`, `Staircase`,
`ThresholdTop`, `ThrThrIP`, `ThrThrIPBound`, `WeightBound`.

**Lean shape.** Real matrices as functions, rectangle sums, orthogonal rows, sign patterns,
linear-threshold weights; `nlinarith`/`linarith` for the analytic inequalities.

**Recognition.** "sign rank", "Lindsey", "discriminator", "staircase", "inner product".

### A13. Threshold-circuit counting / Chow parameters / small weights

**Idea.** A threshold function is determined by its Chow parameters, so there are few threshold
functions; a depth-two threshold circuit is a composition of `K` threshold functions with one
top threshold, so few functions have such circuits. Small integer weights bound the code length.

**Where.** `CircuitLowerBounds/Helpers/ThrCount`, `WeightBound`, `EncodeThr`, `EncodeLength`,
`ThrThrClosure`, `ThrThrXor`.

**Lean shape.** `ThrCircuit` data, Chow-parameter injection, code length bounds, `Finset` counts.

**Recognition.** "Chow parameters", "depth-two threshold", "small weights", "encoding".

### A14. LRAT/SAT encoding of circuit existence

**Idea.** "There is a circuit of size `s` computing `f`" is encoded as a CNF `enc2 n s g rows`:
gate slots, operations, source wires, values on all rows, normal form, lexicographic order. An
UNSAT certificate for `enc2` (plus split cubes) proves a size lower bound. The encoding is
designed so a library lemma shows a real circuit makes it satisfiable; the certificate is
checked by the kernel.

**Where.** `Defs/LratEncoding` (`enc`, `enc2`, `enc2Cube`), `Outside/L_meta_3208` and
`L_meta_3644`/`3646` (concrete UNSAT certificates), `Outside/V_meta_9507__k4` (explicit 4-gate
circuit plus an LRAT refutation of size ≤ 3, with hex literals), `Outside/L_meta_19337` (a
13-line shim invoking a library LRAT certificate), `ProofComplexity`/`Search` proof encodings.

**Lean shape.** Literals as `Nat` (`2v` positive, `2v+1` negative), clauses as `List Nat`,
`FormulaSat`; a circuit-to-CNF satisfiability lemma; a verified UNSAT/proof certificate.

**Recognition.** "enc2", "LRAT", "CNF encoding", "UNSAT certificate", "split cube".

## B. Proof complexity

See `08-proof-systems.md` for a system-by-system table (carrier, refutation predicate, key
theorems).

### B1. Resolution, width, and Haken's pigeonhole bound

**Idea.** Resolution refutations of the pigeonhole principle are exponentially long. The
Beame–Pitassi simplification fixes a partial matching and shows surviving wide clauses shrink by
a constant factor per matching step; the wide-clause lemma guarantees a survivor for
`(n+1)/3` steps.

**Where.** `ProofComplexity/Helpers/{Critical,Greedy,WideClause,Matching,Completeness}`;
`ProofComplexity/L001…` route; `Search/Helpers/Tree` for tree-like versions.

**Lean shape.** Clauses as finite sets of literals; derivations as lists with an index
description; "critical assignment" as an equivalence `Fin(n+1) ≃ Option (Fin n)`; counting
surviving clauses.

**Recognition.** "pigeonhole", "critical assignment", "wide clause", "surviving clauses",
"matching".

### B2. Res(⊕): resolution over linear equations and rank

**Idea.** Lines are disjunctions of affine equations over `ZMod 2`; a refutation is a sequence of
axioms, cuts, weakenings. Rank/linear-algebra invariants (a line with high-rank forms, row-linear
spaces, closure of equations) force length lower bounds for bit pigeonhole.

**Where.** `ProofComplexity/Helpers/{Lin,LinBridge,BitPHP,SizeBound,RefIndex,RowLinear}`;
`Defs/ProofComplexity` definitions.

**Lean shape.** `LinEq V` as `(Finset V, Bool)`; `IsLinDerivation` indexed by lines; rank of a
set of forms; a "walk" from the empty clause toward axioms preserving local consistency.
`BitPHP.bphp_rank` is the exact statement `2^l ≤ 4 * linRank C` for some line `C`;
`SizeBound.bphp_size` gives the baseline `2^l * C(2^l+1,2) + 1 ≤ π.length` (about `n³/2`).

**Recognition.** "Res(⊕)", "linear equation", "rank", "row-linear", "bit pigeonhole".

### B3. Polynomial calculus: degree, Boolean axioms, pseudo-reduction

**Idea.** Polynomial calculus refutations derive `1` from the axiom polynomials by multiplication
and addition. Degree lower bounds can be proved by a **pseudo-reduction** operator `R` that kills
axioms and satisfies `R(X_v m) = R(X_v R m)`, or by a **moment reduction** to partial matchings.

**Where.** `ProofComplexity/Helpers/{PCToolkit,PseudoReduction,MomentReduction,MomentExt,DegreeBound,BoolVanish}`;
`Defs/ProofComplexity`.

**Lean shape.** `MvPolynomial` over `ZMod 2`; a degree-closed subspace; `PCDerivable`; linear
operators on polynomials; partial matchings and moment families.

**Recognition.** "polynomial calculus", "degree", "pseudo-reduction", "moment", "Boolean axiom".

### B4. Degree-to-size simulation

**Idea.** A short Res(⊕) refutation yields a low-degree polynomial calculus refutation (and
conversely, under conditions). The proof uses affine approximators of lines, echelon normal forms,
rank retention, and a greedy/common-multiplier argument. This transfers degree lower bounds to
size lower bounds.

**Where.** `ProofComplexity/Helpers/{DegSizePlan,DegSizeSim,DegSizeGain,DegSizeRank,
DegSizeArith,DegSizeAssembly,MonoRank,RankRetention,EchelonNF}`; `LinK*` for Res(k,⊕).

**Lean shape.** A degree-closed subspace `C`; `DegClosed`; `errRank`; quotient dimensions;
`EchelonNF` over the monomial basis; an assembly inequality. The final
`DegSizeAssembly.degree_to_size` states `exp(D²/(1024·|V|)) ≤ |π|` under `32w ≤ D`, `32 ≤ D`,
and no degree-`D` PC refutation.

**Recognition.** "degree to size", "approximator", "rank retention", "echelon normal form",
"common multiplier".

### B5. Expander/permutation counting

**Idea.** A random bounded-degree bipartite graph is a boundary expander; counting permutations
shows some choice of `b=8` permutations has the expansion property. Expanders are the hard
instances for graph pigeonhole and Res(⊕)/Res(k,⊕).

**Where.** `ProofComplexity/L043`; `ProofComplexity/Helpers/{ExpanderGraph,ExpanderDet,
ExpanderPerm,ExpanderArith,ExpanderAssembly,ExpanderSupp,GraphPHPReduction,
FunGraphPHPReduction}`.

**Lean shape.** Bipartite graphs as `Fin (n+1) → Finset (Fin n)`; permutation graphs; union bound
over choices; `Finset` counting; `omega`/`nlinarith`.

**Recognition.** "boundary expander", "permutation graph", "unique neighbours", "peeling".

### B6. Lifting / rectangle and triangle dags

**Idea.** A Res(lin) refutation can be converted into a **rectangle dag** (or triangle dag) over
the bit-pigeonhole point set; a communication/rectangle lower bound (Beame–Whitmeyer) then gives
a superpolynomial lower bound. The conversion cuts each line into pieces indexed by partial sums
of equations.

**Where.** `Search/Helpers/{RectConv,BW/Bridge,BW/Core,BW/Count,BW/Defs,BW/Restricted,
BWTri/Bridge,BWTri/Core,TriDag}`.

**Lean shape.** Points as pairs of halves; rectangles/triangles as sets; `aval`/`bval` partial
sums; `piece`/`piece_rect`; a dag of covers (`rectChain`); a rank measure (`BW/Count.rank_bound`,
`4·rank²`) and `BW/Core.adag_lower'`; `Finset` cardinality.

**Recognition.** "rectangle dag", "triangle dag", "bit pigeonhole", "rank", "cover".

### B7. Cutting planes completeness and RUP

**Idea.** Cutting planes is complete for unsatisfiable CNFs: a decision tree over variables
derives a clause for each branch, then combines the two children by addition and division by 2.
RUP (reverse unit propagation) clauses have short trivial resolution derivations.

**Where.** `Search/Helpers/CPComplete/Complete`, `CP/TriDag`, `RUP/Trivial`, `RUP/Quad`,
`RUPWitness/FromResolution`.

**Lean shape.** Integer linear inequalities as lines; a decision tree; a derivation by induction
on the tree; unit propagation as a chain.

**Recognition.** "cutting planes", "RUP", "unit propagation", "decision tree".

### B8. Sum-of-squares wall / pseudoexpectation

**Idea.** A parity system with no narrow Gaussian refutation has a pseudoexpectation of degree
`2D` for every `D` with `2D ≤ d`, so it has no SoS refutation of that degree. The construction
uses a signed block kernel that is PSD, and a valuation on sets.

**Where.** `Search/Helpers/Hierarchy/{Draft,Wall,WallClosure,WallFunctional,Kernel,Faithful,
Root,TseitinWidth}`; `Library/L115` is the recorded row: no width-`d` XOR refutation implies no
SoS refutation of half-degree `D` when `2D ≤ d`. `Root.sosWall_root` assembles
`Wall.sosWall_of` + `Kernel.kernelPSD`.

**Lean shape.** Real polynomials, `MvPolynomial`; a linear functional `pE`; PSD kernel as a sum
of squares; `Finset`/`Finsupp` sums; `pE_mul_self_nonneg`.

**Recognition.** "sum-of-squares", "pseudoexpectation", "wall", "kernel", "parity system".

## C. GCT: permanent vs determinant

### C1. Subspace method and tangent spaces

**Idea.** If `perm_m` has a determinantal expression of size `n`, then at a zero `y` of the
permanent, the affine space `y + L` on which the determinant's linear part vanishes lies inside
the permanent's zero set, with `dim L ≥ m² − n`. Conversely, a bound on the dimension of any
linear space through a zero inside `{perm=0}` gives a lower bound on `n`.

A parallel **smooth-form/Bézout** chain: `L057` restricts `perm_m` to a smooth form with
`(r−1)(d−1) ≥ Rm²`; `L034` gives `(r−1)^(h+1)` simple polar points; `L040` counts them by
weighted Bézout (`L038`/`L039`); `L041` turns the count into `(r−1)(h+1) ≤ 11n`; `L024` is the
resulting `(r−1)(d−1) ≤ 11n`; `L056`/`L074` assemble the border bound.

**Where.** `Gct/L035` (subspace reduction), `L044` (ceiling), `L050` (cone reduction),
`L051`/`L052` (Taylor conditions), `L061` (Fermat), `L062`, `L064` (assembly);
`L024` (smooth-form bound), `L034` (polar points), `L038`/`L039` (Bézout), `L040`/`L041`
(weighted count/arithmetic), `L057` (smooth restriction), `L056`/`L074` (border assembly);
`Gct/Helpers/{MainAssembly,Tangent,SmoothAssembly,Rung}`.

**Lean shape.** `MvPolynomial (Fin k) ℂ`, `Module.finrank`, affine subspaces, derivatives
(`pderiv`), Hessians, tangent spaces, inverse function theorem for the smooth hypersurface.

**Recognition.** "determinantal expression", "subspace method", "tangent", "Hessian", "adjugate".

### C2. Analytic/algebraic determinantal obstructions (not representation theory)

**Idea.** The repository's GCT route is **not** the multiplicity/occurrence-obstruction programme
of Mulmuley–Sohoni. A content search finds no representation-theoretic decomposition, highest
weights, plethysm, or occurrence obstruction under `Gct/`. What is formalized instead are four
analytic/algebraic obstruction families: (i) Hessian rank at zeros (Mignon–Ressayre type),
(ii) adjugate annihilator conditions, (iii) dimension bounds for linear spaces through zeros
(the subspace method), and (iv) Bézout/root-counting bounds for polar systems. The Hessian route
is `L018` (tangent space) → `L020` (`adj(M)` kills the determinant's Hessian radical) → `L019`
(`dim D + 3 ≤ 2n`) / `L021` (full-rank Hessian zeros) → `L061`/`L062` (Fermat/Kneser,
`dim L ≤ 4n + F`) → `L064`. These yield determinantal and border-determinantal lower bounds for
the permanent.

**Where.** `Defs/Gct` (`HasDetExpression`, `HasBorderDetExpression`, `orbitClosure`,
`paddedPerm`); `Gct/L018–L102`; `Gct/Helpers/{Tangent,DetHessian,PermHessian,HessKernel,
SubspaceReduction,MethodCeiling,FermatFromKneser,SmoothAssembly,Rung,Riffle}`. Only `L006` is a
genuine orbit-closure statement. `L016` is dead, `L020` is a corrected restatement, and `L027`'s
cubic assembly is conditional. `L056`/`L074` ("for every `R`, eventually `R·m² ≤ n`") are
**unconditional in Lean** and stronger than the bound the docstring attributes to
Landsberg–Manivel–Ressayre; it may be a known consequence (an `Ω(m³)` border bound is quoted
elsewhere), so audit the chain before citing.

**Lean shape.** `MvPolynomial (Fin k) ℂ`, `Submodule`, `finrank`, `pderiv`, Hessians,
`Matrix.adjugate`, tangent spaces, affine restrictions, Bézout counts. No `Subrepresentation`,
weights, or multiplicity API.

**Recognition.** "determinantal expression", "subspace method", "Hessian", "adjugate",
"Bézout", "polar system", "riffle rank" — not "occurrence obstruction".

### C3. Riffle rank

**Idea.** A tensor is decomposed into "riffle-basic" functions (two blocks); the riffle rank of
`pairId (Fin n)` is at most `3^{⌈log₂ n⌉}`, giving a lower bound against determinantal
expressions. The base case is an explicit three-term identity checked on 16 points, valid in
every characteristic.

**Where.** `Gct/Helpers/Riffle`, `RiffleBelow`, `L095–L097`, `Defs/RiffleRank`.

**Lean shape.** Finite types, `Finset` sums, explicit polynomial identities; `decide +kernel` for
the 16-point check; submultiplicativity under products.

**Recognition.** "riffle rank", "pairId", "tensor square", "three-term identity".

## D. Uniform complexity and barriers

### D1. Oracle separation (Baker–Gill–Solovay)

**Idea.** Enumerate oracle machines; diagonalize to build an oracle `B` with a language in
`NP^B \ P^B`; a padding argument builds `A` with `P^A = NP^A`. This shows relativizing proof
techniques cannot resolve P vs NP.

**Where.** `Library/L058` (enumeration/locality), `L059` (diagonal length test), `L060` (same
test in `NP^B`), `L061`/`L072` (padded oracle `P^A = NP^A`), `L062` (separation);
`Library/Helpers/{BGSSeparation,BGSDiagonal,OracleClock,OracleCanon,PaddedOracle}`.

**Lean shape.** Oracle machines as data; `Accepts M A t x`; a diagonal construction by recursion
on length; locality of oracle queries (`runFrom_congr`).

**Recognition.** "oracle", "diagonal", "BGS", "relativization".

### D2. Time hierarchy and circuit simulation

**Idea.** A machine running in time `t` has configurations of bounded size; encode each
configuration as bits and build a circuit of size `O((t+n+1)^3)` that simulates one step. This
connects uniform time to circuit size and supports hierarchy/padding arguments.

**Where.** `Library/L073`, `Library/L072`, `Library/Helpers/ExpClock*`, `NoCollapse`, `Patch`.

**Lean shape.** `Turing.FinTM2` configurations; one-hot labels/states; a window formula; an
inductive simulation circuit.

**Recognition.** "DTIME has circuits", "configuration", "one-hot encoding", "time hierarchy".

### D3. Natural proofs and their failure

**Idea.** A natural property is large and useful against small circuits. The natural-proofs
barrier says such properties would break pseudorandom functions. In this repository, the
hypothesis is shown **false** in a strong model with a MOD 2 gate: parity on a nonempty set of
positions is a single gate that accepts exactly half the cube, so no family can fool all small
circuits. This is a **definitional artifact** of allowing an unbounded-fan-in MOD 2 gate in the
circuit model, not a formalization of the Razborov–Rudich barrier. The real barrier content is the
fan-in-two conditional `Library/L086`/`L087`.

**Where.** `Library/Helpers/NaturalVacuous` (`hyp_false`), `Library/L093`;
`Library/L086`/`L087` for the fan-in-two conditional; `Defs/MetaComplexity` (`Large`,
`UsefulAgainst`).

**Lean shape.** Truth tables as `List Bool`; `Large`/`UsefulAgainst`; a parity/MOD 2 gate;
counting over `2^n` seeds.

**Recognition.** "natural proof", "largeness", "usefulness", "MOD 2" — but check whether the
model's gate set makes the statement vacuous.

### D4. Algebrization

**Idea.** Extend an oracle to its multilinear extension over finite fields; an algebrizing
simulation can collapse `NP^E` into `P^A`, showing the limits of algebraic oracle techniques.

**Where.** `Library/Helpers/{AlgCollapse,AlgCollapseBase,AlgCollapseFacts,AlgDiagonal,
AlgDiagonalParse,AlgEncode}`; `Library/L077`.

**Lean shape.** `GaloisField p k`, multilinear polynomials, extension oracles, diagonalization
with prefix-free codes.

**Recognition.** "algebrization", "multilinear extension", "extension oracle".

## E. Meta-complexity and minimum circuits

### E1. MCSP / partial MCSP

**Idea.** MCSP asks whether a truth table has a circuit of size `s`; partial MCSP asks for a
consistent total function. The repository defines them as languages over `Bool` with a unary
size bound, and proves basic containments/upper bounds.

**Where.** `Defs/MetaComplexity` (`MCSP`, `PartialMCSP`, `HasCircuitSize`, `Large`,
`UsefulAgainst`); `MetaComplexity/Helpers/Chain016`, `Coding`, `Columns`, `LocalCore`,
`LocalCoreWf`, `LocalClose`; rows `L027`–`L036`, `L045`, `L050`, `L051`.

**Locality obstruction.** `L027` is the coding bound
`|S| ≤ 2k·2^(m−m/(2k))`; `L028` is the parity corollary. `L030`/`L036` prove the core
`2^((n−3q)/(4q)) ≤ 8q(s+1)·#circuits` for the all-false image; `L033` turns it into a no-go for
`q^b ≤ n^a` with `2a < b`; `L045` refutes the locality-2 private-witness form; `L050`/`L051`
show a `q`-local construction exists. The obstruction is quantitative, not a missing definition.

**Lean shape.** `Language Bool`, truth tables `List Bool`, `tableIndex`, unary encoding, `NP`
verifiers from `Defs/Base`; `QueryLocal n q w` for locality, `PartialMCSP`, `encodePartial`.

**Recognition.** "MCSP", "truth table", "unary size bound", "partial function".

### E2. LGP / monotone LGP

**Idea.** The "last-gate problem" asks whether a circuit is minimal (or one gate above minimal);
the monotone version restricts to AND/OR fan-in-two. It is a promise problem in P; the proof
compares a given circuit with all smaller circuits.

**Where.** `Defs/MetaComplexityLgp*`, `MetaComplexity/L12318`, `L11096`, `Helpers/Chain016`.

**Lean shape.** `IsMinimalMonoCircuit`, `NearMinimalMono`, `MonoLgpYes/No`, `MonoLgpInP`;
quantification over all `Circuit`s; a computable decision procedure.

**Recognition.** "LGP", "last gate", "minimal circuit", "promise problem".

### E3. Minimum complex / escape window

**Idea.** For a Boolean function `f`, the minimum complex `M(f)` is a simplicial complex whose
facets are the gate sets of minimum circuits. The one-above family `M_1(f)` consists of gate sets
of circuits with `cc(f)+1` gates; the escape window is the least `k` such that every one-above
set reaches a padded one by flips changing at most `k` functions. This packages the local
structure of circuit minimization.

**Where.** `Defs/MinimumComplex` (`cc`, `IsFacet`, `IsForced`, `IsOneAboveFacet`, `FlipAdj`,
`escapeWindow`).

**Status.** At this commit the minimum-complex predicates are essentially **definition-only**:
`IsFacet`, `IsOneAboveFacet`, `IsReducedFacet` and `escapeWindow` occur only inside
`Defs/MinimumComplex.lean`. What other files consume is `MinimumComplex.Strict` (about 15
`Outside` rows on 9–11-input graphs). `cc` and `escapeWindow` are `sInf`, hence `0` on an empty
set; `escapeWindow = 0` conflates three cases. A facet is a set of *functions*, not a circuit;
strict size differs from `HasCircuitSize` on constants (2 vs 0/1).

**Lean shape.** `Finset (BoolFun n)`, `SimplicialComplex`-style predicates, `sInf`, predicates on
finite sets; `Relation.ReflTransGen`.

**Recognition.** "minimum complex", "facet", "forced vertex", "one-above", "escape window".

### E4. Cover promise / vertex cover

**Idea.** A promise vertex cover instance is a graph with a cover within one of minimum; it is
the combinatorial core of the coNP-hardness of the cover promise. The proof builds a graph and a
cover from a CNF formula.

**Where.** `MetaComplexity/Helpers/CoverPromise`, `CoverCircuitGraph`, `CoverCircuitList`;
`L103` (cover-within-one/minimum iff unsat), `L114` (conditional SATᶜ → LGP reduction).

**Lean shape.** `SimpleGraph`, `IsVertexCover`, a reduction from CNF; `Finset` cover;
`cvcGraph`/`cvcCover`; `LgpYes`/`LgpNo`/`LgpInP` for the transfer.

**Recognition.** "cover promise", "vertex cover", "promise problem".

## F. Proof engineering patterns (mathematical consequences)

### F1. Reduction/cut discipline

Hard steps are split into `R_` files: `T1 → … → Tk → S`. The children are independent posted
lemmas; a proof of each child closes the parent. This is the main way the fleet parallelizes open
problems. The Lean shape is a single theorem with 2–4 implications; the checker's `reduce` door
enforces that the children are closed propositions, distinct from `S` and `False`.

### F2. Normalization before search

Most finite lower bounds first normalize the object (circuit shape, graph labelling, line order)
and then enumerate a much smaller space. `AndCountCircuit`, `TopForm.IsAO2`, `ReadTwo` trees,
and `edgeGraph` are all normalization devices.

### F3. Monotonicity and support counts

Many bounds use only monotonicity: if a circuit is true at `1_uv`, it is true at any superset;
if it is false at a set, it is false at any subset. `EdgeOwnership`, `gateVal`, `pinReads`,
`support` counts and `InCone` turn this into combinatorial inequalities.

### F4. Reflection versus trusted computation

`decide +kernel` is used only for finite, decidable propositions; `native_decide` is forbidden.
Large searches are either (a) certified by a kernel-checked finite enumeration, (b) reduced to a
SAT/LRAT certificate, or (c) split into `R_` cuts. The checker rechecks the proof term and the
statement, not the search program's claims.

### F5. Arithmetic and asymptotics

`omega` handles linear integer arithmetic; `nlinarith`/`linarith` handle real inequalities;
`Finset` sums and binomial estimates are used for union bounds. Explicit constants (e.g. `73/81`,
`(81/73)^{(n+1)/3}`, `2^n/(4n)`) are preferred over asymptotic notation.

## G. Quantitative anchors (for recall)

These are the constants actually used by the checked statements; they are proof-specific, not
asymptotic folklore.

- **Shannon counting** (`MetaComplexity/L002`): for `n ≥ 5`, some function needs more than
  `2^n / (4n)` gates.
- **Lupanov** (`L003`): every function has `≤ 56 · 2^n / n` gates (for `n ≥ 1`).
- **Shannon expansion** (`L001`): `≤ 5 · 2^n` gates.
- **Parity ladder** (`L020`/`L025`/`L031`): `2(n−1)`, `3(n−1)`, `4(n−1)` lower bounds; `L026`
  gives a matching `4(n−1)` construction. Exact size is `4(n−1)`.
- **AC0 approximation** (`Helpers/Approx`): degree `((p−1)l)^d`, error `s · 2^n / 2^l`;
  parity assembly chooses `n = 16 · ((2l)^d + 1)^2` and `4q(n) < 2^l`.
- **Håstad** (`Library/L034`): `n ≤ (c · log₂ s)^(d−1)` for depth `d ≥ 2`.
- **Haken** (`L009`): resolution PHP needs `2^{εn}` lines; the formal greedy bound is
  `(81/73)^((n+1)/3)` (each partial-matching step keeps at most `73/81` of the survivors).
- **Res(⊕) rank** (`BitPHP.bphp_rank`): a refutation has a line of rank `≥ 2^l/4`.
- **Res(⊕) size** (`L036`): `exp(2^l/(32768 l²))`.
- **GCT subspace assembly** (`L064`): `3n ≥ 2m² − 10m + 11`.
- **GCT smooth-form bound** (`L024`): `(r−1)(d−1) ≤ 11n`.
- **Degree-to-size** (`DegSizeAssembly.degree_to_size`): if `32w ≤ D`, `32 ≤ D`, and no degree-`D`
  PC refutation exists, then `exp(D²/(1024·|V|)) ≤ |π|`.
- **MCSP locality** (`L030`/`L036`): `2^((n−3q)/(4q)) ≤ 8q(s+1) · #circuits`; `L033` is the
  no-go for `q^b ≤ n^a` with `2a < b`; `L045` refutes the locality-2 form.
- **BGS** (`Library/L062`, `L072`): `P^B ≠ NP^B` and `P^A = NP^A` for suitable oracles.
- **DTIME simulation** (`L073`): circuits of size `O((t+n+1)^3)`.
- **ELTO/Sperner** (`Search/Helpers/Width/LO`): a 0/1 linear form value has at most
  `C(k,k/2)` points; `count² · k ≤ 4^k`.

## H. How to recognize the route from a statement

- `Circuit`, `Monotone2`, `size`, `nAnd` → circuit lower bound / gate elimination.
- `AndCountCircuit`, `WellFormed`, `leftVars` → normalized AND-count finite search.
- `ReadTwo`, `Sk`, `ptv`, `tree2`, `Has2`, `Ty` → read-2 proof trees/incidence lower bounds.
- `SimpleGraph`, `edgeFinset`, `vertexCoverNum`, `Owns` → graph edge function / star profile.
- `ProofComplexity`, `Clause`, `LinEq`, `PCDerivable` → proof complexity.
- `Gct`, `permPoly`, `HasDetExpression`, `Submodule` → GCT/permanent.
- `Search`, `Tseitin`, `Rectangle`, `Triangle`, `SoS` → search/query/proof systems.
- `XorRefutable`, `SoSRefutable`, `IsPseudoExpectation`, `KernelPSD`, `sosWall` → SoS wall.
- `Library.MCSP`, `Lgp`, `MinimumComplex` → meta-complexity.
- `OracleP`, `OracleNP`, `L058`/`L059`/`L072` → BGS relativization.
- `decide +kernel` in the body → finite reflection; `omega` at the end → arithmetic assembly.
