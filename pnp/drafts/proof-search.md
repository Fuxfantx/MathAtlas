# Proof search and proof complexity in `pequalnp-proofs`

Draft for the P vs NP atlas. Repository `pequalnp-proofs`, HEAD `f323a947b8230bdb62d1f5561cd5b7c98eafe642`, tree clean.
Scope: `lean/PEqualNP/Defs/ProofComplexity*.lean` (11 files), `Defs/Search*.lean` (7), `PEqualNP/ProofComplexity/`
(72 statement files + 99 helpers, 20,755 lines), `PEqualNP/Search/` (3 statement files + 38 helpers, 6,133 lines).
`MathAtlas/pnp/theorem-catalog.json` has exactly 230 in-scope entries; all paths exist on disk.

**Labelling.** `[read]` = I opened the source. `[proved]` = the file has a closed proof term *and* both trees contain
**no `sorry`, no `admit`, no `axiom` declaration** (searched); so it is machine-checked modulo the pinned toolchain.
`[docstring]` = claim only in a module docstring. To avoid repetition, every theorem I name in these directories is
`[read, proved]` unless flagged otherwise.

---

## 0. Two structural facts to state first

**(a) Hypothesis-shaped files are usually discharged elsewhere.** The house style is `def … : Prop` interfaces plus
an assembly theorem taking them as hypotheses. `Helpers/PhpFinal.lean` proves
`php_not_poly (h46 : Stmt046) (h47 : Stmt047)`; `L017` instantiates it with `L046` and `L047`. Same pattern in
`LinKWire` (`StmtSimRefutation` supplied by `LinKSim.simulation_refutation`), `LiftRankPlan`, `LiftQuadDefs`,
`LiftClassPlan`, `Hierarchy/Wall` (`KernelPSD` supplied by `Kernel.kernelPSD`), and
`DegSizeArith.final_of_assembly`. Stopping at the helper reports these results as conditional when they are not.

**(b) Some `L` files are definition-pinning, not mathematics.** `L062`/`L070` prove that a rule-by-rule,
index-based restatement of the Res(⊕) predicate is equivalent to `IsLinRefutation`; `L068`/`L069` re-record
`L054`/`L059` "under a corrected title". Because the checker reads the *statement*, a changed definition would
silently change what a recorded theorem says; these files are the guard.

---

## 1. The proof systems formalised

Two encodings coexist: proof complexity uses `V` arbitrary, `Clause V = Finset (V × Bool)`; the search side uses
`ℕ` variables and `List` clauses (`Defs/Search.lean`), with `encodeCNF` and
`SAT = {x | ∃ φ, encodeCNF φ = x ∧ Satisfiable φ}`.

| System | Where | Line | Verified reading |
|---|---|---|---|
| Resolution | `Defs/ProofComplexity.lean` | `Finset (V × Bool)` | `IsResolvent` resolves one variable, **no weakening rule**; `IsDerivation` newest-first; `IsRefutation` needs `∅ ∈ π`; `PHP m n`. |
| Res(⊕) | `Defs/ProofComplexityLin.lean` | `Finset (Finset V × Bool)` | `IsLinResolvent` on a form `f`; `IsLinDerivation` adds **semantic weakening**; `IsLinRefutation F π` from `linOfClause '' F`. |
| Res(k,⊕) | `Defs/ProofComplexityLinK.lean` | `Finset (LinTerm V)` | `cut`, `andIntro`, `weak`; the weakening relation is a **parameter**. `IsLinKWeakening` (termwise) is studied; `LinKSemWeak` (full semantic) is defined and proved trivialising (`L051`). |
| Res(k) | `Defs/ProofComplexityResK.lean` | `KLine V` | Purely syntactic (weakening, and-intro, and-elim, cut); kept "as a yardstick" `[docstring]` to show `Res(k,⊕)` contains it (`L057`). |
| PC over F₂ | `Defs/ProofComplexityPC.lean` | `MvPolynomial σ (ZMod 2)` | `PCDerivable F B` with `ax`/`zero`/`add`/`mulX`; `PCRefutable F B := PCDerivable F B 1`; `bitPHPSystem`, `funPHPSystem`. |
| CNF → polynomials | `Defs/ProofComplexityGeneral.lean` | same | `clausePoly C = ∏_{l∈C}(if l.2 then 1+X l.1 else X l.1)` (1 at falsifying points); `cnfSystem F` adds the Boolean axioms. |
| Cutting planes | `Defs/SearchCP.lean` | `(V → ℤ) × ℤ` | `clauseCP`, `boolLo`/`boolHi`, `add`, `mul`, `div`; `IsCPRefutation` requires `0 ≥ 1`; also triangle dags (`IsTri`, `IsTriDag`, `IsTriDagFor`). |
| Res(lin)/ℤ semantic | `Defs/SearchQ.lean` | `List ((V → ℤ) × ℤ)` | `res` combines heads by `α, β : ℤ`; `weaken` semantic; `resLinQSize` counts coefficient bits; also rectangle dags (`IsRect`, `IsRectDag`, `IsRectDagFor`). |
| Res(lin)/ℤ syntactic | `Defs/SearchQSyn.lean` | same | Weakening by equation inclusion, `simp` drops `0 = c`, Boolean axiom `v=0 ∨ v=1`. The docstring states the semantic rule makes lower bounds false `[docstring]`; `Search/L004Refutation` proves exactly that. |
| Tree-like Res(lin)/ℤ | `Defs/SearchQTree.lean` | `ResLinQTree F L : Type` | Node count is the size; `Flatten.refutation` flattens a tree into a list refutation. |
| RUP / CDCL | `Defs/SearchRUP.lean` | `Set (Clause V)` | `UPForces` (`hyp`, `unit`), `IsRUP`, `IsRUPRun`. |
| Sherali–Adams / SoS | `Defs/SearchSoS.lean` | `MvPolynomial V ℝ` | `XorDerivable`/`XorRefutable` (width-`d` Gaussian addition), `xorPoly e = ∏_{v∈e.1} X v - C(±1)`, `xorSystem`, `SoSRefutable P D` with `D` = **half**-degree. |

