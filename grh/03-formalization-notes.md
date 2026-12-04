# GRH-compact — formalization notes

This note records the Lean-level patterns that make the GRH development recognizable and
navigable. It is not a tutorial; it is a map of the idioms you will see in nearly every file.

## 1. Project configuration

`lakefile.toml`:

```toml
name = "GRH"
srcDir = "src"
defaultTargets = ["Lib", "New", "Main"]
moreLeanArgs = ["--tstack=400000"]

[leanOptions]
autoImplicit = false
relaxedAutoImplicit = false
maxSynthPendingDepth = 3
maxHeartbeats = 4000000
```

- Lean `v4.35.0` (`lean-toolchain`), Mathlib pinned to `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- `maxHeartbeats` is raised 4,000,000; the default is 200,000. This is a proof that needs
  computation and typeclass search, not a lightweight library.
- Three libraries: `Lib` (`Lib.+`), `New` (`New.+`), `Main` (`Statements`, `Main`).
- `Challenge` reuses `srcDir = ".."` so Comparator can restate the five theorems.

## 2. `Parameters` and `Data`: one record for the whole proof

`Data P` (`src/New/Data/AdmissibleData.lean`) is a structure carrying **all** the parameters of
the argument:

```lean
structure Data (P : Parameters) where
  (logX logB logX₁ : ℝ) (s m r : ℕ) ...
  thick : Finset _
  g : Fin 2 → ℕ
  piG : 𝓞 P.K
  scale : ...
  m_mem : ...
  r_mem : ...
  ...
```

Everything downstream is an abbreviation in `namespace Data`:

- `D.x = exp D.logX`, `D.b = exp D.logB`, `D.E`, `D.N₁`, `D.f`, `D.k`, `D.t`, `D.a`, `D.N`;
- `D.tops`, `D.thick`, `D.w`, `D.nominalWeight`;
- `D.primeSum`, `D.remainder`, `D.budget`, `D.dirCost`, `D.mainHeight`, `D.mainAsk`;
- `D.rows`, `D.Column`, `D.rowDim`, `D.Θ`, `D.𝔷`.

**Pattern**: the proof is parameterized by a `Data` record, and every theorem is a lemma in
`namespace Data` with `D` implicit. This keeps the enormous parameter set consistent and lets
typeclass inference find the scale bounds.

## 3. `HasLogBound`: the asymptotic calculus

Definition (`src/New/Data/Magnitudes.lean:18`):

```lean
class HasLogBound (D : Data P) (u : Bool) F (l : outParam ℝ) where
  out : ite u (|F| ≤ exp l) (exp l ≤ F)
```

- `u = true` → upper bound `|F| ≤ exp l` (`HasLogUpper`).
- `u = false` → lower bound `exp l ≤ F` (`HasLogLower`).
- `l` is an `outParam`, so Lean can infer the exponent from the typeclass instance.

The API is a small arithmetic system:

| Lemma/instance | Meaning |
|---|---|
| `HasLogBound.mul` | `l + l'` for `F * G` |
| `HasLogBound.add` | `max l l' + 1` for `F + G` |
| `HasLogBound.inv` | `-l` |
| `HasLogBound.pow` | `A * l` |
| `HasLogBound.sqrt` | `l / 2` |
| `HasLogBound.of_mem_Icc` | derive from `G ≤ F ≤ H` |
| `HasLogUpper.of_abs_le` | transfer upper bound |
| `HasLogLower.of_le` | transfer lower bound |
| `Data.le_of_hasLogBound` | if `F ≤ exp l`, `exp l' ≤ G`, and `l < l'`, then `F ≤ G` |
| `Data.lt_of_hasLogBound` | strict version |
| `Data.nat_le_of_hasLogBound` | natural-number version |

The exponent comparison `l < l'` is **not** usually proved by hand: the default argument is
`by clear_aux_decl; ...; grind (splits := 99) [D.scale]`, i.e. it is discharged from the scale
conditions in `Data.scale`.

**Why this matters**: a lemma like

```lean
lemma eventually_primeError_le_rpow ... :
    ∀ᶠ x in atTop, primeError P.d P.N₀ x ≤ x ^ (8 * ε + 2⁻¹ - 1) := ...
```

is proved by reducing both sides to monomials in `x, x₁, b` and letting `le_of_hasLogBound`
compare exponents. There is no asymptotic `O`-notation in the final statements.

## 4. `HeightLe`: heights as a predicate

`src/New/Heights/Heights.lean`:

```lean
abbrev PrimePadicIso := Σ l : Nat.Primes, ℂ ≃+* PadicAlgCl l

def HeightLe c (y : PrimePadicIso → ℂ) :=
  ∃ᵉ (H) (α) (e : ℕ → ℝ), H ≠ 0 ∧
    (∀ σ : ℂ ≃+* ℂ, ‖σ H‖ ≤ α.exp) ∧
    (∀ ι : PrimePadicIso, ‖ι.2 (H * y ι)‖ ≤ (e ι.1).exp) ∧
    ∀ᶠ M in atTop, α + ∑ l ∈ range M with l.Prime, e l ≤ c
```

- A **family** `y` is indexed by all `ℓ`-adic embeddings `ℂ → ℚ̄_ℓ`.
- A single nonzero `H` clears denominators; `α` bounds the archimedean conjugates; `e_l` bounds
  the `ℓ`-adic absolute values.
- The height bound is the eventual sum `α + ∑_{l<M} e_l`.
- `HeightLe.mul`, `.prod`, `.pow` add bounds; `HeightLe.nonneg` is the product formula
  (`HeightLe c 1 → 0 ≤ c`).

**Pattern**: to prove `HeightLe c (𝔷 θ / 𝔷 1)`, prove separate bounds for the numerator and
denominator families, multiply, and rearrange. The product formula is the only place where
"heights are non-negative" enters.

## 5. Tactic idioms

| Idiom | Where/why |
|---|---|
| `grw [h1, h2]` | Monotone/inequality rewriting. Pervasive in `Main.lean`, `ShortAndEnough.lean`, `OneSidedCriterion.lean`. It chains bounds without naming intermediate terms. |
| `bound` | Closes arithmetic/inequality goals from hypotheses and positivity facts. |
| `grind [h1, h2]` | Lean's `grind` tactic, used for typeclass/instance goals and algebraic consequences. Often `grind [D.scale, ...]`. |
| `field` | Field simplification, often `field [(HasLogBound.pos D).ne']`. |
| `positivity` | Nonnegativity side goals. |
| `simp (disch := ...)` | Simplify with explicit discharge of side conditions. |
| `seal Finset.univ Finset.sum Finset.prod` | Prevent `simp` from unfolding huge finite sums/products; a performance device. |
| `attribute [local grind] ...` | Local hint set for `grind`; keeps global environment clean. |
| `set x := ... with hx` | Name an intermediate expression and keep its definitional equation. |
| `choose` / `obtain` | Destructure existence proofs from the geometric constructions. |

The code is written for **shortness**, not readability: long `calc` chains, `grw` with many
lemmas, and anonymous `obtain` are normal. The module docstring at the top is the best guide.

## 6. Trust and checking

- `src/Statements.lean` imports **only Mathlib** and defines the five propositions.
- `src/Main.lean` proves them from `New.grh`.
- `Challenge.lean` restates the five with `sorry`; `comparator.json` configures Comparator.
- `scripts/PrintAxioms.lean` prints the axiom dependencies; expected:
  `propext`, `Classical.choice`, `Quot.sound`.
- The README reports a full build (1–2 hours on 12 cores, 24 GB RAM) and a Comparator run
  (64 GB, a few hours). The development is not `sorry`-free by accident; it is checked.

## 7. Navigation tips

- Start at `src/New/Main.lean`: the comment block lists inputs, cancellations, scales and errors.
- `GUIDE.md` gives the reading order: `Main` → `Endgame` → `Data`/`Seesaw`/`Trace`, then the
  folders for A (`Curve`, `Columns`, `TwistedHecke`, `Core`, `Seesaw`), B (`Filling`, `RealPlace`,
  `DiscreteSeries`), C (`Heights`, `Rows`, `Exchange`, `Trace`, `GaloisRep`, `Forms`,
  `SiegelWeil`, `Weil`; twists: `Selmer`, `Patching`, `Lift`).
- Every file starts with `/-! ... -/`; the `This file:` sentence is a reliable one-line summary.
- If a definition looks unmotivated, search for its name in `src/New/Main.lean` or the module
  docstring of the folder; it usually appears in the "Inputs" list.

## 8. What is *not* like Mathlib

- No `O`-notation: explicit monomials and constants.
- No general theory of adelic groups imported from Mathlib: `src/Lib` builds what is needed.
- Many "known result" files are shaped by a single downstream lemma, not by general reuse.
- Performance is a first-class concern: `seal`, `maxHeartbeats`, `maxSynthPendingDepth`, and
  local `grind` attributes are part of the proof engineering.
