# GRH-compact — end-to-end architecture

Source: `grh-compact/README.md`, `GUIDE.md`, `src/Statements.lean`, `src/New/Main.lean`,
and the module docstrings of `src/New`. File paths below are relative to `grh-compact/`.

> The proof claims below are as stated by the source development. This atlas records the
> architecture and names; it does not independently re-check the Lean development or the theorem.

## 1. What is claimed

Five theorems in `src/Main.lean`, all reduced to one half-plane statement:

| Theorem | Statement (Lean name) |
|---|---|
| Riemann Hypothesis | `riemannHypothesis : RiemannHypothesis` |
| zeros of ζ on the line | `riemannZeta_eq_zero_re : RiemannZetaZerosOnLine` |
| no zeros right of 1/2 | `LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf` |
| zeros of L on the line | `LFunction_eq_zero_re : DirichletLZerosOnLine` |
| primitive case | `LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine` |

The load-bearing result is `New.grh : DirichletLNonvanishingRightOfHalf`:

```lean
∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
  1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0
```

All moduli and all characters, primitive or not; the pole of the principal character at `s = 1`
is the only exception. The other four are deductions (`New.zeros_on_line`,
`New.zeta_zeros_on_line`) using the functional equation and Mathlib's `riemannZeta`.

The README says the proof uses only `propext`, `Classical.choice`, `Quot.sound`; the project was
checked with Lean v4.35.0 / Mathlib commit `56a0058…`, and Comparator v4.35.0 accepted the five
statements. This atlas records the architecture, not an independent verification.

## 2. Provenance and shape

- Proof idea: **Levent Alpöge**, with Claude; this is a compact rewrite (~76k lines of code,
  ~112.8k physical lines total) of a longer ~300k-line edition.
- `src/Lib` — 573 files of background mathematics that Mathlib lacks, written in the exact form
  needed by the argument. Imports nothing from `src/New`.
- `src/New` — 219 files: the actual proof. Start at `src/New/Main.lean`; `GUIDE.md` gives the
  reading order and the letter dictionary.
- `src/Statements.lean` imports only Mathlib; `Challenge.lean` restates the five theorems with
  `sorry` for Comparator.

## 3. The one-line proof

> Compare two ways of measuring the same chain of theta lifts. The upper bound comes from short
> Poincaré series and enough translates; the lower bound comes from heights, the product formula
> and a family of twists. Their difference is a weighted count of primes in a class mod 18480
> that do not split in an imaginary quadratic field. A one-sided bound on that prime count,
> fed into Landau's lemma, forbids zeros of Dirichlet L-functions to the right of 1/2.

## 4. The proof spine, with names

### 4.1 Parameters and data (`src/New/Data`, `src/New/Seesaw/IndexTypes.lean`)

- `N₀ = 18480`; `d` is a prime congruent to `N₀/2 − 1` mod `N₀` (`Parameters`). Then
  `K = ℚ(√−d)` is imaginary quadratic and `d ≡ 7 mod 8` is available for the quadratic-twist
  argument in the endgame.
- `E = K(ζ)` with `ζ` of order `N₁ = 3^c · 2^s · N₀`; `E` is CM, with many infinite places.
- **Tops**: infinite places of `E` whose class in `(ℤ/N₁)^×` is `1 mod N₀` (`Data.tops`).
- **Thick places**: a subset of tops satisfying a three-term spacing/independence condition
  (`Data.thick`, `Data.three_term`).
- **Scales**: `x`, `x₁`, `b` with `log b ≪ x ≪ x₁ ≪ b` (precisely
  `(log b)^100 ≤ x`, `x^(10^6) ≤ x₁`, `x₁^(10^6) ≤ b`, etc. in `Data.scale`).
- **Ranks**: `m ∈ [√x, 2√x]` theta lifts; `r ∈ [x^5, 3x^5]`; `k = r + 1 − m`; `t = 5r`.
- **Level**: a prime `N ≡ 1 mod M_ω²` with `log N` in a short window around
  `logLevelTarget` (`Data.N`, `Data.log_N_mem_window`).
- **Primes `g₀, g₁`**: `g_i ≡ 1 mod N₁d`, `M_ω² ∣ g_i − 1`, of size `b^10 … b^11`; `g = g₀g₁`.
- **Twists `ϑ`**: tame characters of `U(1)` with controlled conductor, used to build the family
  of twists in Theorem C.
- **Prime sum** (`Data.primeSum`): for a place `σ` and real `y`,

  ```
  ∑_{1 ≤ ν ≤ a} Λ(ν) · (1 − (ν/d)) · max(y/ν − w(σ), 0)
  ```

  where `w(σ)` is the nominal weight `a/x` at thick places and `a/x₁` elsewhere.
- **Remainder** (`Data.remainder`): the sum over tops of `primeSum(a, τ) − mainAsk`, where
  `mainAsk = a(log a − 1 − ℓ − w̄)` is the expected main term (`ℓ = chowlaSelbergConst d`).
