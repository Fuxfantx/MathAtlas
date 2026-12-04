# GRH-compact — reuse guide

What to reach for when the real task touches `grh-compact`. Paths are relative to
`grh-compact/`.

## 1. If the task asks about the GRH proof

Read in this order:

1. `src/Statements.lean` — the exact five propositions.
2. `src/New/Main.lean` — the spine: ★ inequality, one-sided bound, `New.grh`.
3. `src/New/Endgame/ShortAndEnough.lean` — Theorems A and B, `heightPerRow_le`, `remainder_eq`.
4. `src/New/Endgame/LongForms.lean` — Theorem C, volume ratios, `exists_family_covolumeSq_le`.
5. `src/New/Seesaw/SeesawTheorem.lean` — the exact identity.
6. `GUIDE.md` — the letter dictionary and reading order.

## 2. Load-bearing declarations

| Declaration | Module | What it gives |
|---|---|---|
| `Data.short_forms` | `New.Endgame.ShortAndEnough` | Theorem A: small integral projected Poincaré series + index bound. |
| `Data.enough_forms` | `New.Endgame.ShortAndEnough` | Theorem B: few translates span all but `4/b²` of rows. |
| `Data.integral_forms_long` | `New.Endgame.LongForms` | Theorem C: `D(h_main−3fa log⁴b) ≤ V+2δ`. |
| `Data.exists_family_covolumeSq_le` | `New.Endgame.LongForms` | A+B family with covolume bound. |
| `star_inequality` | `New.Main` | `D.m * D.remainder ≤ D.logB^2 * D.budget`. |
| `Data.heightPerRow_le` | `New.Endgame.ShortAndEnough` | Level-prime choice makes the height per row fit. |
| `Data.remainder_eq` | `New.Endgame.ShortAndEnough` | Remainder as `#thick`/`#tops` prime errors. |
| `entireL_ne_zero_of_primeError_le` | `New.Endgame.OneSidedCriterion` | One-sided bound ⇒ zero-free half-plane (Landau). |
| `IsPolar.exists_window_sub_mul_le` | `New.Endgame.OneSidedCriterion` | Good second scale in a long window. |
| `New.grh` | `New.Main` | GRH in half-plane form. |
| `New.zeros_on_line` | `New.Main` | Zeros of Dirichlet L on the critical line. |
| `New.zeta_zeros_on_line` | `New.Main` | Zeros of ζ on the critical line. |

## 3. Reusable abstractions

### `HasLogBound` (`src/New/Data/Magnitudes.lean`)

A typeclass for monomial bounds on the scales:

```lean
class HasLogBound (D : Data P) (u : Bool) F (l : outParam ℝ) where
  out : ite u (|F| ≤ exp l) (exp l ≤ F)
```

Use it when a goal is "for large enough `x`, `A ≤ B`" and both sides are monomials in
`x, x₁, b`. The workhorse is `D.le_of_hasLogBound`. Instances cover products, sums, powers,
inverses, square roots, factorials, `π`, and the specific `Data` quantities.

### `HeightLe` (`src/New/Heights/Heights.lean`)

A predicate for heights of families indexed by `ℓ`-adic embeddings. Use `.mul`, `.prod`, `.pow`
to add bounds and `.nonneg` for the product formula.

### `Data` (`src/New/Data/AdmissibleData.lean`)

One record carries all parameters. If you add a construction, add it as an abbreviation in
`namespace Data` rather than a new global parameter.

### Seesaw (`src/New/Seesaw`)

If a task needs to compare a definite and an indefinite theta construction, start from
`Data.seesaw` and the unfolding lemmas, not from scratch.

## 4. Background by topic

| Topic | Where |
|---|---|
| Adeles, Haar measure, reduction, Minkowski | `src/Lib/Adelic/**` |
| Class field theory, Chebotarev, Hecke L | `src/Lib/ClassField/**` |
| Étale cohomology, proper base change, Hodge | `src/Lib/Cohomology/**` |
| Shimura varieties, PEL moduli, uniformization | `src/Lib/Shimura/**` |
| p-adic Hodge, Kisin modules, period rings | `src/Lib/PadicHodge/**`, `PadicComparison/**` |
| Automorphic Galois representations | `src/Lib/GaloisRep/**` |
| Weil representation, theta kernels, seesaw | `src/Lib/Weil/**` |
| Siegel–Weil, Rallis | `src/Lib/SiegelWeil/**` |
| Discrete series, Bessel functions | `src/Lib/DiscreteSeries/**` |
| Complex multiplication, σ-functions | `src/Lib/CM/**` |
| Euler systems, Kolyvagin, Stickelberger | `src/Lib/Cyclotomic/**` |
| Landau, Pólya–Vinogradov, quadratic twists | `src/Lib/Analytic/**` |
| Glue: Hensel, schemes, Haar, characters | `src/Lib/General/**` |

## 5. Build and trust

- Lean `v4.35.0`; Mathlib `56a0058…`; `maxHeartbeats = 4000000`; `--tstack=400000`.
- `lake exe cache get` then `lake build`; expect 1–2 hours / 24 GB on 12 cores.
- `scripts/PrintAxioms.lean` checks the five theorems depend only on `propext`,
  `Classical.choice`, `Quot.sound`.
- `Challenge.lean` + `comparator.json` for an independent restatement check.
- `src/Lib` is **not** Mathlib; it is part of the trusted base for this artifact.

## 6. What not to assume

- The proof is a **claimed** proof of GRH; do not present it as established mathematics without
  independent verification.
- The comments/GUIDE are not checked by Lean; only the declarations are.
- The development is optimized for proof length and compile behavior, not readability; use the
  module docstrings and this atlas as the map.