Auxiliary layers: moments (`Defs/ProofComplexityMoment.lean`: `IsPartialMatching`, `MomentConsistent`, `MomentExt`);
restrictions (`Defs/ProofComplexityRestrict.lean`); lifting (`Defs/ProofComplexityLift.lean`:
`ipGadget y = xor (y0&&y1) (y2&&y3)`, `liftAssign`, `IsIPLiftOf` — a *semantic* condition, not a clause set,
`lineLocalBlocks`, `lineCrossInc`) and blocks (`Defs/ProofComplexityChain.lean`: `IsRowLinear`, the algebra map
`bitDecoder`, `blockSystem`).

Anchors: `L003`/`L004` (PHP satisfiable iff `m ≤ n`), `L021` (`BPHP` unsat iff `2^l < m`), `L001`/`L002`/`L012`
(soundness).

**Missing file.** Seven definition modules cite `ProofComplexity/README.md` or `Search/README.md`
(`Defs/ProofComplexity`, `…General`, `…Lift`, `…Lin`, `…LinK`, `…Moment`, `Defs/Search`). Neither exists: the only
markdown under `lean/PEqualNP/` is `Outside/README.md`. The conventions those docstrings appeal to are recoverable
only from the code `[read]`.

---

## 2. Strength and simulation results

These simulations are load-bearing: they let one checked lower bound serve several systems.

- `L013`: a resolution refutation of length `n` gives a Res(⊕) refutation of the **same** length (`Helpers/LinSim`).
- `L018`: list-based Res(lin) → finite-set `IsLinRefutation` at `≤ 2|π|` (`Helpers/LinBridge`); the factor 2 is
  `C ++ D` versus the set resolvent plus one weakening.
- `L052`: `Res(1,⊕)` and `Res(⊕)` have refutations of the same lengths, both directions (`Helpers/LinKOne`).
  `L056`, `L057`: `Res(⊕) ↪ Res(k,⊕)` and `Res(k) ↪ Res(k,⊕)` at equal length (`Helpers/LinKStrength`).
- `L051`: under **full semantic** weakening, any unsatisfiable width-`k` formula of `m` clauses is refuted in `≤ 2m+1`
  lines (`Helpers/LinKTrivial`) — the weakening relation is the whole game.
- `L045`: Res(⊕) closed under restriction, `≤ 2×` (`Helpers/Restrict`). `L047`: a refutation of `PHP m N` restricts
  to one of `graphPHP G`, `≤ 2×` (`Helpers/Retype`). `L109`: a width-`k` Res(⊕) refutation of a width-`w` CNF gives
  a PC refutation of degree `max (2k+2)(k+w)` (`Search/Helpers/PCSim/Sim`).
- `L108`: cutting planes is complete (`CPComplete/Complete`). `L106`: a CP refutation gives a triangle dag of no
  greater length for every split (`CP/TriDag`). `L111`/`L112`: an RUP run learning the empty clause yields a
  resolution refutation in `≤ 4|ρ|(card V+1)` / `|ρ|(2 card V+1)²` lines (`RUP/Trivial`, `RUP/Quad`); the converse
  is `RUPWitness/FromResolution`.
- `L051` versus `L004Refutation` is the sharpest lesson in the repo: the *same* family is hard for one weakening
  discipline and trivial for another.

---

## 3. The lower bounds

### 3.1 Resolution on pigeonhole (Haken, in Beame–Pitassi shape)

`L009`: `∃ ε > 0`, every resolution refutation of `PHP (n+1) n` has `≥ 2^(εn)` lines; the proof supplies
`ε = 1/42`. Route:

1. `Helpers/Critical`: a **critical assignment** is `Crit n = Fin (n+1) ≃ Option (Fin n)`; `Imp ρ S C` says every
   critical assignment extending the matching `ρ` and seating all of `S` satisfies `C`. `imp_axiom` bounds pigeon
   axioms by 1 and hole axioms by 0, `imp_resolvent` shows subadditivity, `exists_min_imp` minimises with `Nat.find`.
2. `medium_or_small`, `exists_medium`: some clause of every refutation is **medium**, `|freeP ρ| < 3|S| ≤ 2|freeP ρ|`
   for its least implying set.
3. `Helpers/WideClause.medium_wide`: a medium clause is wide, `2|freeP ρ|² ≤ 9|monoFree ρ C|`; the injection
   `S × (freeP ρ \ S) → monoFree ρ C` comes from swapping the left-out pigeon of a critical assignment
   (`mem_mono_of_swap`), followed by `2(s+u)² ≤ 9su` for `s ≤ 2u ≤ 4s`.
4. `Helpers/Greedy`: `surv π w ρ` filters survivors. `sum_monoFree` is the double count of `(clause, free pair)`
   incidences; `greedy_step` finds a pair in `mono` of `≥ 8/81` of survivors, so `81|surv(ρ∪p)| ≤ 73|surv ρ|`;
   `greedy` iterates `d ≤ (n+1)/3` steps keeping a survivor (`surv_nonempty`); `greedy_bound` gives
   `81^((n+1)/3) ≤ 73^((n+1)/3)|π|`, `two_pow_le` upgrades to `2^n ≤ |π|^42`, `real_bound` takes the 42nd root.

`L011` isolates the wide-clause lemma: some clause has `2(n+1)² ≤ 9|mono C|`. `L014` ports the medium machinery to
Res(⊕): `Helpers/Lin` defines `LImp`, `LMedium` and proves `exists_lmedium` — some line has least implying set of
size in `((n+1)/3, 2(n+1)/3]`. That is the input a Res(⊕) Haken argument would need; the exponential bound for the
*plain* pigeonhole formula is obtained by a different route (3.5).

### 3.2 Bit pigeonhole in Res(⊕): three different results

- **Rank (EGI width measure).** `L020`/`Helpers/BitPHP.bphp_rank`: `2^l < m`, `l > 0`, refutation ⟹ some line has
  `2^l ≤ 4·linRank C`, where `linRank` is the F₂-rank of the forms' indicators. Follows Efremenko–Garlik–Itsykson
  STOC 2024 Thm 5.5 `[docstring]`, replacing the paper's matroid Hall theorem by a direct induction `exists_pivots`
  and the paper's closure by the supermodular `dimIn U T`. Reusable: `Good`, `LC`, `lc_split`, `lc_or_big`,
  `nil_of_rank_zero`.
- **Baseline.** `L023`/`bphp_size`: `2^l·C(2^l+1,2)+1 ≤ |π|`. BPHP is *minimally* unsatisfiable (`bphp_critical`:
  drop one clause and a near-injective map satisfies the rest), so soundness forces every axiom to appear. `Θ(n³)`;
  the docstring is explicit that a smaller bound says nothing new `[docstring]`.
- **Exponential.** `L036`: `exp (2^l/(32768 l²)) < |π|` for `l ≥ 32`; `L022` is the polynomial-unboundedness
  corollary. Chain: `L031` (bit → functional via `bitDecoder`), `L032` (no small nonzero row-linear polynomial is
  derivable), `L033` (a refutation yields a PC refutation of a block extension of degree `max(2h+l)(4h+1)`), `L034`
  (block removal returns a nonzero row-linear polynomial of degree `≤ k`, derivable in `k(D+1)`), assembled by `L035`
  from those three. Source is an **unrefereed** preprint (arXiv:2609.23015) `[docstring]`.

### 3.3 Degree-to-size, the workhorse

`L042` = `DegSizeAssembly.degree_to_size` (and `degree_to_size_256`): for a width-`w` CNF with `32w ≤ D`, `D ≥ 32`,
if there is **no** PC refutation of `cnfSystem F` of degree `D`, then every dag-like Res(⊕) refutation has
`exp (D²/(1024·card V)) ≤ |π|`. This converts *degree* lower bounds into *size* lower bounds for Res(⊕).
Ingredients: `DegSizeSim.simulation_refutation` (Proposition 5.1), `DegSizeGain.common` (common multiplier,
Theorem 4.3), `DegSizeRank.monoRank_used` and `rankRetention_used` (Lemma 4.1, Corollary 3.5),
`MonoRank.rank_ratio_monotone` and `RankRetention.rank_retention_closure` (the abstract algebra: `DegClosed`,
`errRank`, the three-term property), and `DegSizeArith.final_of_assembly` (the `η` binomial arithmetic, `K = t = D/4`).
Source: unrefereed arXiv:2610.00837, "re-derived for our rules" `[docstring]`. `Helpers/DegSizePlan.lean` holds the
interface as `example : Prop` items — `Prop`-valued *definitions*, not open goals `[read]`.