- **Budget** (`Data.budget`): `f · a · (log b)³`, with `f = #infinite places of E`.

### 4.2 Columns, rows and theta lifts

- **Columns** (`Data.Column`): algebraic modular forms on a **definite** unitary group `U(k)`.
  Finite-dimensional, integral structures, Hecke operators; the source of the construction.
- **Rows** (`Data.rows`): "good forms" on an **indefinite** unitary group `U(r)`, cut out by a
  central idempotent `e₀` in the group algebra of `G = ∏ GL_r(𝔽_w)` over the chosen places above
  `g` (`Data.goodForms`, `Data.rows`, `Data.rowDim`).
- **Poincaré series** (`Data.poincare`): maps ramified columns to rows by a projected Poincaré
  series. The projected version `Data.projectedPoincare` averages over translates by `G`.
- **Theta chain** (`Data.Θ`): `Θ_ϑ = iotaAtLevel ϑ ∘ rows.subtype` — the `m`-fold theta lift of
  a row, restricted to the rows. Its squared determinant is `Data.𝔷 ϑ`; the individual factors
  are `Data.liftVolume ϑ j`.
- **Seesaw identity** (`Data.seesaw`, `src/New/Seesaw/SeesawTheorem.lean`): for a ramified column
  `φ` and every twist, the restricted definite chain of lifts of `φ` is a non-zero constant
  (independent of `φ` and the twist) times the indefinite chain of lifts of the Poincaré series
  of `φ`. The constant is controlled; periods unfold to finite coset sums with denominators
  dividing powers of the twist conductor.

This is the conceptual heart: **an exact identity between a definite (computable, integral)
object and an indefinite (analytic, prime-weighted) object.**

### 4.3 The three theorems

The proof needs three inequalities about a family `y : Fin n → rows`:

- **Theorem A — short forms** (`Data.short_forms`, `New/Endgame/ShortAndEnough.lean`).
  There is a rational `q > 0` and `B = q • projectedPoincare` such that:
  (a) the integral ramified columns `φ` with all conjugate norms
  `‖Θ₁ B_s φ‖²_σ ≤ exp(h_main − m·rem + log b · budget)` span the ramified columns;
  (b) for any finite set `t ⊆ G`, any family in `⋃_{s∈t} B_s(integralRamified)` has index
  (`Data.IndexLe`) at most `#t · dim(Column) · budget`.
  *Meaning*: there are enough small, integral forms, and their index (denominator) is controlled.

- **Theorem B — enough forms** (`Data.enough_forms`).
  There is a set `t ⊆ G` with
  `#t · dim(Column) ≤ 5 · dim(rows) · log(1 + b²)` whose images span dimension at least
  `(1 − 4/b²) · dim(rows)`.
  *Meaning*: a few translates almost span the target; only a `4/b²` fraction of dimensions is
  missing.

- **Theorem C — long forms** (`Data.integral_forms_long`, `New/Endgame/LongForms.lean`).
  If `y` is a family of `n ≥ (1 − 4/b²)·dim(rows)` independent rows with index `≤ δ` and all
  untwisted lifts of squared covolume `≤ e^V`, then
  `dim(rows) · (h_main − 3 · f a log⁴ b) ≤ V + 2δ`.
  *Meaning*: an almost-spanning family with controlled index cannot have too small a covolume;
  the lower bound is the main height minus an error.

The proof of C:
1. `heightLe_volume_rows`: the ratios `𝔷(θ_ι)/𝔷(1)` have height `≤ V + 2δ + dim(rows)·b`, using
   a basis completion (`crude_rows`) and a determinant estimate (`one_determinant`).
2. `heightLe_volume_ratio_sq`: the inverse ratios `𝔷(1)²/𝔷(θ_ι)²` have height
   `≤ 2·dim(rows)·(2 f a log⁴ b − h_main)`, using the factorization
   `𝔷(ϑ) = |c(ϑ)|^D ∏_j liftVolume(ϑ^j)` (`volume_iota_eq_prod_liftVolume`) and the height gain
   per lift (`heightLe_liftVolume_ratio`).
3. Heights add; the product is `1`; the height of `1` is `≥ 0` (`HeightLe.nonneg`, product
   formula). This yields the inequality.

### 4.4 Assembling the ★ inequality (`star_inequality`)

`Data.exists_family_covolumeSq_le` combines A and B: take a basis among the translates, get
`n ≥ (1 − 4/b²)D` independent rows with index `≤ 5D log(1+b²)·budget` and
`covolumeSq ≤ exp(n(h_main − m·rem + f a log⁴ b))`.

Then `star_inequality` plugs this family into C and divides by `D`:

```lean
lemma star_inequality {P} {D : Data P} :
    D.m * D.remainder ≤ D.logB ^ 2 * D.budget
```

The proof is a calculation with `h_main` cancelling, the missing dimensions contributing
`4/b² · b² x^99`, and the index contributing `10 log(1+b²)·budget`; the sum is bounded by
`log b · budget` using `HasLogBound`.

