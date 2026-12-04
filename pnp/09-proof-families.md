# P vs NP repository — proof families and status

A family-by-family index. “Checked” means the named declarations have closed proof terms at
`f323a947b`; it does **not** mean the family's headline is proved as a route (a family can contain
cuts/conditional shells). Read `07-status-and-gaps.md` for the general caveats.

| Family | Key files / declarations | Method | File-level status | Caveat |
|---|---|---|---|---|
| Exact graph edge function | `MetaComplexity/L104`, `L102`, `L106`, `L204`, `L105`, `L154`, `L113`; helpers `ForestBound`, `Elim`, `Support` | gate elimination: good leaf/run, forest induction, cover bookkeeping | checked | linear bounds only; 4-cycle is a counterexample to a too-general claim, see `L112` |
| Cover/star circuit | `Outside/L_meta_8545`, `L_meta_1599`; `Helpers/CoverCircuitGraph`, `EdgeUpper` | explicit cover circuit; edge ownership; star profile | checked | upper bound + ownership; matching lower bound is separate |
| Fooling-set AND bound | `Outside/L_meta_5274` | 130-quadrangle injection; sensitivity for OR | checked | 26-input Singer graph; not a general theorem |
| ReadTwo trees | `Defs/ReadTwo` (`Sk`, `ptv`, `tree2`, `Has2`, `Ty`, `fpl`); `Outside/L_meta_17415` (Fano), `L_meta_17766` (26-input) | read-2 skeletons, leaf types, grafting, incidence counting | definitions + representative rows checked | `ptv`/`ptl` follow first two reads, so `IsAO2` is required; `hasTy` is partial; `Exs`/`Epp` are vacuous without `Has2` |
| Projective plane PG(2,4) | `Outside/L_meta_17473` (range 11–14), `L_meta_17475` (15–18), `L_meta_17567` (structural witness), `L_meta_6782` (orbit certificate) | `Convert` → `normalizeSingleton` → `Plane` orbit reflection + `decide +kernel` | checked for the stated ranges | 19/20 AND cases and the 21-AND conclusion (`L-meta-2379`) are open at this commit |
| Certified 6-input synthesis | `Outside/L_meta_16463` | `BitVec 60` truth tables, `build`/`live` search, `search_complete` | checked | one specific function; not a general synthesis algorithm |
| Shannon/Lupanov | `MetaComplexity/L001`–`L004`; `Helpers/Shannon`, `Lupanov*`, `Counting`, `Hierarchy` | descriptor counting; expansion; library+mux; compression oracle | checked | constants are proof-specific |
| AC0/parity/MOD | `CircuitLowerBounds/L007`, `L008`, `L032`; `Helpers/Approx`, `ParitySmol`, `ParityAssembly`, `Smolensky*` | polynomial approximation over `ZMod p`; counting invariant | checked | approximation is a different route from switching; both are checked |
| Switching/Håstad | `CircuitLowerBounds/Helpers/Switching/*`, `Library/L034` | random restriction, Razborov encoding, union bound, depth induction | checked | stale “CONJECTURE” headers; `CoreSem.switchingSem` is the proof |
| Threshold circuits | `CircuitLowerBounds/L014`–`L030`; `Helpers/ThrCount`, `WeightBound`, `EncodeThr`, `SignRank`, `Discriminator`, `Lindsey` | Chow parameters/small weights; sign rank; Lindsey; discriminator | checked | constants are explicit; read the `THRTHR` definition |
| Haken/PHP resolution | `ProofComplexity/L009`, `L011`; `Helpers/Critical`, `Greedy`, `WideClause`, `Matching` | critical assignments, restriction, medium/wide dichotomy | checked | `L009` is Haken’s `2^{εn}`; no weakening in base resolution |
| Res(⊕)/bit PHP | `ProofComplexity/L020`–`L023`, `L036`; `Helpers/BitPHP`, `Lin`, `SizeBound`, `RowLinear` | rank/closure walk, ELTO/Sperner, size simulation | checked | three separate results (rank, axiom count, size); not composed |
| Polynomial calculus/degree-to-size | `ProofComplexity/L024`–`L042`; `Helpers/PCToolkit`, `PseudoReduction`, `MomentReduction`, `DegSize*`, `EchelonNF` | pseudo/moment reduction; approximators; rank retention; `degree_to_size` | checked chain | depends on unrefereed arXiv:2609.23015/2610.00837; semantic weakening matters |
| Expanders | `ProofComplexity/L043`, `Helpers/Expander*`, `GraphPHPReduction`, `FunGraphPHPReduction` | boundary expander; union bound over 8 permutations | checked | not a random-restriction proof |
| Tseitin/width | `Search/L002Refutation`; `Helpers/Tseitin`, `Duplicator`, `SplitGrid` | degree-3 Tseitin, pebble game, split grid | checked | width-`k` saturation, not a size lower bound |
| Rectangle/triangle dags | `Search/Helpers/RectConv`, `BW/*`, `BWTri/*`, `TriDag` | Res(lin)→rectangle dag; rank/counting | checked helpers | check which recorded `Library/L*` statement consumes them |
| Cutting planes/RUP | `Search/Helpers/CPComplete/Complete`, `RUP/*`, `RUPWitness/*` | decision tree + add/divide; unit propagation | checked | simulation results |
| SoS wall | `Search/Helpers/Hierarchy/*` (`KernelPSD`, `sosWall_root`), `Library/L115` | PSD kernel, pseudoexpectation, wall | checked | `Hierarchy/Draft` header says “not a result” (stale) |
| GCT subspace/Hessian/Bézout | `Gct/L018`–`L024`, `L035`, `L044`, `L050`, `L061`, `L064`; `Helpers/SubspaceReduction`, `MethodCeiling`, `FermatFromKneser`, `SmoothAssembly` | tangent/adjugate/Hessian, subspace dimension, Fermat/Kneser, Bézout | checked | no representation theory; L056/L074 need external review |
| GCT border bound | `Gct/L056`, `L074`; `Helpers/Rung/*` | smooth restrictions + assembly | checked, unconditional in Lean | may be a known consequence of the quoted `Ω(m³)` bound; audit |
| MCSP/partial MCSP | `MetaComplexity/L007`, `L021`, `L023`, `L008`, `L009`, `L037`; `Defs/MetaComplexity` | verifier, truth tables, natural properties | checked | unary size bound; constants |
| MCSP locality chain | `MetaComplexity/L027`–`L059`; `Helpers/Coding`, `Chain016`, `QueryLocal` | coding lemma, local maps, counting | checked | `L050`/`L051` construct/satisfy; `L045` refutes locality-2; obstruction is quantitative |
| LGP/minimum complex | `MetaComplexity/L095`, `L103`, `L114`, `L12318`, `L11096`; `Defs/MinimumComplex` | promise search, threshold bridge, strict model | checked statements | minimum-complex predicates are definition-only; `Strict` is what consumers use |
| BGS/oracles | `Library/L058`–`L062`, `L072`; `Helpers/BGSSeparation`, `OracleClock`, `BGSDiagonal` | diagonalization, padding, oracle locality | checked | relativization barrier only |
| Time hierarchy/circuit simulation | `Library/L073`; `Helpers/ExpClock*`, `Tableau*` | configuration encoding, one-hot window | checked | explicit cubic bound |
| Natural proofs | `Library/L093`; `Helpers/NaturalVacuous` | MOD-2 gate parity counting | checked but vacuous | definitional artifact; real content `L086`/`L087` |
| Algebrization | `Library/L077`; `Helpers/AlgCollapse*` | multilinear extension, extension oracle | checked | unrefereed/technical; read the extension definitions |

