# The GCT and Library routes in `pequalnp-proofs`

Draft for the P vs NP atlas. Repository `pequalnp-proofs`, HEAD `f323a947b`. Read:
`lean/PEqualNP/Defs/{Gct,Classes,Base,Oracle,Expanders,BranchingProgram}.lean`, the directories
`lean/PEqualNP/Gct/` and `lean/PEqualNP/Library/`, plus `Defs/Algebraic.lean` and
`Defs/RiffleRank.lean` (needed to state the two routes).

## 0. Method and labels

Filtered `MathAtlas/pnp/theorem-catalog.json` (18,610 entries) and
`MathAtlas/pnp/inhouse-docstrings.md` to the scoped paths, checked every quoted statement
against the `.lean` source, and opened the proof modules the docstrings name.

* **[lean]** read from the source here; **[doc]** a docstring claim (paper attribution or proof
  sketch), not verified here; **[check]** a repository fact I confirmed mechanically: no `sorry`,
  no `axiom`, no `native_decide` under `Gct/`, `Library/`, `Defs/` — the one `axiom` is in
  `Defs/ProofComplexityLinK.lean`, outside scope (the project's checker admits exactly `propext`,
  `Classical.choice`, `Quot.sound`). So every `L-…` theorem below is a finished Lean theorem; what
  this does *not* establish is agreement with the literature (§4).

---

## 1. The GCT route

### 1.1 Objects, and what is absent

`Defs/Gct.lean` (86 lines, no proofs): `detPoly R n` (:38), `permPoly R n` (:42);
`HasDetExpression p n` (:47) = `∃ A : Matrix (Fin n) (Fin n) (MvPolynomial σ R)`,
`(∀ i j, (A i j).totalDegree ≤ 1) ∧ A.det = p` — this predicate *is* determinantal complexity, there
is no `dc` function; `HasBorderDetExpression p n` (:54) = coefficientwise limits over `ℂ` of
polynomials with a size-`n` expression; `linSubst g f` (:60) = `bind₁`, replacing `X i` by
`∑ j, g i j * X j`; `orbitClosure f` (:69) = coefficientwise limits of `linSubst (g k) f` for
`g k : Matrix.GeneralLinearGroup ι ℂ`; `padIndex m n` (:77) and `paddedPerm R m n` (:82) =
`x₀₀^(n+1-m) · perm_m` at `(i+1, j+1)`.

**The representation-theoretic half of GCT is absent.** No `Subrepresentation`, no weights, no
plethysm, no multiplicity or occurrence obstruction anywhere in `Gct/`, `Defs/`, `Library/`.
**[check]** (The `rootMultiplicity` hits in `Gct/Helpers/GapLemma.lean:92–93` are univariate root
counting.) What exists instead are four analytic/algebraic obstruction families: Hessian rank at
zeros, adjugate annihilators, dimension bounds for linear spaces through zeros, Bézout counting.

### 1.2 Orbit closure and padding

`L001` (det has its own size-`n` expression), `L002` (pad `n` to `n+1` by `[[A,0],[0,1]]`), `L003`
(`totalDegree ≤ n`), `L004` (`perm_2`, Pólya **[doc]**), `L005` (Valiant **[doc]**: over a field
every polynomial has some expression), `L007` (Grenet **[doc]**: `perm_m` has size `2^m - 1`), `L022`,
`L031` (`HasDetExpression → HasBorderDetExpression`).

`Gct/L006` is the only orbit-closure result: for `m ≤ n`, a size-`(n+1)` expression of `perm_m`
gives `paddedPerm ℂ m n ∈ orbitClosure (detPoly ℂ (n+1))` (Mulmuley–Sohoni **[doc]**). Its helper
`Gct/Helpers/OrbitClosure.lean` supplies the reusable lemmas: `eval_linSubst` (:11)
(`eval w (linSubst g f) = eval (g.mulVec w) f`), `affine_decomp` (:29) and `eval_affine` (:53)
(affine = constant plus linear coefficients), `eval_perm_smul` (:60) (`perm (c • x) = c^m perm x`),
`homMat` (:68) with `linSubst_homMat` (:85) (`linSubst (homMat A) det_{n+1} = paddedPerm`),
`coeff_linSubst_poly` (:122) (coefficients of `linSubst (g + ε • 1) f` are polynomial in `ε`), and
`linSubst_mem_orbitClosure` (:153) — *every* linear substitution, singular included, is in the
closure, since `det (g + ε • 1)` is the characteristic polynomial and vanishes at finitely many `ε`.
No orbit dimension or stabiliser is computed; `orbitClosure` is only a membership target, and its
identification with the Zariski closure is a **[doc]** claim.

### 1.3 Hessian route (Mignon–Ressayre, formalized)