### 3.4 Expanders

`L043`: there are `b, s₀, n₀`, `s₀ > 0`, such that for all `n ≥ n₀` some `G : BipGraph (n+1) n` has left and right
degree `≤ b` and is an `(n/s₀, 2)` **boundary expander**. Construction: `permGraph σ` for
`σ : Fin 8 → Perm (Fin (n+1))` (drop the last point). Proof: `ExpanderDet.permGraph_trap` (a bad `T` with `< 2|T|`
unique neighbours traps all 8 images in `5|T|` points), `ExpanderPerm.permCount` (permutations sending `T` into `Y`:
at most `|Y|.descFactorial |T| · (card α - |T|)!`), `ExpanderArith.arith` (the geometric sum, `s₀ = 100000`).
`ExpanderAssembly.expander_of_parts` composes; `L043` fills all five hypotheses.

### 3.5 Res(⊕) on plain pigeonhole, and 3-CNF corollaries

`L046`: on an `(s,2)` expander, `cnfSystem (graphPHP G)` has no PC refutation of degree `D` when `2(D+1) ≤ s`
(`GraphPHPReduction.graphPHP_no_pc_refutation`, via the pseudo-reduction operator of Razborov's criterion
`PseudoReduction.not_pcRefutable_of_pseudoReduction`, with `LocalSat`, `LocalNF`, `EchelonNF`). With re-typing this
gives `L053`: `exp (D²/(256 b m)) ≤ 2|π|` for Res(⊕) refutations of `PHP m N` when `G` is an `(s,2)` expander of left
degree `≤ b`, `2(D+1) ≤ s`, `D ≥ 32`, `2b ≤ D` (`WeakPhpBase.weak_php_base`). `PhpFinal.php_exp`/`php_not_poly`
then give `L017`: no polynomial bounds Res(⊕) refutations of `PHP (n+1) n`, with explicit
`c = 1/(16384 s₀² w)`, `w = max b 2`.

`L048`: via the 3-CNF conversion `to3 F w` (`Helpers/ThreeCnf`, degree preserved by `to3_pc_lower`), some
unsatisfiable **3-CNF** family has no polynomially bounded Res(⊕) refutation; `L060` is the `Res(k,⊕)` twin
(`ThreeCnfFamilyK`). Through `Search/Helpers/L003Bridge` (Res(lin) → Res(⊕) at `2×`), `L048` refutes candidate 3 as
`Search/L003Refutation`.

### 3.6 Res(k,⊕)

`L054`: for every `k ≥ 1`, Res(k,⊕) with termwise weakening is not polynomially bounded on the functional pigeonhole
formula of some bipartite graph. Mirror of 3.3–3.5 with `k`-fold inputs: counting core `DegSizeGainK`
(`monoRank_mul`, `idem_k`), arithmetic `DegSizeArithK` (new estimate `½((K-k+1)/(n+1))^k ≤ eta_k`, shown to *fail* at
`K = n+2`), assembly `LinKAssembly`, simulation `LinKSim` (`transfer_k`, `step_ax_k`, `step_cut_k`, and-introduction,
termwise weakening, derivation induction). `L054` is `LinKWire.fun_not_poly LinKSim.simulation_refutation`, so
unconditional. `L059`/`L069` let `k` grow with `n` (`B^(2k) ≤ n`) on one expander; `L061` is the bit-pigeonhole
version (`LinKBit`). `L063` (one split in 5 lines) and `L064` (`|new| + 2 ≤ 3(k+1)^|S|`) show a case split is cheap
although not primitive under termwise weakening. `L065` and `L072` are the separations: constant width,
constant-degree PC refutable, yet every Res(⊕) refutation has a line of rank `≥ n/c` (`L065`), resp. `n² ≤ c|π|`
lines (`L072`). `L066`: an explicit 11-line `Res(2,⊕)` refutation of the cross formula.

### 3.7 Lifting

`L065` rests on `LiftRankPlan`/`LiftRankWidth`/`LiftRankSmall`: `StmtClosure` (a rank-`k` line has `≤ k` blocks off
which gadget values can be prescribed) is `LiftRankPlan.closure`, from `BitPHP.exists_good`/`exists_pivots`/
`exists_perp_inf` plus `ip2_stifled`; `StmtWidth` (`δs < 3·linRank C` somewhere on an expander) is
`LiftRankWidth.width`. `L072` is the `n²` strengthening with legs `chain`, `step`, `path`, `subst`, `good_step`,
assembled by `LiftQuadAsm.assembly_of`. `L074` is a *class* bound: a Res(⊕) refutation of an inner-product lift whose
lines have few cross-block incidences yields a **resolution** refutation of the base of width `≤ 3(w-1+I₀)`, provided
heavy lines are few (`|heavy|·4^w < 5^w`); pieces `stmtKill`, `stmtCount` (`(4/5)^w`), `stmtJunta`, `stmtSem`,
`stmtL2`. `L075` is recombination: a rank-`≤ k` derivation of `{(f₀,¬c₀)}` plus a rank-`≤ k+1` derivation from `A`
with `(f₀,c₀)` inserted gives a rank-`≤ k` refutation of `A` (`Helpers/Recomb`).

