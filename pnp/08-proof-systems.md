# P vs NP repository — proof-system table

A one-page map of the proof systems formalized under `Defs/ProofComplexity*` and `Defs/Search*`,
with the key lower-bound theorem families. Paths are relative to
`pequalnp-proofs/lean/PEqualNP/`.

## 1. The systems

| System | Carrier / rule shape | Refutation predicate | Key results | Technique |
|---|---|---|---|---|
| **Resolution** (`Defs/ProofComplexity.lean`) | `Clause V = Finset (V × Bool)`; one variable resolved per step; **no weakening** | `IsRefutation F π`: newest-first derivation ending in `∅` | `L001`/`L002` soundness; `L003`/`L004` PHP sat/unsat; `L008` width–size; `L009` Haken `(81/73)^((n+1)/3)`; `L011` wide clause | critical assignments, restriction, medium/wide dichotomy, swap injection |
| **Res(⊕)** (`Defs/ProofComplexityLin.lean`) | line = `Finset (Finset V × Bool)` of affine equations; `IsLinResolvent`; **semantic weakening** | `IsLinRefutation F π` from `linOfClause '' F` | `L012` soundness; `L013` resolution→Res(⊕); `L014`–`L017` PHP; `L020`–`L023` bit PHP; `bphp_rank` (`2^l ≤ 4·rank`), `bphp_size` (`2^l·C(2^l+1,2)+1`) | rank/closure walk, row-linear spaces, local consistency |
| **Res(k,⊕)** (`Defs/ProofComplexityLinK.lean`) | `Finset (LinTerm V)`; `cut`, `andIntro`, `weak`; weakening relation is a parameter | `IsLinKRefutation` | `L051` full semantic weakening is trivialising; `L057` contains Res(k); `LinK*` simulations | termwise vs semantic weakening; simulation |
| **Res(k)** (`Defs/ProofComplexityResK.lean`) | `KLine V`; syntactic weakening/and-intro/and-elim/cut | syntactic refutation | kept as a yardstick (`L057`) | syntactic simulation |
| **Polynomial calculus** (`Defs/ProofComplexityPC.lean`) | `MvPolynomial σ (ZMod 2)`; `ax`, `zero`, `add`, `mulX`; `PCRefutable F B := PCDerivable F B 1` | `PCRefutable` | `L024` multiplication; `L025` substitution; `L026`–`L028` PHP degree; `L029` moments; `L031` bit→functional; `L032` row-linear | pseudo-reduction, moment reduction, Boolean axioms |
| **CNF → polynomials** (`Defs/ProofComplexityGeneral.lean`) | `clausePoly C = ∏_{l∈C}(if l.2 then 1+X l.1 else X l.1)`; `cnfSystem F` adds Boolean axioms | PC refutation | used by the PHP/bit-PHP chains | ANF/multilinearity |
| **Cutting planes** (`Defs/SearchCP.lean`) | integer linear inequalities; `add`, `mul`, `div` | `IsCPRefutation`: derive `0 ≥ 1` | `Search/Helpers/CPComplete/Complete` | decision tree + add/divide |
| **Res(lin)/ℤ** (`Defs/SearchQ.lean`) | integer linear equations; semantic weakening | `IsResLinQDerivation` | `Search/L004Refutation` (no superpoly lower bound under semantic weakening); `RUP` simulations | semantic weakening, lifting |
| **Sum-of-Squares** (`Search/Helpers/Hierarchy/*`) | real polynomials; pseudoexpectation `pE`; PSD kernel | SoS refutation of degree `2D` | `Kernel.kernelPSD`, `Wall.sosWall_of`, `Root.sosWall_root`, `Library/L115` | PSD kernel, wall, degree |
| **Rectangle/triangle dag** (`Search/Helpers/BW`, `BWTri`, `RectConv`) | points split into two halves; rectangles/triangles cover a dag | dag lower bound | `BW/Core.adag_lower'`, `BW/Count.rank_bound`, `RectConv.resLinQ_to_rectDag` | rank/counting, communication simulation |
| **Search/CNF layer** (`Defs/Search.lean`) | `CNF`, `Clause`, `Assignment`, `Satisfiable`, `encodeCNF` | `SAT` language | `Library/L029`–`L032` (SAT NP-complete, 2-SAT in P, 3-SAT NP-complete) | encoding, decision tree |

**Size transfer.** `DegSizeAssembly.degree_to_size`: width `w`, `32w ≤ D`, `32 ≤ D`, and no
degree-`D` PC refutation of `cnfSystem F` implies `exp(D²/(1024·|V|)) ≤ |π|` for every Res(⊕)
refutation `π`; `ProofComplexity/L042` is the recorded row form. The links are
`DegSizeSim.simulation_refutation`, `DegSizeGain.gain`/`greedy`/`common`,
`DegSizeRank.monoRank_used`/`rankRetention_used`, and `DegSizeArith.final_of_assembly`.

## 2. The bit-PHP picture is three separate results

Do not read them as one composed rank→size theorem:

1. **Rank**: every Res(⊕) refutation of bit PHP has a line of rank at least `2^l/4`
   (`BitPHP.bphp_rank`; EGI Thm 5.5).
2. **Axiom count**: a Θ(n³) baseline (`bphp_size`).
3. **Size**: `exp(2^l/(32768 l²))` (`L036` via the `L031`–`L035` chain).

The plain PHP bound (`L017`) goes expanders (`L043`) → no low-degree PC (`L046`) → re-typing
(`L047`) → degree-to-size (`L042`), not through a Res(⊕) Haken argument.

## 3. The semantic-weakening fault line

`Search/L004Refutation` proves there is **no** superpolynomial Res(lin)/ℤ lower bound on bit
pigeonhole under semantic weakening: polynomial dag refutations exist. `L051` proves Res(k,⊕) with
full semantic weakening refutes any width-`k` formula in ≤ `2m+1` lines. Therefore:

- Always state which weakening relation a lower bound uses.
- A lower bound for a syntactic system does not automatically transfer to the semantic system.
- The `LinBridge` simulation pays a factor of 2 when moving between systems.

## 4. Statement/assembly and stale labels

- `Stmt… : Prop` helpers are often discharged by `L` files: `PhpFinal` by `L017`, `LinKWire`,
  `LiftRankPlan`, `Hierarchy/Wall`, `DegSizeArith.final_of_assembly`.
- `L062`/`L070` are definition-pinning restatements of Res(⊕), not new mathematics.
- `LiftRankPlan`/`LiftQuadDefs`/`Hierarchy/Draft` still say “not a result”, but `L065`/`L072`/
  `L074`/`sosWall_root` use them. Trust the proof term.
- `Search/` helpers are consumed by `Library/L090`, `L102`–`L112`, `L116`.
- Seven `Defs/` modules cite `ProofComplexity/README.md`/`Search/README.md`; neither exists.

## 5. Sources

The main bit-PHP/degree-to-size chains rest on arXiv:2609.23015 and arXiv:2610.00837, both
unrefereed at the time of study. The kernel checks the statements against the repository's
definitions, not the papers. Treat the formalization as a research artifact.