`Gct/Helpers/ChainRule.lean`: `hess p x` (:34) = `Matrix.of fun a b => eval x (pderiv a (pderiv b p))`;
`pderiv_bind₁` (:13); `hess_bind₁` (:49) with `pderiv_pderiv_bind₁` (:38) — for substituted forms
with constant partials, `hess (bind₁ φ p) y = cᵀ * hess p (φ y) * c`; `rank_hess_bind₁_le` (:65), the
one inequality that carries both the plain and the border bound.

`Gct/Helpers/DetHessian.lean` (for `L012`): `hess_det_sum` (:13) (second derivatives of `det_n` as a
signed sum over permutations), `hess_det_diag_ne_zero` (:35) (zero pattern at a diagonal matrix with
`d z = 0`), `rank_hess_det_diag` (:86), `rank_hess_det_singular` (:156) (reduce a singular matrix to
diagonal by transvections, `Matrix.Pivot.exists_list_transvec_mul_mul_list_transvec_eq_diagonal`).
`Gct/Helpers/PermHessian.lean` + `HessKernel.lean` (for `L013`): `mrPoint n` (:56) (all ones with
`1 - (n+2)` at `(0,0)`), `eval_mon_mrPoint` (:59), `hess_perm_sum` (:82), `card_two` (:107),
`card_three` (:125), `hessEntry` (:151), `hess_perm_entry` (:157) (closed form: `n!` off the
diagonal, `-(n+2)(n-1)!` when all four indices are nonzero), `perm_mrPoint` (:217), and
`HessKernel.hess_kernel` (:51): if `α ≠ 0`, `α ≠ β` and `α (S - R i - C j + V i j) - β V i j = 0` on
the interior, then `V = 0`.

| Theorem | Statement (abridged) | Route |
|---|---|---|
| `Gct/L012`, `L013`, `L014` | `rank (hess det_n x) ≤ 2n` at singular `x`; some zero of `perm_m` has Hessian rank `m²`; a size-`n` expression has `rank (hess p y) ≤ 2n` at every zero | transvections; `mrPoint` + `hess_kernel`; chain rule |
| `Gct/L009`, `L010`, `L015` | `m² ≤ 2n` for expressions and border expressions; `m² + 2 ≤ 2n` for `m ≥ 3` | `L013` + `L014` (`Helpers/MignonRessayre.lean`); root persistence (`Helpers/BorderMR.lean`); `MRPlusOne.lean` |
| `Gct/L150` | root-set/coefficient gap over a char-0 field | `Helpers/GapLemma.lean`; service lemma, no consumer among the `L`-files |

### 1.4 Adjugate conditions and tangent spaces

`Gct/Helpers/Tangent.lean`: `gradCLM` (:17), `hasStrictFDerivAt_eval` (:26), and
`pderiv_vanish_of_vanish_on_hypersurface` (:48) — if `q` vanishes on `{p = 0}` near a smooth point
`x`, every tangent vector of `{p = 0}` at `x` kills `∇q`, by the inverse function theorem after
locally replacing the `j`-th coordinate by `p`. `Gct/L018` is that statement. `Gct/L032` adds the
corank-one formula: at a zero of `det A` with nonzero gradient there are `u, v ≠ 0` with `A u = 0`,
`vᵀA = 0`, and every partial of `det A` there equals `v ⬝ᵥ (∂A) u`
(`Helpers/Corank.nondeg_zero_corank_one`).

The adjugate chain: `L020` (`n ≥ 2`, `det M = 0`, `E` in the Hessian radical ⇒ `adj M * E = 0 =
E * adj M`; `Helpers/DetRadical.adjugate_mul_radical`); `L019` (with `adj M ≠ 0`, `adj M * A0 = 0 =
A0 * adj M`, `A0 ≠ 0`, any space of `D` with `D A0 = 0 = A0 D` and `D M ∈ adj(M)·Mat` has
`finrank + 3 ≤ 2n`; `Helpers/DimCount.lean` writes `adj M = v uᵀ`, `D = v aᵀ + b uᵀ`); `L021` (if
`perm_m = det A`, `3 ≤ m`, `2n ≤ m² + 1` and `y` is a zero with full-rank Hessian, then `adj (A y)`
kills the constant part `A0`, via the homogenised `det (s A0 + L z) = s^(n-m) perm z`); `L015`
(`m² + 2 ≤ 2n`, combining `L021` with `L019` along the tangent space). `Gct/L016Refutation` proves
the *negation* of the posted `L016` by the `1 × 1` case (`M = 0`, `E = 1`): `L016` is dead, `L020` is
its corrected version.

### 1.5 Subspace method: linear spaces through zeros

`Gct/L035` is the reduction. *If `y` is a zero of `perm_m` and every subspace `L` with `perm_m`
vanishing on `y + L` has `dim L ≤ k`, then every size-`n` expression has `m² ≤ k + n`.* Proof: write
`A (y + t) = A y + B t` with `B` linear, take `u ≠ 0` in `ker (A y)`, and `L = ker (t ↦ B t u)`;
rank–nullity gives `dim L ≥ m² - n` (`Helpers/SubspaceReduction.eval_add_of_totalDegree_le_one`;
`BorderSubspace.exists_zero_subspace` is the same construction). `Gct/L069` is the border version:
zeros of the approximants persist on a line, each carries such a subspace, and a subsequential limit
of orthonormal tuples spans a space of zeros of `perm_m (y + ·)` (`Helpers/BorderSubspace.lean`).