### 4.5 From ★ to a one-sided prime bound

- `Data.heightPerRow_le`: the level prime `N` is chosen so that the height per row satisfies
  `heightPerRow ≤ h_main − m·rem + budget`. This is where Stirling and the explicit formula for
  `log N` enter; the choice of `N` makes the level pay the excess of the lifts' size over their
  expected divisibility.
- `Data.remainder_eq`: rewrites the remainder as
  `a · (#thick · (R_{N₀}(x) − R_{N₀}(x₁)) + #tops · R₁(x₁))`,
  where `R_M(x) = primeError d M x`. This is the bridge from the covolume inequality to the
  weighted prime count.
- `eventually_primeError_le_rpow`: for `0 < ε < 1/100`,
  `primeError P.d P.N₀ x ≤ x^(8ε − 1/2)` eventually.
  Proof: choose `x₁` in a long window `[t, t²]` where
  `R_{N₀}(x) − (#tops/#thick) R₁(x₁) ≤ e^{−t}` using
  `IsPolar.exists_window_sub_mul_le`; then apply `star_inequality` and the scale calculus.
  The point of the window lemma is to avoid a pointwise prime number theorem in progressions.
- `IsPolar.exists_window_sub_mul_le`: if `E, E'` are `O(e^v)` and their Laplace transforms
  continue without poles in `Re s ≥ 1`, then for all large `t` and every `X ∈ [0, e^t]` there is
  `u ∈ [t, t²]` with `E(u) − X E'(u) ≤ e^{−t}`. The proof integrates
  `v^k (E(v) − X E'(v) − e^{−t})` against exponentials and uses the Laplace moment bounds.

### 4.6 From one-sided bound to GRH

- `entireL_ne_zero_of_primeError_le` (in `New/Endgame/OneSidedCriterion.lean`):
  let `β > 1/2`, `a` a unit mod `M`, and suppose every prime `d ≡ a mod M` is `7 mod 8`, prime
  to `M`, and satisfies `primeError d M x ≤ x^{β−1}` eventually. Then `entireL χ` has no zero
  in `Re s > β` for any `χ mod M`.
  Ingredients: `entireL` (the completed L-function), Landau's lemma on the Mellin transform of
  the prime error, a quadratic twist to rule out a real zero, and the pole analysis of
  `logDeriv entireL`.
- `New.grh`: given a zero `ρ` with `Re ρ > 1/2`, set
  `ε = (min(Re ρ, 1) − 1/2)/51`. Induce `χ` to level `N₀ = 18480 q`, use the class
  `9240q − 1` (a square root of 1 mod `N₀`), and apply the one-sided criterion with
  `β = 8ε + 1/2 < Re ρ`. The prime bound is `eventually_primeError_le_rpow`.
- `New.zeros_on_line` / `New.zeta_zeros_on_line`: the functional equation and the standard
  completion of `L` give the on-line statements from non-vanishing right of `1/2`.

## 5. Why the proof is unusual

- It does **not** prove a classical zero-free region by estimating `ζ'/ζ` or a Vinogradov–Korobov
  region. It proves a *strong one-sided bound* on a weighted prime count in a fixed arithmetic
  progression and a fixed quadratic field, then uses Landau's lemma.
- The prime count is not obtained from a prime number theorem in progressions; it is obtained
  from **heights of theta lifts**. The "prime" information enters through the arithmetic of
  non-split primes and the level `N`.
- The argument is a *tour de force of formalization*: it needs adelic harmonic analysis, theta
  correspondence, Galois representations, p-adic Hodge theory, etale cohomology and class field
  theory, all in one dependency cone.

## 6. Trust boundary

- `src/Statements.lean` imports only Mathlib and states the five theorems in Mathlib's terms.
- `src/Main.lean` proves them from `New.grh`.
- `New.grh` depends on the ★ inequality and the one-sided criterion.
- The ★ inequality depends on A, B, C, whose proofs depend on `src/Lib`.
- `src/Lib` is "known results" but is not Mathlib; it is part of the trusted code base for this
  artifact. The README says every file compiles without `sorry`, and the five theorems depend
  only on the three standard axioms.

## 7. Recognition checklist

If you remember only this, you can place the project:

1. Claimed GRH proof via **theta-lift covolume comparison**, not a classical zero-free region.
2. Three theorems: **short forms A**, **enough forms B**, **long forms C**.
3. **★ inequality** bounds `m · primeError` by `(log b)² · f a log³ b`.
4. **One-sided criterion** + **Landau's lemma** converts to a zero-free half-plane.
5. **Window lemma** chooses `x₁` to avoid PNT-in-progressions.
6. Enormous **`src/Lib`** supplies adeles, CFT, Galois reps, p-adic Hodge, etale cohomology.
7. Formalization idiom: **`HasLogBound`** monomial calculus with explicit constants.
