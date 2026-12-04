# P vs NP repository — route map

A directory-by-directory map of what the in-house modules are trying to prove, and how the
`Outside` files attach to them. This is a reading order, not a dependency proof.

**Row ids are per namespace.** `CircuitLowerBounds.L005` is “some language is not in P/poly”;
`MetaComplexity.L005` is “P ⊆ P/poly”. Local numbering is sparse by design (desk statement ids,
not file indices), so always qualify an `L###` with its directory.

## 1. `Defs/` — the language everything is stated in

| File | Content |
|---|---|
| `Base.lean` | Mathlib `Turing.FinTM2`; `ComputableInTime`, `DecidableInPolyTime`, `DTIME`, `P`, `NP`, `PolyTimeReducible`, `NPHard`, `NPComplete`. |
| `Classes.lean` | `coNP`, `EXP`, `NEXP`. |
| `CircuitLowerBounds.lean` | `GateOp` (AND/OR/NOT/MOD/MAJ), `Gate`, `Circuit`, `wires`, `eval`, `size`, `depth`, `SIZE`, `SIZE_DEPTH`, `AC0`, `ACC0`, `TC0`, `THRTHR`, `PPoly`, `ThrCircuit`. |
| `AndCountCircuit.lean` | AND-count normal form: `size` is the number of AND gates; gates are ANDs of two OR-sides. |
| `MetaComplexity.lean` | `FanInTwo`, `HasCircuitSize`, truth tables, `MCSP`, `PartialMCSP`, `Large`, `UsefulAgainst`, `Consistent`. |
| `MetaComplexityLgp*.lean` | the last-gate problem, local/sparse variants, monotone LGP. |
| `MinimumComplex.lean` | `cc`, minimum circuits, gate sets, the minimum complex, one-above family, escape window. |
| `ProofComplexity*.lean` | resolution, Res(⊕)/Res(lin), polynomial calculus, cutting planes, proof-system encodings. |
| `Search*.lean` | CNF/SAT, decision trees, RUP, cutting planes, search games. |
| `Gct.lean`, `Expanders.lean`, `BranchingProgram.lean` | GCT, expanders, branching programs. |
| `LratEncoding.lean` | CNF `enc`/`enc2` for “a circuit of size `s` computes `g` on these rows”, with split cubes for UNSAT certificates. |
| `EdgeOwnership.lean`, `TopForm.lean`, `ReadTwo.lean`, `NestedCoverCircuit.lean`, `Represents.lean` | the circuit-lower-bound toolkit: edge ownership, canonical forms, read-2 trees, graph functions. |

`Defs.lean` imports all of these; a recorded statement may speak only of this root and Mathlib.

## 2. `CircuitLowerBounds/` — standard circuit complexity

The route is a sequence of structural and lower-bound lemmas (`L001`…`L041`):

- **Structural inclusions.** `SIZE` monotone (`L001`), `AC0 ⊆ ACC0` (`L002`), `P ⊆ P/poly`
  (`L006`), `P ⊆ SIZE((n+2)2^n)` (`L004`), a language outside `P/poly` (`L005`).
- **Shannon/Lupanov/counting.** `L002` of `MetaComplexity` is Shannon's counting bound; the
  helpers `CircuitLowerBounds/Helpers/Count` and `ShannonBound` provide the descriptor count.
- **Parity ladder.** In the same `HasCircuitSize` model, `MetaComplexity/L020`, `L025`, `L031`
  give `2(n−1)`, `3(n−1)`, `4(n−1)` lower bounds, and `L026` gives a matching `4(n−1)` upper
  construction. These are improvements, not rivals: together they pin parity's size to `4(n−1)`.
- **Hierarchy by compression oracle.** `MetaComplexity/L004` assumes the negation
  (`HasCircuitSize f (5s) → HasCircuitSize f s`) and uses it as a compression oracle:
  `add_minterm` costs `2n+2 ≤ 4s`, then `hno` compresses back to `s`; induction over a `Finset` of
  points contradicts counting. This is not the textbook counting proof.