Inputs and limits:

* `L051`, `L052` — `perm` vanishing on `y + L` forces `∇perm(y)` to kill `L`, the Hessian form to
  vanish on `L × L`, and the `k`-th differential on `L^k`.
* `L050` — cone reduction: vanishing on `y + L` gives vanishing on `y + (L ⊔ span{y})`.
* `L044` — ceiling: *every* zero of `perm_m` lies on an affine space of zeros of dimension `≥ 2m-2`
  (`Helpers/MethodCeiling.lean`: `perm_updateRow_eq`, `rowFun`, `rowEmb`, `sum_lower`), so with
  `L035` the method cannot beat `m² - (2m-2)` at a single zero.
* `L079` — the matching bound for row-product spaces (`∑ dim (U i) ≤ 2m - 2` at the
  Mignon–Ressayre point); general spaces are bigger: `L081` gives a zero of `perm_(k+2)` with a
  zero-space of dimension `k(k+1)/2`, and `L085`, `L087` give further examples.
* Level spaces (where `perm_n (J + t)` is constant `n!`): `L055` (`n = 3` ⇒ `dim ≤ 4`), `L080`
  (`dim = 2n-3` exists), `L094` (`n = 3` ⇒ `dim ≤ 3`, sharp), `L092` (`dim L ≤ G + 2n`), `L083`
  (`dim L + dim W(L) ≤ n²`), and `L077`, which reduces the open statement `L-gct-037` to `G`:
  `HasBorderDetExpression perm_(n+1) N → (n+1)² + 1 ≤ G + 2(n+1) + N`.
* Matrix-space bounds: `L061` (sharp Fermat), `L063`, `L067`, `L090` (Conjecture C), `L098`
  (Lemma I), `L100`–`L102`, `L156`–`L159`, `L163` (T3), `L170`, `L175`.

The reusable core is the Kneser/Fermat pair. `Gct/L065` — Kneser for coordinatewise products of
subspaces of `ℂ^n`: `S ≠ ⊥ → T ≠ ⊥ → (∀ x, x ∈ St ↔ ∀ v ∈ S*T, x*v ∈ S*T) →
dim S + dim T ≤ dim (S*T) + dim St` (Mirandola–Zemor **[doc]**), from
`Kneser/SubalgFinite.finite_subalgebra` (finitely many unital subalgebras of `ι → K`, via Lagrange
level-set indicators), `Kneser/ETransform.etransform` (`S(e) = S ⊓ e⁻¹T`, `T(e) = T ⊔ eS`) and
`Kneser/Assembly.kneser_of`. `Gct/L066` derives Fermat from Kneser
(`Helpers/FermatFromKneser.lean`: `FermatIso` :23, `KneserFor` :28, `stab` :34, `dotDual` :54,
`perp_bound` :75, `exists_indicator` :90); `L061` applies the two.

### 1.6 Smooth-form ("rung") route and Bézout counting

This route avoids Hessians and is the one that reaches superquadratic bounds.

* `L023` — border expressions are closed under affine substitution (`bind₁ g p`,
  `totalDegree (g i) ≤ 1`).
* `Helpers/SmoothAssembly.lean` assembles the smooth-form bound: `totalDegree_det_le_size` (:22),
  `totalDegree_pderiv_le_self` (:36), `polar_totalDegree_le` (:52), `polar_tendsto` (:75),
  `smooth_bound_of` (:92). The object is the *polar system* `Fin.cons f (Fin.cons (∑ C a_j X_j - 1)
  (fun k => ∑ C v_kj ∂_j f))` of `f` with covector `a` and vectors `v`.
* Counting: `L034` (a smooth form of degree `r` in `h+2` variables has `(r-1)^(h+1)` nondegenerate
  zeros of some polar system), `L038` (Bézout `|S| ≤ ∏ (D_i + 1)`), `L039` (weighted Bézout
  `|S| · ∏ w_j ≤ ∏ D_i`), `L040` (the determinant-of-affine-forms case), `L041` (arithmetic:
  `(r-1)(h+1) ≤ 11n`), `L030` (persistence of nondegenerate zeros under coefficientwise limits),
  `L043` (the count for `∑ X_j^r`). `L024` is the payoff: a smooth homogeneous `G` of degree `r ≥ 2`
  in `d ≥ 2` variables with `HasBorderDetExpression G n` satisfies `(r-1)(d-1) ≤ 11 n`.