### 3.8 PC degree on functional pigeonhole (moments)

`L027`: `¬ PCRefutable (funPHPSystem m N) B` when `N ≥ 1` and `2B ≤ N+1`; `L028` reduces it to `MomentExt`; `L029`
proves `MomentExt m N k` for `2(k+1) ≤ N+1`; `L040` shows sharpness in a small case (`funPHPSystem 2 1`, degree 2).
Engine: a *dual* argument — a consistent family of `ZMod 2` values on partial matchings is a functional killing every
static consequence (`MomentReduction.pcDerivable_mem_staticSpan`), and `MomentExt.consistent_extend_fin` extends one
level, with `bd c T = Σ_{v∉T} c (insert v T)` and `bd_bd = 0`. No topology `[docstring]`.

### 3.9 Width–size tradeoff

`L008`: there is `c` such that any resolution refutation of a width-`k` CNF with `S ≥ 2` lines can be replaced by one
of width `≤ k + c√(n ln S)`. `SizeWidth.params` takes `t = ⌊√(2n ln S)⌋+1` and shows `S(1 - t/2n)^t < 1` and
`2t ≤ 8√(n ln S)`; `SizeWidth1.main` is the counting induction. The definition has **no weakening rule**, so the proof
needs two notions: `Der F W C` (real, width `W`) and `SDer F π` (with weakening, surviving restriction).

### 3.10 Search-side lower bounds

- **Width.** `Width/Walk.width_lower`: every Res(lin)/ℤ refutation of `BPHP (2^(8m)+1) (8m)` has a line with `> 2^m`
  equations. Adversary walk from `∅` keeping a falsifying point injective on a closure set (`clo`, `closure_exists`,
  `step`), counting over free bits with Erdős–Littlewood–Offord (`Width/LO.lo_bound`: `count²k ≤ 4^k`, via Sperner).
- **Tree-like.** `Tree/Delayer.tree_superpoly`: superpolynomially many nodes. The Delayer keeps touched pigeons `T`
  and coin equations `Φ` with invariant `DGood` (potential `|T| + r·nc T Φ ≤ r|Φ|`); driven by `delayer_axiom`,
  `delayer_extend`, `Tree/Count.half_bound` (an equation touching a free pigeon holds on half the cube),
  `dense_bound`, anti-concentration `Tree/LOF.lof` (`N²(|P'|+1) ≤ 8|Dom|²`), and the game of `Tree/Game`.
- **Rectangle and triangle dags.** `BW/Core.adag_lower'`: an abstract rectangle dag with `n = 16^(s+1)`, `t = 2s+2`
  has `≥ 2^(2^(s-1)-1)` nodes; `BW/Count` supplies `eqd_rank`, `eqd_pair`, `rank_bound` (solutions of an edge list
  are at most a `(2^t)^{-rank}` fraction; a list of distinct cross-pigeon edges has length `≤ 4·rank²`).
  `BW/Bridge.bw_superpoly`: split `l = 4s+4` bits in half, project a rectangle to a pair of half-spaces.
  `BWTri/Core.tdag_lower'` and `BWTri/Bridge.bwtri_superpoly` repeat this for triangles `{(x,y) | a x < b y}`, with
  Algorithm 1's fold and the largest-label counting of Lemma 5.6.
- **Restricted Res(lin).** `BW/Restricted.restricted_superpoly`: even lines of `≤ 4l` equations with coefficients
  `≤ 2^l` are superpolynomial, because they convert to rectangle dags with blowup `≤ 2^(9+36l(l+1))`
  (`RectConv.resLinQ_to_rectDag`: size `≤ |π|(8(2 card V·M+1)^w)³`).
- **Tseitin + Duplicator.** `Search/L002Refutation`: no fixed width `k` refutes all unsatisfiable 3-CNFs.
  `SplitGrid.splitGrid_exists` gives cubic-degree graphs where deleting any `s` edges leaves a component with more
  than half the vertices; `Tseitin.tseitin_unsat`/`tseitin_width` build the 3-CNF; `tseitin_duplicator` builds a
  `DuplicatorStrategy`; `Duplicator.duplicator_not_falsified` then rules out every width-`k` refutation. Easy
  direction of Atserias–Dalmau `[docstring]`.