- **Exact small sizes.** `L012` OR `n−1`, `L102` path `n+n/2−2`, `L106` cycle `n+⌈n/2⌉−1`,
  `L112` 4-cycle `3`, `L100` MAJORITY-of-3 `4`. These are the calibration points for gate
  elimination and finite search.
- **AC0 and MOD.** Parity ∉ AC0 (`L007`), MOD `q` ∉ AC0[p] for distinct primes (`L008`), via the
  polynomial approximation method (`Helpers/Approx`, `Smolensky0–3`, `ParitySmol`, `ParityAssembly`).
- **Switching lemma (closed).** `Helpers/Switching/{Core,CoreBasic,CoreCount,CoreEncode,CoreSem}`
  and `Switching/{Chain,Round,Wire,Bridge}` formalize Håstad's switching lemma on the project's
  circuit model. `CoreSem.switchingSem` proves the semantic hypothesis, `Chain.stmt034_of_switching`
  produces `Plan.Stmt034`, and `Library/L034` states the depth/size bound
  `n ≤ (c log₂ s)^(d−1)`. Some headers still say “CONJECTURE”; they are stale. The approximation
  method (`L007`) is a separate checked parity-not-AC0 proof.
- **Threshold circuits.** `TC0` contains majority (`L012`), parity is in `THRTHR` (`L014`),
  `THRTHR` has a language outside polynomial size (`L018`), threshold-circuit encodings
  (`L017`, `Helpers/EncodeThr`, `EncodeLength`), small weights (`L025`), closure/complement
  (`L029`, `L030`), depth-3 circuits (`L031`).
- **Sign rank/discriminator.** Lindsey's lemma (`L016`), inner product not in `THRTHR` (`L026`),
  discriminator (`L019`–`L023`), staircase/weight bounds (`Helpers/{Staircase,ThresholdTop,
  WeightBound,ThrThrIP,ThrThrClosure}`).
- **SAT.** SAT sensitivity/decision-tree lower bounds (`L037`), SAT not in linear size (`L040`),
  depth lower bounds (`L039`/`L041`).

## 3. `MetaComplexity/` — meta-complexity and minimum circuits

Three arcs:

### 3.1 Shannon/Lupanov/hierarchy