* The gadget: `Helpers/Rung/Statements.lean` defines `sumSubperm` (:47), `gadgetPoly` (:55) (sum of
  all `r × r` subpermanents), `blockPoly` (:59) (`N` disjoint copies), `GradZero` (:63),
  `RowSpaceGood` (:69), `RowsBounded` (:75). Its header says "STATUS: statements only" — the fleet
  convention for a file of `def … : Prop`; the proofs are in sibling modules, and
  `Rung/BlockPerm.blockPerm` (:44) (Theorem C **[doc]**: the block sum is an affine restriction of a
  permanent of size `a + N(b+r) - r`, constant `stab(grp) · (-1)^(r+1) · stab(pad)`) and
  `Rung/AssemblyBound.assemblyBound` (:13) are theorems. `L057`: for every `R`, arbitrarily large
  `m` admit an affine restriction of `perm_m` to a smooth form with `(r-1)(d-1) ≥ R m²`. `L056`:
  from `L057`, `L024`, `L023`, for every `R` arbitrarily large `m` have border complexity `≥ R m²`;
  `L074` strengthens this to all large `m` (`Rung/AllM.allLarge`).
* The rest of the chain: `L064` (`3n ≥ 2m² - 10m + 11`), `L070`/`L072`
  (`2m² + 11 ≤ 3n + 10m` for `m ≥ 3`), and restatement lemmas converting between
  `HasBorderDetExpression` and explicit matrix sequences (`L054`, `L068`, `L073`, `L076`, `L082`).
  `L027` is the conditional *cubic* assembly: from `L023`, `L024` and a hypothesis asserting a
  specific smooth restriction of `perm_(11k)` with `r ≥ k/3`, `d ≳ k²`, it derives `m³ ≤ c n`. No
  `L`-file states that hypothesis alone, so the cubic bound is a route marker, not a result.

### 1.7 Riffle rank

`Defs/RiffleRank.lean`: `IsRiffleBasic` (:31) (`f a b c d = A a * C b c * D b d`, the two-block case
of Rossman's definition **[doc]**), `RiffleRankLe r f` (:35), `pairId` (:40) (`[a=b]·[c=d]`).
`Gct/Helpers/Riffle.lean`: `rank_fin_two` (:48) — `pairId (Fin 2)` is a sum of three basic functions,
by a table over all 16 points, valid over any commutative ring (no division, so characteristic 2 is
covered); `rank_mul` (:75), `rank_prod` (:95), `rank_of_injective` (:115), `rank_fin_le_pow` (:143)
(`n ≤ 2^t ⇒ riffle rank ≤ 3^t`). `L095`–`L097` lift this to all fields; `L218` gives the asymptotic
consequence: for every `c > 0` and `d`, eventually riffle rank `< c n² / (log₂ n)^d`
(`Helpers/RiffleBelow.lean`).

---

## 2. The Library route

### 2.1 Machines, classes, oracles, arithmetic extensions

`Defs/Base.lean` sits on Mathlib's `Turing.FinTM2`: `ComputableInTime` (:24) =
`∃ c : TM2ComputableInTime ea eb f, ∀ n, c.time n ≤ t n`; `ComputableInPolyTime` (:30) =
`Nonempty (TM2ComputableInPolyTime …)`; `DecidableInTime` (:36) / `DecidableInPolyTime` (:40) ask
for a `Bool`-valued `f` agreeing with the set, computed within the bound; `encodePair` (:47);
`DTIME` (:51), `P` (:55), `NP` (:61, verifiers with a `Polynomial ℕ` witness bound),
`PolyTimeReducible` (:68), `NPHard` (:74), `NPComplete` (:78). `Defs/Classes.lean`: `coNP` (:22),
`EXP` (:26) = `DTIME (2 ^ n^k + k)`, `NEXP` (:32) (witnesses `≤ 2 ^ (|x|^k) + k`, verifier
polynomial in the *pair* length). `Defs/Oracle.lean`: `OracleTM2` (:29) = machine + query stack `kq`
+ `queryBit` + labels `ask`/`yes`/`no`; `OracleTM2.step` (:47) at `ask` empties the query stack and
jumps on membership of the reversed stack (bottom-to-top = the query string), one step per query;
`OracleDecidableInTime` (:60), `OracleDecidableInPolyTime` (:68), `OracleP` (:73), `OracleNP` (:79).
`Defs/Algebraic.lean`: `algEncodeNat` (:33) (self-delimiting binary), `AlgExtension` (:38),
`IsMultiquadraticExtension` (:44) (degree ≤ 2 per variable, indicator of the oracle on the cube),
`FieldCodes` (:52) and `FieldCodes.Injective` (:56) (an arbitrary naming of field elements — the
theorem is stated for *every* injective naming), `extOracle` (:60) (one query = one bit of one value
of one polynomial).

### 2.2 Baker–Gill–Solovay, both theorems

Relaxations: `Library/L057` (`P ⊆ P^A`), `L067` (`A ∈ P^A`), `L068` (preimages), `L069`
(`P^A ⊆ NP^A`), `L078`/`L080`, `L084`/`L085` (`P^∅ = P`, `NP^∅ = NP`). Enumeration: `L058` — `P^A` is
covered by a countable family `g i`, each depending on the oracle only through `≤ q i (|x|)` strings;
proved in `Helpers/OracleCanon.lean` by translating every oracle machine onto finite numbered types
(`CodeData`, `canonData`, `accepts_canon` preserves acceptance relative to *every* oracle), with
`Helpers/OracleQueryLength` bounding queries by `B + maxPush·n`. Then `L059` (the diagonal: a
"same-length witness" language is outside `P^B`), `L060` (it is in `NP^B`), and `L062`
(`∃ B, P^B ≠ NP^B`, assembled by `Helpers/BGSSeparation.separation_of_enum`). Conversely `L061`
(`∃ A, P^A = NP^A`) uses `L071` (enumeration of oracle verifiers with local dependence) and `L072`
(the padded oracle by recursion on length: `PaddedOracle.exists_fix`, `pad`, `exists_pad_exp`,
`exists_surj_poly`).

### 2.3 Diagonalisation and hierarchy

`Library/L011` (for every `k`, a language in `P` outside `DTIME (n^k + k)`), `L012` (in `EXP` outside
`P`), `L014` (`NP ⊆ EXP`), `L088` (time hierarchy with a fixed polynomial gap for
time-constructible bounds, `Universal/GenHierarchy.lean`), `L051` (`P ⊂ EXP`), `L053`
(`NP ⊂ NEXP`), `L019` (Ladner **[doc]**: `P ≠ NP` gives `L ∈ NP \ P` that is not `NP`-hard, by the
padded delayed diagonal in `Library/Ladner/`). The diagonal is always against the interpreter `V` of
`Library/Universal/Verify.lean`, with the clock computed by a padding function (`L055`, `L083`,
`L100`, `L101`; `L082Refutation` shows no polynomial bound suffices for the `k = 0` padding).

### 2.4 Natural proofs

`Library/L035` takes as hypothesis "there is `F ∈ P` that is large and useful against every
polynomial-size circuit" (`∃ k > 0`, `D.size ≤ 2^(n/k)`, counting inequality
`|A(F,D)|·2^(2^n) - |B(D)|·2^n` times `2^(n/k)` below `2^n·2^(2^n)`) and concludes that no `Q` is
Large, in `P`, and useful against every polynomial bound; `L086` is the same with the hypothesis
restricted to fan-in-two circuits (`MetaComplexity.FanInTwo`), and `L087` chains it to `L073`. The
Razborov–Rudich **[doc]** argument is the implication from the two simulation hypotheses `hA`, `hB`
(`Helpers/RRAssembly.lean`, `RRDistinguisher`, `RRSeeded`, `RRFanInTwo`).