- **SoS wall; Gaussian width on Tseitin.** `Hierarchy/Root.sosWall_root`: if a parity system has no Gaussian refutation
  of width `d`, then for `2D ≤ d` it has no SoS refutation of degree `2D`. A pseudo-expectation `pE F d` with
  `val F d S ∈ {1,-1,0}` (`WallClosure`: `val_empty`, `val_symmDiff_mul`), multiplicativity (`WallFunctional`),
  positivity from `Kernel.kernelPSD`, and `not_sosRefutable_of_pseudoExpectation` (Grigoriev 2001, Schoenebeck 2008
  `[docstring]`). The width input is `Hierarchy/TseitinWidth.tseitinXorWidth`: if deleting any `2k` edges leaves a
  component with more than half the vertices and the charged vertex's component already has more than half, no
  width-`k` Gaussian refutation exists — each line is a sum of vertex equations over a set `U`, with variables the
  boundary `bd G U`.

### 3.11 Negative results

`Search/L002Refutation` (width-`k` saturation does not decide 3-SAT), `L003Refutation` (no polynomial bound on
Res(lin) refutations of 3-CNFs), and `L004Refutation` — **no** superpolynomial lower bound for Res(lin)/ℤ on bit
pigeonhole under *semantic* weakening: `SemanticWeakening.bphp_short` gives a polynomial dag refutation because "some
two pigeons collide" is one semantic step. `Defs/SearchQSyn.lean` explains why the syntactic system is the one worth
studying `[docstring]`; `L004Refutation` is the checked proof that the semantic variant is hopeless.

---

## 4. Search / query complexity in scope

The `Search/` directory is thinner on *query* complexity than its name suggests: what it contains is proof-search
complexity *of* search procedures.