## Guided reading paths

1. **Exact circuit size / gate elimination**: `notes/note-1-edge-function-exact-size.md` →
   `MetaComplexity/Helpers/ForestBound` → `Helpers/Elim` → `L104`/`L102`/`L106`/`L204`/`L113`.
2. **Finite reflection / orbits**: `MetaComplexity/Helpers/TableSearch` → `Outside/L_meta_16463`
   → `Outside/L_meta_17473` (`Convert`, `Plane`) → `Outside/L_meta_6782` (orbit tables).
3. **Proof complexity**: `ProofComplexity/Helpers/Critical` → `WideClause` → `Greedy` →
   `BitPHP`/`SizeBound` → `DegSizeSim`/`DegSizeGain`/`DegSizeRank`/`RankRetention`/`EchelonNF`
   → `DegSizeAssembly.degree_to_size` → `L042`.
4. **GCT**: `Gct/L018` (tangent) → `L020` (adjugate/Hessian) → `L019`/`L021` (singular-point
   dimension) → `L061`/`L062` (Fermat/Kneser) → `L064`; in parallel the smooth chain
   `L057` → `L034` → `L038`/`L039` → `L040` → `L041` → `L024` → `L056`/`L074`.
5. **SoS wall**: `Search/Helpers/Hierarchy/Kernel.kernelPSD` → `Wall.sosWall_of` →
   `Root.sosWall_root` → `Library/L115`.
6. **Barriers**: `Library/Helpers/BGSSeparation` → `OracleClock` → `L072` →
   `NaturalVacuous`/`L093` → `AlgCollapse*` → `L077`; BGS case study in `04` Case 14.
7. **Promise cover/LGP**: `MetaComplexity/Helpers/CoverPromise` → `L103` → `L114`.
8. **ReadTwo trees**: `Defs/ReadTwo` (`Sk`, `ptv`, `tree2`, `Has2`, `Ty`, `fpl`) →
   `Outside/L_meta_17415` (Fano/14-input) and `Outside/L_meta_17766` (26-input incidence graph).
9. **Tseitin/Duplicator**: `Search/Helpers/Tseitin` → `SplitGrid` → `Duplicator` →
   `Search/L002Refutation` (width, not size).
10. **Expanders**: `ProofComplexity/Helpers/ExpanderGraph` → `ExpanderDet` → `ExpanderPerm` →
    `ExpanderArith` → `ExpanderAssembly` → `L043`.

## How to use this table

- “Checked” is file-level. If a family's headline is a route, check the `R_` cuts and the desk
  metadata; the repo alone does not tell you which children are closed.
- The most reusable interfaces are `AndCountCircuit`/`Convert`, `HasStarProfile`,
  `Lower`/`activeGraph`, `Stmt…` assemblies, and `from_certified_orbits`.
- The most common numerical devices are `omega` (linear arithmetic), `decide +kernel` (finite
  checks), and explicit constants chosen for the proof.