`Library/L093` is the surprise: `Helpers/NaturalVacuous.hyp_false` proves that hypothesis *false* for
the unrestricted model, because `Defs/CircuitLowerBounds` has a MOD 2 gate of unbounded fan-in:
there are `2^n` seeds and tables of length `2^n`, so some nonempty set of positions has constant
parity across the family, and one MOD 2 gate on it accepts all tables or none while accepting half
of all strings. The barrier is vacuous in the unrestricted model; the content is the fan-in-two
variant (`L086`, `L087`).

### 2.5 Algebrization

`L063` (query evasion for one field: for a finite `Y ⊆ F^n`, all but `≤ |Y|` Boolean points `w`
admit a degree-≤2-per-variable polynomial vanishing on `Y` and equal to the indicator of `w` on the
cube), `L064` (union over finitely many fields, `Helpers/QueryEvasionUnion.lean`), `L079` (every
oracle has a multiquadratic extension), `L076` (`NP^{E(A)} ⊆ P^A`), `L065`
(`¬ NP^A ⊆ P^{E(A)}` for some `A, E`; Aaronson–Wigderson Theorem 5.3 **[doc]**), `L070`/`L077` (the
same from an abstract enumeration of oracle verifiers), `L071` (the enumeration). The diagonal
(`Helpers/AlgDiagonal.lean`) keeps the oracle so far, its extension and a bound `N`; stage `i` picks
`n ≥ N` with `q i n < 2^n`, asks `g i` about `1^n`, and on "no" uses `L064` to choose a cube point
`w` and polynomials vanishing on every queried point of arity `n`, then puts `w` at length `n`.

### 2.6 Padding and evasion

`L092` (upward padding: `DTIME (2^n^k + k)` languages, padded in front, are in `P`), `L094` (the
padding is computable in `c·2^n^k + c`), `L095` (a polynomial-time test on an exponentially padded
pair runs in `2^n^j + j`), `L096` (unary-padded witness bounds keep a verifier relation in `NP`),
`L097` (projection of an `NP` language along a polynomial-time map), `L082Refutation`/`L083`. The
machinery is finite-state transducers with explicit time bounds (`Helpers/PadMap.fst2_time`,
`PadTest`, `Universal/Prims`/`PrimsCPT`), plus `Helpers/OutputLength` (a polynomial-time function has
polynomially long output — so no polynomial-time function can output an assignment indexed by
variable number).

