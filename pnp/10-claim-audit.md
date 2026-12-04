# P vs NP repository — claim audit

Load-bearing claims in this atlas, checked against the `.lean` source at `f323a947b`. “Verified”
means the cited declaration/statement was opened; it does **not** mean every claim was replayed
in the kernel. Representative targets built after setup: `PEqualNP.MetaComplexity.L112`,
`PEqualNP.Library.L034` (switching), `PEqualNP.ProofComplexity.L009` (Haken), and
`PEqualNP.Library.L115`/`PEqualNP.Gct.L064` (SoS/GCT).

| # | Claim in the atlas | Source evidence | Verdict |
|---|---|---|---|
| 1 | The switching lemma is closed, despite stale “CONJECTURE” headers | `CircuitLowerBounds/Helpers/Switching/CoreSem.lean:134` (`switchingSem`), `Switching/Chain.lean:12` (`stmt034_of_switching`), `Library/L034.lean:8` | verified |
| 2 | `Gct/L016` is dead and `L020` is the corrected restatement | `Gct/L016Refutation.lean:7` proves the negation (1×1 case); `Gct/L020.lean:8` requires `2 ≤ n` | verified |
| 3 | The GCT route has no representation-theoretic occurrence/multiplicity API | content search over `Gct/`, `Defs/`; only univariate `rootMultiplicity` in `Gct/Helpers/GapLemma.lean`; one orbit-closure row `Gct/L006` | verified by search |
| 4 | `Gct/L056`/`L074` are unconditional in Lean | `Gct/L056.lean:11`, `Gct/L074.lean:6`: `∀ R m0, ∃ m ≥ m0, ∀ n, HasBorderDetExpression … → R*m² ≤ n` | verified |
| 5 | `L_meta_5274` proves `8 ≤ nAnd` and `18 ≤ nOr` on the 26-input Singer graph | `Outside/L_meta_5274.lean:1035` (`main_proof` conclusion) | verified |
| 6 | `L_meta_8545` builds a `Monotone2` star-profile circuit of size `≤ |E| + τ − 1` | `Outside/L_meta_8545.lean:448` (final theorem), `:397` (`main2`) | verified |
| 7 | `L_meta_1599` proves every edge is owned | `Outside/L_meta_1599.lean:188` | verified |
| 8 | `L_meta_17881` deletes a dead gate and has `size + 1 = old size`, `nAnd` drops at most one | `Outside/L_meta_17881.lean:33` (`delDead … .size + 1 = C.size`), final theorem `:385` | verified |
| 9 | `L_meta_16463` is a specific 6-input monotone-conversion search | `Outside/L_meta_16463.lean:6078` (final theorem with the `4008372960 * 2^32 + 4007717536` mask) | verified |
| 10 | `L_meta_17473` converts to `AndCountCircuit` and proves the `Plane` floor | `Outside/L_meta_17473.lean:401` (`Convert`), `:4785` (`Plane`) | verified |
| 11 | `L_meta_17473`/`17475` are one template; only the threshold line differs after namespace normalization | 4,850 lines each; raw `difflib` diff 55 changed lines, 1 after replacing `17473`→`17475` (the final 11–14 vs 15–18 line) | verified computationally |
| 12 | `L112` gives the 4-cycle lower bound; `ExactCycle4.size_iff` gives exact 3 | `MetaComplexity/L112.lean:5` (`… → 3 ≤ s`), `MetaComplexity/Helpers/ExactCycle4.lean:53` (`HasCircuitSize 4 cyc4 s ↔ 3 ≤ s`) | verified |
| 13 | Haken uses the `73/81` greedy factor and `(81/73)^((n+1)/3)` | `ProofComplexity/Helpers/Greedy.lean:177` (`greedy_bound`), `WideClause.lean:55` (`medium_wide`) | verified |
| 14 | `bphp_rank` is `2^l ≤ 4·rank`; `bphp_size` is `2^l·C(2^l+1,2)+1 ≤ length` | `ProofComplexity/Helpers/BitPHP.lean:839`, `SizeBound.lean:189` | verified |
| 15 | `L036` is `exp(2^l/(32768·l²)) < length` for `32 ≤ l` | `ProofComplexity/L036.lean:8` | verified |
| 16 | The GCT smooth-form bound `(r−1)(d−1) ≤ 11n` is `L024`, assembled from `L034`, `L040`, `L041` (and `L038`/`L039` Bézout) | `Gct/L024.lean:8`, `L034.lean:8`, `L040.lean:7`, `L041.lean:5` | verified |
| 17 | `L_meta_19337` is a 13-line shim invoking `Library.LRAT.Floor301Cert` | `Outside/L_meta_19337.lean:9`; file is 13 lines | verified |
| 18 | `L_meta_1483`/`1484` are 14-/26-input instantiations; `1484` gives 38 gates | `L_meta_1483.lean` statement (`Fin 14`, `20 ≤ size`); `L_meta_1484.lean` (`Fin 26`, `38 ≤ size`) | verified |
| 19 | `L_meta_17567` adds a 6-edge structural witness to the `Plane` floor | `Outside/L_meta_17567.lean:4591` (existential `x11.card = 6` witness) | verified |
| 20 | `L_meta_17473` `Plane` gives support bounds `support(v)+16 ≤ size` and `support(p,l)+14 ≤ size` | `Outside/L_meta_17473.lean:4786` | verified |
| 21 | The natural-proofs `L093` result is vacuous in the MOD-2 gate model; the real content is `L086`/`L087` | `Library/Helpers/NaturalVacuous` and `Library/L093`; `Defs/CircuitLowerBounds` includes `GateOp.mod` | verified by reading statements |
| 22 | `L_meta_17473`/`17475` use `from_certified_orbits` with orbit data | `Outside/L_meta_17473.lean:4788` (`Stage.from_certified_orbits`), `singleEquiv`, `pairAll`, `allFive` | verified |
| 23 | `L027` is the coding bound `|S| ≤ 2k·2^(m−m/(2k))` | `MetaComplexity/L027.lean:6` | verified |
| 24 | `L030`/`L036` prove the local-core inequality `2^((n−3q)/(4q)) ≤ 8q(s+1)·#circuits` | `MetaComplexity/L030.lean:9`, `L036.lean` | verified |
| 25 | `L033` is the `2a < b` no-go; `L045` refutes locality 2; `L050`/`L051` construct a local map | `MetaComplexity/L033.lean:8`, `L045.lean:4`, `L050.lean:4`, `L051.lean:4` | verified |
| 26 | BGS: `L058` enumeration/locality, `L059` diagonal, `L060` NP verifier, `L062` separation, `L061`/`L072` padding | `Library/L058.lean:7`, `L059.lean:7`, `L060.lean:6`, `L061.lean:7`, `L062.lean:6` | verified |
| 27 | GCT Hessian chain: `L018` tangent, `L020` adjugate, `L019` dimension, `L021` full-rank zeros | `Gct/L018.lean:7`, `L019.lean:8`, `L020.lean:8`, `L021.lean:10` | verified |
| 28 | GCT Fermat/Kneser: `L061` gives `3·dim ≤ M`; `L062` gives `dim L ≤ 4n + k` | `Gct/L061.lean:9`, `L062.lean:12` | verified |
| 29 | Degree-to-size: `degree_to_size` gives `exp(D²/(1024·|V|)) ≤ |π|` under `32w≤D`, `32≤D`, and no degree-`D` PC refutation | `ProofComplexity/Helpers/DegSizeAssembly.lean:57` | verified |
| 30 | The simulation links are `DegSizeGain.greedy`, `RankRetention.rank_retention`, `DegSizeRank.monoRank_used` | `DegSizeGain.lean:402`, `RankRetention.lean:208`, `DegSizeRank` | verified |
| 31 | `L115` is the SoS wall: no width-`d` XOR refutation implies no half-degree `D` SoS refutation when `2D ≤ d` | `Library/L115.lean:7` | verified |
| 32 | The SoS wall is assembled from `Kernel.kernelPSD`, `Wall.sosWall_of`, `Root.sosWall_root` | `Hierarchy/Kernel.lean:59`, `Wall.lean:79`, `Root.lean:34` | verified |
| 33 | `RectConv.resLinQ_to_rectDag` converts a Res(lin) refutation to a rectangle dag | `Search/Helpers/RectConv.lean:452` | verified |
| 34 | `BW/Core.adag_lower'` is the rectangle-dag lower bound; `BW/Count.rank_bound` is the counting link | `Search/Helpers/BW/Core.lean:419`, `BW/Count.lean:183` | verified |
| 35 | `L103` gives a vertex cover within one, minimum iff the CNF is unsatisfiable | `MetaComplexity/L103.lean:6` | verified |
| 36 | `L114` is the conditional SATᶜ → LGP reduction: reduction + `LgpInP` implies `SAT ∈ P` | `MetaComplexity/L114.lean:9` | verified |
| 37 | `ReadTwo` defines `Sk`/`ptv`/`tree2`/`Has2`/`fpl`; `tree2` requires at least one AND and exactly 1–2 reads of each endpoint | `Defs/ReadTwo.lean:125`, `:132`, `:146`, `:154`, `:411` | verified |
| 38 | `L_meta_17415` (Fano 14-input) and `L_meta_17766` (26-input) use ReadTwo/EdgeOwnership on incidence graphs | `Outside/L_meta_17415.lean:1430`, `Outside/L_meta_17766.lean:586` | verified |
| 39 | `tseitin_width` gives clauses ≤3 for degree≤3; `tseitin_unsat` is the double-counting unsatisfiability | `Search/Helpers/Tseitin.lean:39`, `:105` | verified |
| 40 | `splitGrid_exists`/`bigComp` and `tseitin_duplicator`/`duplicator_no_narrow_refutation` feed `L002Refutation` | `SplitGrid.lean:210`, `:119`; `Tseitin.lean:251`; `Duplicator.lean:91`; `Search/L002Refutation.lean:6` | verified |
| 41 | `L043` proves existence of bounded-degree bipartite boundary expanders via 8 permutations | `ProofComplexity/L043.lean:10`; `ExpanderAssembly.lean:17` | verified |
| 42 | The expander union bound uses `permGraph_trap`, `permCount`, `arith` (`s₀ = 100000`) | `ExpanderDet.lean:46`, `ExpanderPerm.lean:18`, `ExpanderArith.lean:103` | verified |

## What is still not audited

- Every one of the 13,808 `Outside` statements (the atlas samples, with full indexes).
- The semantic faithfulness of the paper-level chains (Haken, Res(⊕), GCT, algebrization) to the
  cited literature; the Lean statements are checked against the repo's definitions, not the
  papers.
- A fresh kernel replay of all 13,808 rows: only `L112`, `L034`, `L009`, and
  `L115`/`Gct/L064` were built as smoke tests.
- The exact status of every route at the desk; only the file-level status is recorded here.

## How to re-check a claim

1. Open the cited `.lean` file at the line.
2. Read the full theorem statement (the catalogue truncates at 1,600 characters).
3. Check the imports and whether the theorem is a `Stmt…` interface or an assembly.
4. For a route claim, follow the `R_` cuts and the desk metadata; a checked `L_` file is only one
   lemma.