- **SAT as a language.** `Defs/Search.lean`: `encodeCNF`, `SAT`, `KSAT k`, `IsKCNF`.
- **RUP / clause learning.** `IsRUP` is semantic ("assume all literals false, unit propagation falsifies some
  clause"); the trivial-resolution simulation uses subclauses because the underlying resolution has no weakening.
- **Duplicator / adversary.** `DuplicatorStrategy` (existential `(k+1)`-pebble game: `consistent`, `empty_mem`,
  `restrict`, `extend`, `no_falsify`), and the walk of `Width/Walk`, an adversary argument in the same spirit.
- **Prover–Delayer game.** `Tree/Game` (`FalsSet`, `FalsEq`, `game`, `game_refutation`) and `Tree/Delayer`: a genuine
  two-player game with a potential-function strategy, giving the tree-like bound.
- **Decision trees** appear only as proof devices, not as a measured model: the complete decision tree in
  `Helpers/LiftClassL2.tree`, the split tree `LinKSplit.Splits`/`split_tree`, and the decision tree over variables in
  `CPComplete/Complete`.
- **Certificate complexity and CVC5/CoverPromise are outside this scope.** They live in
  `lean/PEqualNP/Defs/MetaComplexityLocal.lean`, `MetaComplexity/Helpers/Coding.lean`, and
  `lean/PEqualNP/Defs/CoverPromise.lean` + `MetaComplexity/Helpers/CoverPromise.lean` (`IsVertexCover`, `cvcFormula`,
  `cvcGraph`, `cvcCover`). Noted so the atlas does not record them as missing.

---

## 5. Techniques used in the Lean proofs

1. **Critical assignments** and the medium/wide dichotomy, with minimality by `Nat.find` and the swap injection (3.1).
2. **Restriction without weakening.** The base resolution has no weakening rule, so restriction is applied to
   *semantic* systems (`SDer.restrict`, `Restrict`, `Retype`); a syntactic simulation costs `2×` (`LinBridge`).
3. **Random restrictions are absent here.** The expander existence proof is a **union bound over 8 permutations**
   (`ExpanderAssembly`); switching/Razborov–Smolensky lives in `CircuitLowerBounds/`, outside scope.
4. **Encoding switches.** `bitDecoder`, `to3` (CNF → 3-CNF preserving PC degree), `back`/`backTerm` (pull a
   refutation back along a renaming), `eqPoly` (equation indicator), and `IsIPLiftOf` as a semantic relation.
5. **Rank and linear algebra.** `linRank`/`formSpan`; `dimIn`/`Good`; `DegClosed`, `errRank`; `MonoRank`; the
   three-term property `K(a+b) ⊓ (Ka ⊔ Kb) ≤ Ka` (`RankRetention`); `EchelonNF` (projection `nf`).
6. **Polynomial method / ANF.** `BoolVanish.vanish_derivable`: with the Boolean axioms present, every degree-`≤ d`
   polynomial vanishing on the cube is derivable in degree `d` (exponents clamped by `mlin`, then multilinearity).
   `PCToolkit.pcDerivable_replay` is the generic substitution-plus-multiplier simulation.
7. **Lifting, counting, finite verification.** The inner-product gadget (`ipGadget_zeroPt`/`onePt`) with the
   `StmtClosure → StmtWidth` pipeline; double counting (`sum_monoFree`), union bounds (`ExpanderAssembly`),
   permutation counting (`permCount`), edge-list counting (`BW/Count`), cube counting (`Tree/Count`), the `(4/5)^w`
   bound (`LiftClassCount`); explicit witnesses `L040`, `L066`, `bphp_critical`, `setClause_inj`.

---

## 6. Reusable lemmas

`Resolution.resolvent_sound`; `Lin.lin_derivation_sound`, `lin_refutation_unsat` (soundness by induction on the
derivation — the template for every soundness argument here); `Critical.imp_resolvent`, `exists_min_imp`;
`WideClause.medium_wide`; `Greedy.sum_monoFree`, `greedy_step`; `PCToolkit.pcDerivable_replay`,
`pcDerivable_mul_left`; `BoolVanish.vanish_derivable`; `DegSizeSim.absorb`, `simulation_refutation`;
`DegSizeRank.monoRank_used`; `RankRetention.rank_retention_closure`; `EchelonNF.nf`;
`PseudoReduction.not_pcRefutable_of_pseudoReduction`; `BitPHP.exists_pivots`, `lc_split`;
`MomentExt.consistent_extend_fin`; `ExpanderPerm.permCount`; `ExpanderDet.permGraph_trap`;
`Tseitin.tseitin_duplicator`; `Duplicator.duplicator_not_falsified`; `Width/LO.lo_bound`; `Width/Walk.walk`;
`Tree/Delayer.delayer_extend`; `Tree/Count.half_bound`, `dense_bound`; `Tree/LOF.lof`; `BW/Count.rank_bound`;
`BW/Core.adag_lower'`; `RectConv.resLinQ_to_rectDag`; `CP/TriDag.triDagFor_of_refutation`;
`RUP/Trivial.refutation_of_run`; `Hierarchy/Kernel.kernelPSD`; `Hierarchy/Wall.sosWall_of`.

---

## 7. Verification status, and where the docstrings mislead

- **No `sorry`, no `axiom`.** Zero occurrences of `sorry`, `admit` or an `axiom` declaration in either tree.
- **Conditional-looking files are usually discharged** (§0). The genuinely conditional *statements* are `L035` (three
  hypotheses, instantiated by `L032`–`L034` to give `L036`) and `L037` (an implication whose antecedent is `L036`);
  they are assembly lemmas by design.
- **Conservative labels are stale.** `LiftRankPlan` says "Nothing here is a recorded lemma"; `LiftQuadDefs` says
  "everything below is conjecture until the checker accepts it"; `LiftClassPlan` and `Hierarchy/Draft` say the same.
  Yet `L065`, `L072`, `L074`, `sosWall_root` are proved from exactly those interfaces, with no `sorry`. The labels
  describe a file's role at authoring time; trusting them under-reports the fleet.
- **`PhpFinal` and `LinKWire` are deliberately hypothesis-shaped**; their consumers (`L017`, `L054`) supply the
  hypotheses.
- **Provenance is not machine-checked.** `L020` cites EGI STOC 2024 Thm 5.5; `L042` cites arXiv:2610.00837; the
  `L031`–`L034` chain cites arXiv:2609.23015; `L090`/`L105` cite Beame–Whitmeyer ICALP 2025. Two are **unrefereed**,
  and the docstrings say so. The kernel checks the Lean statement against the repo's definitions, not the
  correspondence to the paper; the defence is anchor theorems (`L003`, `L004`, `L021`, `L026`, `L039`, `L040`,
  `L055`, `L066`, `L070`) pinning the definitions to their intended meaning.
- **`L042`'s docstring advertises the weaker constant** (`1024`); the file also proves the `256` variant with the
  weaker hypothesis `2w ≤ D`.
- **`ProofComplexity/README.md` and `Search/README.md` do not exist** (§1), although seven definition modules cite
  them.

---

### Open questions this reading raises

1. Are the two unrefereed-preprint chains (`L031`–`L034`; the `DegSize*` family behind `L042`) faithful to their
   papers, or were definitions chosen so the proofs go through? "Re-derived for our rules" `[docstring]` is a claim
   about mathematics, not about Lean.
2. `L020` (rank) and `L036` (size) both concern bit pigeonhole but take disjoint routes; nothing in scope composes
   rank into size the way `L042` composes degree into size.
3. The `Search/` helpers are consumed by statements in `lean/PEqualNP/Library/` (`L090`, `L102`–`L112`, `L116`),
   outside the assigned directories; the atlas should record those as this subtree's statement layer.

---

## 8. Key declarations

| # | Path | Declaration | What it states |
|---|---|---|---|
| 1 | `lean/PEqualNP/Defs/ProofComplexityLinK.lean` | `IsLinKDerivation`, `IsLinKWeakening`, `LinKSemWeak` | Res(k,⊕) with weakening as a parameter; termwise vs full semantic. |
| 2 | `lean/PEqualNP/Defs/ProofComplexityBit.lean` | `BPHP`, `linRank` | Bit pigeonhole; F₂-rank of a linear clause's forms (EGI width). |
| 3 | `lean/PEqualNP/Defs/SearchSoS.lean` | `SoSRefutable` | SoS refutation of a parity system in sign variables, `D` = half-degree. |
| 4 | `lean/PEqualNP/ProofComplexity/Helpers/Greedy.lean` | `greedy_bound`, `greedy_step`, `two_pow_le` | `81^((n+1)/3) ≤ 73^((n+1)/3)|π|`, hence `2^n ≤ |π|^42`. |
| 5 | `lean/PEqualNP/ProofComplexity/Helpers/Critical.lean` | `exists_medium`, `medium_or_small` | Some clause of any PHP refutation has least implying set in `(f/3, 2f/3]`. |
| 6 | `lean/PEqualNP/ProofComplexity/L009.lean` | `L009` | Haken: `∃ ε > 0`, `2^(εn) ≤ |π|` (here `ε = 1/42`). |
| 7 | `lean/PEqualNP/ProofComplexity/L011.lean` | `L011` | Wide-clause lemma: some clause has `2(n+1)² ≤ 9|mono C|`. |
| 8 | `lean/PEqualNP/ProofComplexity/Helpers/BitPHP.lean` | `bphp_rank` | Every Res(⊕) refutation of BPHP has a line of rank `≥ 2^l/4`. |
| 9 | `lean/PEqualNP/ProofComplexity/Helpers/SizeBound.lean` | `bphp_size` | `2^l·C(2^l+1,2)+1 ≤ |π|`: minimal unsatisfiability forces every axiom. |
| 10 | `lean/PEqualNP/ProofComplexity/L036.lean` | `L036` | `exp (2^l/(32768 l²)) < |π|` for dag-like Res(⊕) on BPHP, `l ≥ 32`. |
| 11 | `lean/PEqualNP/ProofComplexity/Helpers/DegSizeAssembly.lean` | `degree_to_size`, `degree_to_size_256` | `exp (D²/(1024 card V)) ≤ |π|` from a degree-`D` PC lower bound. |
| 12 | `lean/PEqualNP/ProofComplexity/L043.lean` | `L043` | Bounded-degree `(n/s₀,2)` boundary expanders exist for all large `n`. |
| 13 | `lean/PEqualNP/ProofComplexity/L046.lean` | `L046` | No degree-`D` PC refutation of `graphPHP G` on an `(s,2)` expander when `2(D+1) ≤ s`. |
| 14 | `lean/PEqualNP/ProofComplexity/L017.lean` | `L017` | No polynomial bounds Res(⊕) refutations of `PHP (n+1) n`. |
| 15 | `lean/PEqualNP/ProofComplexity/L048.lean` | `L048` | Some 3-CNF family has no polynomially bounded dag-like Res(⊕) refutation. |
| 16 | `lean/PEqualNP/ProofComplexity/L054.lean` | `L054` | For every `k ≥ 1`, Res(k,⊕) is not polynomially bounded on functional PHP. |
| 17 | `lean/PEqualNP/ProofComplexity/L065.lean` | `L065` | Constant width and PC degree, yet some line has rank `≥ n/c` in every Res(⊕) refutation. |
| 18 | `lean/PEqualNP/ProofComplexity/L072.lean` | `L072` | Same shape with `n² ≤ c|π|` lines (quadratic size at constant F₂ degree). |
| 19 | `lean/PEqualNP/ProofComplexity/L074.lean` | `L074` | Lift with few cross-block incidences ⟹ base resolution refutation of width `≤ 3(w-1+I₀)`. |
| 20 | `lean/PEqualNP/Search/Helpers/Width/Walk.lean` | `width_lower` | Res(lin)/ℤ on BPHP needs a line with `> 2^m` equations at `8m` bits. |
| 21 | `lean/PEqualNP/Search/Helpers/Tree/Delayer.lean` | `tree_superpoly` | Tree-like Res(lin)/ℤ on BPHP needs superpolynomially many nodes. |
| 22 | `lean/PEqualNP/Search/Helpers/BW/Core.lean` | `adag_lower'` + `Bridge.bw_superpoly` | Rectangle dags need `2^(2^(s-1)-1)` nodes ⟹ superpolynomial dag size. |
| 23 | `lean/PEqualNP/Search/L002Refutation.lean` | `L002Refutation` | No fixed width refutes all unsatisfiable 3-CNFs (Tseitin on split grids + Duplicator). |
| 24 | `lean/PEqualNP/Search/L004Refutation.lean` | `L004Refutation` | Semantic weakening kills the Res(lin) bit-pigeonhole bound: polynomial dag refutations exist. |
| 25 | `lean/PEqualNP/Search/Helpers/Hierarchy/Root.lean` | `sosWall_root` | No width-`d` Gaussian refutation ⟹ no degree-`2D` SoS refutation for `2D ≤ d`. |