### 2.7 From time to circuits

`Library/L073`: `L ∈ DTIME t ⇒ ∃ c, L ∈ SIZE (fun n => c * (t n + n + 1)^3)`. The proof
(`Helpers/Tableau*.lean`, ~60 KB) encodes a configuration as bits (one-hot label and state; per stack
and cell one bit per symbol plus a height bit), builds one step as two layers of formulas (`eA`
window, `exists_eB` local update), iterates `t n` times and reads the bottom cell of the output
stack. `L074`/`L075`/`L087` feed this into the natural-proofs statement.

### 2.8 Branching programs

`Defs/BranchingProgram.lean`: `Next` (:25), `State` (:32), `Program := List State` (:41),
`Program.run` (:44) with fuel, `Program.eval` (:55) (fuel = number of states), `Program.size` (:59),
`Program.Forward` (:63) (successors have larger index and exist — this is what makes evaluation exact
without a loop check), `Program.ReadsBelow` (:68), `HasBPSize` (:74).
`Library/Helpers/ReplayBP.hasBPSize_of_replay` turns one `decide +kernel` on a Boolean replay over all
`2^n` inputs into `HasBPSize`, which is how branching-program lower bounds are certified;
`BranchingProgramSanity.lean` has the sanity lemmas (`bp_s1`…`bp_s6`: the empty program computes
`false` with size 0, the constant `true` needs size 1, `xor` on two bits needs 3).

### 2.9 Expanders

`Defs/Expanders.lean`: `BipGraph m N := Fin m → Finset (Fin N)` (:29), `rightNbrs` (:32),
`LeftDegLe`/`RightDegLe` (:36/:40), `uniqueNbrs` (:44), `IsBdryExpander G s δ` (:49)
(`δ * |T| ≤ |uniqueNbrs T|` for `|T| ≤ s`), `GEdge` (:53), `graphPHP` (:57), `funGraphPHP` (:63).

**Not used by `Library` at all.** **[check]** the consumers are
`ProofComplexity/{L043,L046,L047,L049,L053,L054,L055,L059,L068,L069}` and their helpers. The
existence theorem is `ProofComplexity/L043`: for all large `n` there is a bounded-degree
`(n/s₀, 2)` boundary expander with `n+1` pigeons and `n` holes, by the probabilistic method over
`b = 8` random permutations (`Helpers/ExpanderGraph`, `ExpanderDet`, `ExpanderPerm`, `ExpanderArith`,
`ExpanderAssembly`; trapping plus union bound, `s₀ = 100000`). Downstream: polynomial-calculus
degree bounds for `graphPHP` (`L046`, `L049`), an exponential Lin lower bound (`L053`), and LinK
lower bounds for `funGraphPHP` (`L054`, `L059`, `L068`, `L069`).

---

## 3. Technique → theorem → encoding

| Technique | Key statement | Encoding / reusable lemmas |
|---|---|---|
| Hessians (rank at zeros) | `Gct/L012`–`L014` | `hess p x := Matrix.of (eval x (∂ₐ∂_b p))`; `hess_bind₁`, `rank_hess_bind₁_le`, `hess_kernel` |
| Tangent spaces | `Gct/L018` | `HasStrictFDerivAt` + `localInverse`; `pderiv_vanish_of_vanish_on_hypersurface` |
| Adjugate / dimension | `Gct/L019`–`L021` | `Matrix.adjugate`, `Submodule.finrank`; `adjugate_mul_radical`, `DimCount.dotKer` |
| Orbit closure | `Gct/L006` | coefficientwise limits; `linSubst_mem_orbitClosure`, `linSubst_homMat` |
| Subspace method | `Gct/L035`, `L069` | `Submodule ℂ (Fin m × Fin m → ℂ)`; `exists_zero_subspace`, `rowFun` |
| Kneser / coding theory | `Gct/L065`, `L066`, `L061` | subalgebras of `Fin n → ℂ`; `finite_subalgebra`, `etransform`, `perp_bound` |
| Bézout counting | `Gct/L024` | weighted support sums; `polar_totalDegree_le`, `smooth_bound_of` |
| Gadget / block sum | `Gct/L057` | `gadgetPoly`, `blockPoly`; `blockPerm`, `assemblyBound` |
| Diagonalisation | `Library/L011`, `L012`, `L088` | `DTIME (fun n => c * t n ^ k + c)`; `GenHierarchy`, `ExpHierarchy` |
| Simulation | `Library/L073` | `Sim F s` gate lists; `sim_step`, `run_bits` |
| Padding / transducers | `Library/L092`, `L072` | `replicate (2 ^ n^k + k) true ++ false :: x`; `exists_fix`, `PadMap.fst2_time` |
| Natural proofs | `Library/L086`; `L093` refutes the unrestricted hypothesis | `Large`, `UsefulAgainst`; `RRAssembly`, `NaturalVacuous.hyp_false` |
| Algebrization | `Library/L063`–`L065` | `AlgExtension`, `extOracle`; `QueryEvasion`, `AlgDiagonal.wOf` |
| Expander counting | `ProofComplexity/L043` | `BipGraph`, `IsBdryExpander`; `permGraph_trap`, `ExpanderArith` |