`L001` (every function has `5·2^n` gates), `L002` (Shannon's `2^n/(4n)` lower bound), `L003`
(Lupanov `56·2^n/n` upper bound), `L004` (circuit-size hierarchy), `L019` (SIZE as a language of
truth tables).

### 3.2 MCSP, partial MCSP, natural properties

`L007` MCSP ∈ NP, `L008` MCSP ∈ P ⇒ large useful properties, `L009` NP-hard MCSP ⇒ NEXP outside
NP∩P/poly, `L010` P=NP ⇒ MCSP ∈ P, `L016` partial MCSP, `L017`/`L021` verifier,
`L034`/`L037` natural properties from MCSP, `L053`–`L055` encodings of partial truth tables.
The `QueryLocal` arc (`L029`–`L052`) formalizes the locality of a reduction from parity to
MCSP/partial MCSP: `L027`/`L028` are a weak coding lemma and parity corollary; `L029`/`L030`/`L036`
give the local-map obstruction; `L035`/`L050` construct a `q`-local reduction and `L051` shows the
hypotheses are satisfiable; `L045` **refutes** the locality-2 form. The obstruction is
quantitative, not local: 1-local or `q`-local reductions make every input have a small-circuit
table (`L041`/`L043`).

### 3.3 LGP, minimum complex, cover promise

`L095` existence of LGP yes/no instances; `L103` promise cover within one / minimum iff unsat;
`L114` SAT-to-LGP reduction (LGP ∈ P ⇒ SAT ∈ P). `MinimumComplex` defines `cc`, facets, forced
vertices, one-above sets and `escapeWindow`, but at this commit those predicates are
**definition-only**: other files consume `MinimumComplex.Strict` (about 15 `Outside` rows on
9–11-input graphs). `L12318`/`L11096` are the threshold/representation bridge;
`Helpers/CoverPromise` and `CoverCircuitGraph` formalize vertex cover and the cover circuit
`|E| + τ − 1`.

## 4. `ProofComplexity/` — proof systems

- **Resolution/PHP.** `L001`/`L002` soundness, `L003`/`L004` PHP satisfiable/unsatisfiable,
  `L005`/`L006` completeness, `L008` width–size, `L009` Haken exponential lower bound, `L011`
  wide-clause lemma, `L030` short resolution refutation. Helpers: `Critical`, `Greedy`,
  `WideClause`, `Matching`, `Completeness`.
- **Res(⊕).** `L012` soundness, `L013` resolution-to-Res(⊕), `L014`–`L017` PHP lower bounds,
  `L020`–`L023` bit-PHP lower bounds. Helpers: `Lin`, `LinBridge`, `BitPHP`, `SizeBound`,
  `RefIndex`, `RowLinear`.
- **Polynomial calculus.** `L024` multiplication, `L025` substitution, `L026`/`L027`/`L028`
  bit/functional PHP degree lower bounds, `L029` moment extension, `L031` bit→functional,
  `L032` row-linear, `L038`–`L040`. Helpers: `PCToolkit`, `PseudoReduction`,
  `MomentReduction`, `MomentExt`, `DegreeBound`, `BoolVanish`.
- **Degree-to-size.** The `DegSize*` helpers (`Plan`, `Sim`, `Gain`, `Rank`, `Arith`,
  `Assembly`, `MonoRank`, `RankRetention`, `EchelonNF`) turn a degree lower bound into a size
  lower bound for Res(⊕)/Res(k,⊕); the final `degree_to_size` gives
  `exp(D²/(1024·|V|)) ≤ |π|` under `32w ≤ D`, `32 ≤ D`.
- **Expanders.** `ExpanderGraph`, `ExpanderDet`, `ExpanderPerm`, `ExpanderArith`,
  `ExpanderAssembly`, `ExpanderSupp`, `GraphPHPReduction`, `FunGraphPHPReduction`: a random
  bounded-degree graph is a boundary expander; the existence proof is a union bound over
  **8 permutations**, not a random-restriction argument. `L043` is the recorded existence row.
- **Statement/assembly split.** Many helpers define a `Stmt… : Prop` interface and an assembly
  theorem taking it as a hypothesis (`PhpFinal.php_not_poly`, `LinKWire`, `LiftRankPlan`,
  `Hierarchy/Wall`, `DegSizeArith.final_of_assembly`). A reader who stops at the helper can
  misreport a result as conditional; the corresponding `L` file often discharges the interface.
  Docstrings can lag: `LiftRankPlan`, `LiftQuadDefs`, `Hierarchy/Draft` still say “not a result”
  even though `L065`/`L072`/`L074`/`sosWall_root` use them.
- **Semantic weakening fault line.** `Search/L004Refutation` proves there is no superpolynomial
  Res(lin)/ℤ lower bound on bit pigeonhole under semantic weakening (polynomial dag refutations
  exist); `L051` makes Res(k,⊕) with full semantic weakening trivialising. Lower bounds must
  name the weakening relation. The bit-PHP picture is three separate results (rank, axiom count,
  size), not one composed rank→size theorem.
- **Definition pinning.** `L062`/`L070` prove that a rule-by-rule, index-based restatement of the
  Res(⊕) predicate is equivalent to `IsLinRefutation`; `L068`/`L069` re-record `L054`/`L059`.
  These guard against a definition change silently changing a recorded statement.
- **Search layer.** The `Search/` helpers are consumed by the recorded statements `Library/L090`,
  `L102`–`L112`, `L116`; they are not unreferenced.

## 5. `Search/` — search, query, and algebraic proof systems

- `Helpers/Tseitin`, `Graph`, `SplitGrid`: Tseitin formulas on degree-≤3 graphs; split-grid graphs
  keep a big component after deleting few edges.
- `Helpers/Duplicator`: a Duplicator strategy in the `(k+1)`-pebble game rules out width-`k`
  resolution. `L002Refutation` applies it to Tseitin formulas on split grids: no fixed width `k`
  decides 3-SAT.
- `Helpers/RectConv`, `BW/*`, `BWTri/*`, `TriDag`: convert Res(lin) refutations to rectangle
  dags/triangle dags; prove rank/counting lower bounds (Beame–Whitmeyer).
- `Helpers/CPComplete/Complete`: cutting planes completeness via decision trees.
- `Helpers/RUP/*`, `RUPWitness/*`: RUP clauses and their resolution derivations.
- `Helpers/Hierarchy/*`: the SoS wall — a PSD kernel/pseudoexpectation showing that parity has no
  low-degree SoS refutation. `Root.sosWall_root` → `Library/L115`: no width-`d` XOR refutation
  implies no SoS refutation of half-degree `D` when `2D ≤ d`.
- `Helpers/Width/*`: Erdős–Littlewood–Offord/Sperner bounds and a width lower bound for Res(lin)
  over the integers.

## 6. `Gct/` — permanent vs determinant

**What it is not.** This route contains **no representation-theoretic occurrence/multiplicity
obstruction**; there is no `Subrepresentation`, highest-weight, plethysm or multiplicity API
under `Gct/`. It is an analytic/algebraic route: subspace dimension bounds, Hessian/adjugate
conditions, tangent spaces, and Bézout/root counting. Only `L006` is a genuine orbit-closure
statement. This is the largest gap between the GCT programme and what is formalized.

- `L001`–`L010`: determinantal expressions, padding, size lower bounds `m² ≤ 2n`.
- `L012`–`L020`: derivatives/Hessians, adjugate, singular points, tangent conditions. `L016` is
  dead (`L016Refutation` proves its negation via the 1×1 case); `L020` is the corrected
  restatement.
- `L021`–`L034`: linear spaces through zeros, subspace method, cone reduction, Fermat/Kneser,
  polar systems and Bézout/root counts.
- `L035`/`L044`/`L050`: the subspace method and its ceiling; `L061` Fermat; `L062` bound at the
  special zero; `L064` assembly `3n ≥ 2m² − 10m + 11`.
- `L027` is a conditional cubic assembly; `L056`/`L074` are **unconditional in Lean** and state
  the stronger “for every `R`, eventually `R·m² ≤ n`” border bound (possibly a known consequence
  of the quoted `Ω(m³)` bound). Audit `L057 → L024 → L023 → L056 → L074` before citing; this is a
  research claim to verify, not a literature theorem established by this repo alone.
- `L095`–`L097`: riffle rank and the explicit three-term identity for `pairId (Fin 2)`.
- `Helpers/{Tangent,DetHessian,PermHessian,HessKernel,SubspaceReduction,MethodCeiling,
  FermatFromKneser,SmoothAssembly,Rung,Riffle,RiffleBelow}`.

## 7. `Library/` — uniform complexity and barriers

- `L001`–`L020`: P/NP/coNP/EXP/NEXP basics, reductions, NP-completeness, hierarchy.
- `L021`–`L041`: time bounds, SAT in NP, 2-SAT in P, NP-completeness of SAT/3-SAT, closure.
- `L058`–`L062`: BGS. `L058` enumerates `P^A` by deciders with polynomial oracle locality;
  `L059` diagonalizes to a length test outside `P^B`; `L060` puts that test in `NP^B`; `L062`
  concludes `P^B ≠ NP^B`. `L061`/`L072` build the padded oracle with `P^A = NP^A`.
- `L073`: DTIME simulation by circuits of size `O((t+n+1)^3)`.
- `L077`: algebrizing collapse `NP^E ⊆ P^A` (multilinear extension `E`, `FieldCodes`,
  `extOracle`); helpers `Helpers/AlgCollapse*`.
- `Helpers/{BGSSeparation,BGSDiagonal,OracleClock,OracleCanon}`: oracle machine locality and
  diagonal construction.
- `Helpers/NaturalVacuous` (`L093`): the natural-proofs hypothesis fails in the MOD-2 model,
  because the circuit model has an unbounded-fan-in MOD 2 gate. This is a definitional artifact,
  not a formalization of Razborov–Rudich; the real barrier content is the fan-in-two conditional
  `L086`/`L087`.
- `Helpers/BranchingProgramSanity`, `ExpClock*`, `NoCollapse`, `Patch`: branching programs,
  exponential clocks, non-collapse/padding.

## 8. `Outside/` — the fleet's one-file proofs

The bulk. The useful clusters:

- `L_meta_*` (12,643 files): lemmas for the meta-complexity/circuit route. Many are finite
  `decide +kernel` checks, gate-elimination inductions, cover/star-circuit constructions, or
  reductions. The readable docstrings are a small fraction (402 files); use the theorem
  statements and the in-house helpers.
- `R_meta_*` (3,723): cuts/reductions of hard meta steps; median 41 lines.
- `V_meta_*` (354): value steps, often concrete numerical/search certificates.
- `L_lib_*` (358): library route lemmas (P/NP, oracles, hierarchy, natural proofs).
- `L_pcx_*` (126): proof-complexity route lemmas (resolution/PC/Res(⊕)).
- `L_gct_*` (65): GCT route lemmas (permanent, tangent, riffle).
- `L_clb_*` (37): circuit-lower-bound route lemmas (AC0, threshold, SAT).

### 8.1 Representative Outside templates

| File | What it teaches |
|---|---|
| `L_meta_614` | the reusable `n + τ ≤ size + 1` lower bound; legacy namespace shape |
| `L_meta_1483`/`1484` | instantiations on 14- and 26-input incidence graphs; `1484` gives 38 gates for the order-3 plane; inline port because imports are restricted |
| `L_meta_6738` | canonical monotone → `AndCountCircuit` conversion interface |
| `L_meta_6782` | automorphism tables + chunked `decide +kernel` + lifter to `G ≃g G` |
| `L_meta_17154` | circuit → `BDag` compilation + potential function on cycle sets |
| `L_meta_10548` | `Sig = BitVec 512` model, `Atlas`/`checkRow`, `solve (fullBound …)` term proof |
| `V_meta_9507__k4` | value step: explicit 4-gate circuit + LRAT refutation of size ≤ 3 |
| `L_meta_19337` | 13-line shim invoking `Library.LRAT.Floor301Cert` |
| `R_meta_3364_1` | 319-line three-way cut; children are the new gaps |
| `R_meta_4504_1` | 44-line three-way cut on NOT-gate structure |

## 9. How the routes connect

```
Defs (machines, circuits, proof systems, GCT, meta-complexity)
  ├─ Library: P/NP/oracles/hierarchy/natural proofs/algebrization
  ├─ CircuitLowerBounds: Shannon/AC0/switching/threshold/sign-rank
  ├─ MetaComplexity: MCSP/LGP/minimum complex/cover promise
  │    └─ Outside L_meta/R_meta/V_meta: the large fleet route
  ├─ ProofComplexity: resolution/Res(⊕)/PC/degree-size/expanders
  ├─ Search: Tseitin/rectangle/CP/SoS
  └─ Gct: determinantal complexity/subspace method/riffle
```

The `Outside` files attach at the leaves: a posted lemma from a route is proved by a new file
that may import the route's helper modules, and an `R_` file splits a hard leaf into smaller
posted leaves. A route is “closed” only when its leaves and cuts are all checked; a file being
on `main` means that one lemma is checked, not that the route's headline is proved.

## 10. Reading order

1. `Defs/CircuitLowerBounds.lean`, `Defs/AndCountCircuit.lean`, `Defs/EdgeOwnership.lean`.
2. `notes/note-1-edge-function-exact-size.md` (the exact graph-function story).
3. `CircuitLowerBounds/Helpers/{Count,Approx,Switching}`, then the corresponding `L` files.
4. `MetaComplexity/L001–L004`, `Defs/MetaComplexity`, `Defs/MinimumComplex`, then the
   `MetaComplexity/Helpers/{CycleCore,CoverCircuitGraph,Deg2*}` cluster.
5. `ProofComplexity/Helpers/{Critical,BitPHP,DegSizePlan,ExpanderAssembly}`.
6. `Search/Helpers/{Tseitin,Duplicator,RectConv,Hierarchy/Wall}`.
7. `Gct/L035`, `L044`, `L064`, `L095`.
8. `Library/Helpers/{BGSSeparation,NaturalVacuous,AlgCollapse}`.
9. `Outside/L_meta_17473`/`17475` (the projective-plane finite lower-bound template),
   `L_meta_5274` (fooling set), `L_meta_8545`/`1599`/`17881` (cover/star/gate deletion).