## 4. Docstring claims vs verified reading

1. **The "ruling" documents are missing.** `Defs/Gct.lean` and `Defs/Base.lean` cite `Gct/README.md`
   and `Library/README.md` as "the ruling behind this file". **[check]** the tree contains only
   `README.md`, `CONTRIBUTING.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `Outside/README.md` and
   `notes/note-1-edge-function-exact-size.md`. The design documents are unrecoverable from the
   repository.
2. **No unfinished proofs in scope.** **[check]** no `sorry`, `axiom`, `native_decide` under
   `Gct/`, `Library/`, `Defs/` except one `axiom` in `Defs/ProofComplexityLinK.lean` (out of scope).
3. **Conditional `L`-files are reduction steps, not gaps.** `Gct/L027`, `L066`, `L070`, `L075`,
   `L077`, `Library/L086` have the shape `(child₁) → … → (statement)`, the fleet's `reduce` kind
   (`CheckLemma.lean` docstring): the hypotheses are discharged by applying the file to the child
   theorem, so they are not axioms.
4. **`Rung/Statements.lean`'s "STATUS: statements only"** describes the file, not the route: the
   `Prop`s there are proved in `BlockPerm`, `AssemblyBound`, `AllM`, `GoodSubspace`, `RowSystem`,
   `FewRows`, `Avoidance`, `LemmaE`, `BoundedZeros`, `Arith`. I read `blockPerm` and `assemblyBound`;
   both are theorems.
5. **`L016` is dead**; `L020` is the corrected version (`n ≥ 2`). Any audit of the GCT chain should
   drop `L016`.
6. **The frontier is the missing numbers.** `Gct/` has no file for `L011`, `L017`, `L025`, `L026`,
   `L028`, `L033`, `L036`, `L037`, `L078`, `L086`, `L091`, `L093`, and nothing between `L102` and
   `L150`. `L-gct-037` is the level-space statement that `L077` and `L083` reduce to, so the
   level-space problem is the live frontier of the subspace method.
7. **The strongest claim to review externally.** `Gct/L056` and `L074` state unconditionally that the
   border determinantal complexity of the permanent is not `O(m²)`, stronger than the `m²/2` bound
   `L010`'s docstring attributes to Landsberg–Manivel–Ressayre. The chain is
   `L057 → L024 (via L034, L038–L041, L030) → L003/L023 → L056 → L074`, with no `sorry` or `axiom`
   underneath. Since `HasDetExpression`/`HasBorderDetExpression` are the standard notions, either
   this is a genuine new result of the project or one of `L034`/`L040`/`L041`/`L024` mis-encodes its
   object. Comparing with the literature was outside this task (no external sources consulted); this
   and `L070`/`L072` (`2m² + 11 ≤ 3n + 10m`) are the first items a reviewer should check.
8. **The GCT programme proper is thin.** No representation theory, no occurrence or multiplicity
   obstruction, no orbit-dimension computation. What is formalized is the lower-bound technique
   around permanent versus determinant (Hessian, adjugate, subspace, Bézout) plus one genuine
   orbit-closure statement (`L006`).
9. **`Expanders` and `BranchingProgram` are not on the Library path.** **[check]** the latter is used
   only by `Library/Helpers/{ReplayBP,BranchingProgramSanity}` and three `Outside/L_clb_*` files; the
   former only by `ProofComplexity`. In an atlas they belong to the proof-complexity and
   circuit-complexity chapters, with the definitions chapter owning the interfaces.
10. **Attributions are docstring-only**: Mignon–Ressayre 2004 (`L009`, `L012`–`L014`),
    Landsberg–Manivel–Ressayre 2013 (`L010`), Mulmuley–Sohoni 2001 (`L006`), Mirandola–Zemor 2015
    (`L065`), Pólya 1913 (`L004`), Valiant (`L005`), Grenet 2011 (`L007`), Marcus–Minc 1961
    (`L008`), Baker–Gill–Solovay 1975 (`Library/L061`, `L062`), Aaronson–Wigderson 2009
    (`Library/L065`), Razborov–Rudich 1997 (`Library/L086`), Ladner 1975, Lovitz–Petrov and Rado
    (`L090`), Krom 1967 (`TwoSat`).

## 5. Key declarations

| # | Declaration | Path:line | Role |
|---|---|---|---|
| 1 | `Gct.detPoly` / `permPoly` | `Defs/Gct.lean:38,42` | the polynomials compared |
| 2 | `Gct.HasDetExpression` / `HasBorderDetExpression` | `Defs/Gct.lean:47,54` | determinantal and border complexity |
| 3 | `Gct.linSubst` / `orbitClosure` / `paddedPerm` | `Defs/Gct.lean:60,69,82` | `GL` action, closure, padding |
| 4 | `Helpers.linSubst_mem_orbitClosure` | `Gct/Helpers/OrbitClosure.lean:153` | any linear substitution is a closure point |
| 5 | `Helpers.linSubst_homMat` | `Gct/Helpers/OrbitClosure.lean:85` | homogenised expression = padded permanent |
| 6 | `Gct.L006` | `Gct/L006.lean` | expression ⇒ padded permanent in the closure |
| 7 | `Helpers.hess` / `rank_hess_bind₁_le` | `Gct/Helpers/ChainRule.lean:34,65` | Hessian, and rank monotonicity |
| 8 | `Helpers.rank_hess_det_singular` | `Gct/Helpers/DetHessian.lean:156` | `≤ 2n` at singular matrices |
| 9 | `Helpers.mrPoint` / `hessEntry` / `hess_kernel` | `Gct/Helpers/PermHessian.lean:56,151`; `HessKernel.lean:51` | full-rank Hessian at the `mrPoint` |
| 10 | `Gct.L009`/`L010`/`L012`/`L013`/`L014`/`L015` | `Gct/L0*.lean` | `m² ≤ 2n`, `2n` rank, `m²` rank, `m²+2 ≤ 2n` |
| 11 | `Gct.L018` + `Helpers.pderiv_vanish_of_vanish_on_hypersurface` | `Gct/L018.lean`; `Helpers/Tangent.lean:48` | tangent-space derivative vanishing |
| 12 | `Gct.L019`/`L020`/`L021` | `Gct/L0*.lean` | adjugate annihilators, `2n-3`, `A0` killed |
| 13 | `Gct.L035` / `L069` | `Gct/L035.lean`, `L069.lean` | subspace reduction (plain, border) |
| 14 | `Gct.L044` + `Helpers/MethodCeiling.rowFun` | `Gct/L044.lean`; `Helpers/MethodCeiling.lean:28` | zero-space `≥ 2m-2`; method ceiling |
| 15 | `Gct.L065`/`L066`/`L061` | `Gct/L0*.lean` | Kneser for codes ⇒ sharp Fermat |
| 16 | `Helpers.smooth_bound_of` | `Gct/Helpers/SmoothAssembly.lean:92` | Bézout assembly `(r-1)(d-1) ≤ 11n` |
| 17 | `Gct.L057`/`L056`/`L074` | `Gct/L057.lean`, `L056.lean`, `L074.lean` | smooth gadget; superquadratic border bound |
| 18 | `RiffleRank.RiffleRankLe` / `Gct.Riffle.rank_fin_le_pow` | `Defs/RiffleRank.lean:35`; `Gct/Helpers/Riffle.lean:143` | riffle rank of `I_n ⊗ I_n`, `3^t` bound |
| 19 | `Library.P`/`NP`/`DTIME`/`coNP`/`EXP`/`NEXP` | `Defs/Base.lean:51,55,61`; `Defs/Classes.lean:22,26,32` | the classes |
| 20 | `Library.OracleTM2.step` / `OracleP` / `OracleNP` | `Defs/Oracle.lean:47,73,79` | oracle machines, relativised classes |
| 21 | `Library.AlgExtension` / `IsMultiquadraticExtension` / `extOracle` | `Defs/Algebraic.lean:38,44,60` | arithmetic oracle for algebrization |
| 22 | `Library.L058`–`L062` | `Library/L0*.lean` | BGS: enumeration, diagonal, both separations |
| 23 | `Library.L063`/`L064`/`L065`/`L076` | `Library/L0*.lean` | query evasion, algebrization |
| 24 | `Library.L073` / `L088` / `L086` / `L093` | `Library/L0*.lean` | circuits from time; hierarchy; natural proofs |
| 25 | `BranchingProgram.HasBPSize` / `Expanders.IsBdryExpander` | `Defs/BranchingProgram.lean:74`; `Defs/Expanders.lean:49` | interfaces for the other routes |

## 6. What to read next

GCT: `Defs/Gct.lean`, then `Helpers/OrbitClosure.lean`, `ChainRule.lean`, `DetHessian.lean`,
`PermHessian.lean`, `HessKernel.lean` (the complete Mignon–Ressayre development), then
`SubspaceReduction.lean` + `MethodCeiling.lean` + `L044`, then `FermatFromKneser.lean` with
`Helpers/Kneser/`, then `SmoothAssembly.lean` with `Helpers/Rung/`. Library:
`Defs/{Base,Classes,Oracle,Algebraic}.lean`, then `L058`–`L062` (BGS), `L063`–`L077` (algebrization),
`L073` with `Helpers/Tableau*.lean`, `L086`/`L093` with `Helpers/RR*` and `NaturalVacuous.lean`, and
`L092`–`L096` (padding).
