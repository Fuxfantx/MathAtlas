# CORE — the recall skeleton

> Read this first in every study round. Everything here should be explainable from memory.
> Details and file paths live in the linked notes.

**Study status: GRH/OAI study complete (20 / 20); P vs NP proof-technique study complete (21
cases / 42-claim audit); Lean build smoke tests pass.** All 248 OAI scope notes have a curated entry; 275 flashcards; 55
cross-repo technique cards; 5 self-tests; a 130-term rapid index; a 14-file P vs NP proof study
under `pnp/`. For the real task, read [`READY.md`](READY.md) first.

## 0. The three artifacts in one sentence each

- **`grh-compact`**: a 794-file Lean 4 development that formalizes a claimed proof of the
  Generalized Riemann Hypothesis for all Dirichlet L-functions, by Levent Alpöge's method:
  compare the covolumes of two chains of theta lifts to force a one-sided bound on weighted
  prime counts, then apply Landau's lemma to get a zero-free half-plane.
- **`openai/math/lean`**: a 188,622-file Lean library (`OAI`) accompanying 730 research
  manuscripts, with 225 catalogued top-line declarations and 248 scope notes, spanning all of
  pure mathematics, probability, complexity theory, mathematical physics, logic and geometry.
- **`pequalnp-proofs`**: a fleet of 18,610 one-file Lean 4 lemmas toward P vs NP (13,229 `L_`
  proofs, 3,723 `R_` cuts, 354 `V_` values), checked one theorem at a time; it does **not** claim
  P vs NP is settled.

## 1. GRH-compact: the proof spine

```
Parameters N₀=18480, d ≡ N₀/2−1 (mod N₀), K=Q(√−d), E=K(ζ_{N₁}), N₁=3^c 2^s N₀
        │
        ├─ Data: scales x ≪ x₁ ≪ b, thick infinite places, primes g₀,g₁, level N, twists ϑ
        │
        ├─ Columns: algebraic forms on definite U(k)          (source)
        ├─ Rows:    good forms on indefinite U(r), r=k+m−1    (target)
        ├─ m theta lifts Θ_ϑ: columns → rows; seesaw identity for the chain
        │
        ├─ Theorem A (short forms): Poincaré series have small lifts and small index
        ├─ Theorem B (enough forms): few translates nearly span the rows
        ├─ Theorem C (long forms): almost-spanning small-index families have large covolume
        │
        └─ ★ inequality:  m · (prime error) ≤ (log b)² · (f a log³ b)
                 │
                 ├─ one-sided criterion: prime error ≤ x^{β−1}  ⇒  no L(s,χ) zero for Re s>β
                 ├─ choose x₁ in a long window (polar/Laplace argument), β = 1/2 + 8ε
                 └─ GRH; RH follows from the functional equation
```

**What is genuinely new here.** Not a zero-free region of classical type. The engine is a
*theta-lift covolume comparison*: the same chain of theta lifts is bounded above (short/ enough
forms) and below (heights, product formula, twists), and the gap is exactly a weighted count of
primes that are 1 mod N₀ and non-split in K. This is an "automorphic/height" route to a
prime-counting inequality.

**The analytic conversion.** `primeError` is the error term of a weighted sum
`∑ Λ(ν)(1−(ν/d))` over a short interval. Its Mellin transform has poles at zeros of L-functions.
Landau's lemma on one-sign Dirichlet integrals turns an eventual one-sided bound
`primeError(x) ≤ x^{β−1}` into non-vanishing of `entireL χ` for `Re s > β`. A quadratic twist
removes the possible real zero. Letting β ↓ 1/2 gives GRH.

## 2. GRH-compact: the eight technique clusters

| # | Cluster | What it does in the proof | Where |
|---|---|---|---|
| 1 | **Adeles, ideles, Haar measure, reduction theory** | Makes automorphic forms, levels, quotients and covolumes measurable; Minkowski/Godement compactness; Tamagawa-type normalization. | `src/Lib/Adelic/**` |
| 2 | **Theta correspondence / Weil representation** | Builds the lifts columns→rows; Fock model, Schrödinger model, seesaw identity, Gaussian sums. | `src/Lib/Weil/**`, `src/New/Weil`, `Seesaw`, `SiegelWeil` |
| 3 | **Algebraic modular forms on definite unitary groups** | Columns are finite-dimensional, computable forms on compact U(k); Gross's theory, class sums, Hecke operators. | `src/New/Columns`, `Trace`, `TwistedHecke` |
| 4 | **Poincaré series and filling** | Produces enough rows/columns and controls their span; unfolding, Bessel kernels, sieves, second moments. | `src/New/Filling`, `RealPlace`, `DiscreteSeries` |
| 5 | **Heights, covolumes, product formula** | Converts integrality/index information into archimedean size; `HeightLe`, `𝔷(ϑ)=det(u*u)`, volume factorization over lifts. | `src/New/Heights`, `Rows`, `Exchange` |
| 6 | **Galois representations, Selmer, patching** | Attaches Galois reps to eigencuspforms, constructs twists with few congruences, bounds Selmer groups, Taylor–Wiles/Ribet. | `src/New/Selmer`, `Patching`, `Lift`, `src/Lib/GaloisRep`, `ClassField` |
| 7 | **p-adic Hodge theory and étale cohomology** | Crystalline comparison, Kisin lattices, B_dR, proper base change; supplies local input to Galois deformation arguments. | `src/Lib/PadicHodge`, `PadicComparison`, `Cohomology` |
| 8 | **Analytic number theory** | Landau's lemma, Pólya–Vinogradov, zero-free regions for quadratic twists, Stirling, prime sums, Fourier/Laplace windows. | `src/Lib/Analytic/**`, `src/New/Endgame` |

### GRH's formalization signature moves

- **`HasLogBound`**: a typeclass-style predicate `D.HasLogBound u A l` saying `A` is bounded by
  `exp(l)` on the logarithmic scale; `D.le_of_hasLogBound` compares two monomials by exponents.
  This replaces pages of "for large x" analysis with exponent arithmetic.
- **Explicit constants everywhere**: `1e6`, `1e12`, `99`, `999` are deliberate slack; no
  asymptotic O-notation in the final statements.
- **`grw` / `bound` / `grind` / `field`**: the workhorse tactic ensemble for inequalities,
  exponent manipulation and field simplification.
- **Massive `src/Lib`**: 573 files of "known" background not in Mathlib, written in the exact
  form needed by `src/New`, including etale cohomology, p-adic Hodge theory and CFT.

## 3. OpenAI/math/lean: the shape

- 30 discipline directories; largest: `Analysis` (29,354 files), `NumberTheory` (29,312),
  `AlgebraicGeometry` (24,361), `Combinatorics` (16,640), `Computability` (16,253),
  `Geometry` (14,597), `Probability` (12,965).
- `lean/formalization.yaml` → 225 `main_results` entries: `declaration`, `file`,
  `comparator_config`.
- `lean/docs/NNN.md` → 248 scope notes, each with paper links, a "Scope" section, and comparator
  table. These are the best one-stop summaries of what was formalized.
- `lean/ComparatorChallenges/` → independent restatements (with `sorry`) checked by Comparator.
- The library is one Lake package; `lean/OAI.lean` is the umbrella import file (928 imports,
  24 of 30 disciplines).
- **Versions/trust**: Lean `v4.34.1`; Mathlib pinned `d13f23b…`; 35 external `require`s with
  Lean-4.34.1 compatibility patches. `formalization.yaml` says `automation: agent`,
  `review.status: unchecked`, `scope: "Partial progress."`

## 3.5 GRH-compact versions

- Lean `v4.35.0`; Mathlib pinned `56a0058…`; `maxHeartbeats = 4000000`, `--tstack=400000`.
- `src/Statements.lean` imports only Mathlib; the five theorems depend only on `propext`,
  `Classical.choice`, `Quot.sound` (per README / `scripts/PrintAxioms.lean`).

### OpenAI's recurring proof-technology families (first pass)

| Family | Typical objects | Typical move |
|---|---|---|
| **Extremal combinatorics** | graphs, hypergraphs, set systems, Ramsey numbers | construction + flag algebra / container / entropy / dependent random choice |
| **Additive combinatorics & number theory** | primes, L-functions, exponential sums, progressions | sieve, circle method, incidence estimates, zero-free regions |
| **Algebraic geometry** | moduli, abelian varieties, Hodge classes, MMP, stacks | deformation, vanishing theorems, cycle class maps, comparison theorems |
| **Analysis & PDE** | harmonic functions, spectral problems, fluid equations, geometric measure | a priori estimates, compactness, monotonicity, blow-up analysis |
| **Probability** | Markov chains, percolation, spin glasses, SLE | coupling, spectral gap, entropy, concentration, RG/duality |
| **Complexity & computability** | circuits, proof systems, automata, games | diagonalization, reductions, algebraization, Rounding/PPAD |
| **Representation theory** | symmetric groups, unitary groups, Hecke algebras | character theory, Schur–Weyl, branching, Kazhdan–Lusztig |
| **Logic & set theory** | forcing, models, choice principles | symmetric models, absoluteness, compactness |
| **Geometry & topology** | manifolds, groups, CAT(0), foliations | curvature comparison, filling, group actions, surgery |
| **Mathematical physics** | spin systems, Coulomb/Gaussian, QFT, Boltzmann | rigorous statistical mechanics, spectral analysis, a priori bounds |

## 4. Cross-repo recognition cues

- **Theta lift** → a correspondence between automorphic forms on two groups in a dual pair,
  realized by integrating against a theta kernel; GRH uses a *chain* of them.
- **Seesaw identity** → an identity relating theta lifts through a tower of dual pairs; the
  computational heart of GRH's comparison.
- **Covolume / height** → archimedean size of a lattice or adelic quotient; GRH turns integrality
  into volume bounds and then into prime counts.
- **Landau's lemma** → if a Dirichlet integral with non-negative coefficients is bounded by
  `x^β`, its abscissa of convergence is ≤ β; used to convert prime-error bounds to zero-free
  half-planes.
- **HasLogBound** → GRH's lightweight asymptotic calculus; recognize it whenever a proof says
  "for large x, this monomial dominates that one".
- **Comparator** → independent Lean restatement of a theorem with `sorry`, checked against the
  real proof; the trust boundary in both repos.

## 5. P vs NP fleet (`pequalnp-proofs`)

- **What it is**: 18,610 Lean files (~20.55M lines) of one-file checked lemmas toward P vs NP;
  it explicitly does **not** claim P vs NP is settled.
- **Files**: `L_` proof, `R_` reduction/cut `T1→…→Tk→S`, `V_` value step; `Outside/` has 13,229
  L, 3,723 R, 354 V.
- **Checker**: one theorem per file, no `sorry`, no `native_decide`, only the three standard
  axioms; statement read against `PEqualNP.Defs`; pinned Lean 4.36.0 / Mathlib.
- **Circuit models**: root `Circuit` (gates, wires, size), `Monotone2`, `AndCountCircuit`
  (AND-count normal form), `TopForm.IsAO2`, `ReadTwo` trees.
- **Core lower-bound techniques**: Shannon counting; gate elimination on graph edge functions
  (exact `|E|+τ−1` on trees/cycles/long threads); cover/star circuits; edge ownership + matching;
  fooling-set/AND-pattern injection; finite `decide +kernel` verification; symmetry/orbit
  reduction; LRAT/CNF encodings.
- **Other routes**: AC0/parity via polynomial approximation and the switching lemma
  (`CoreSem.switchingSem` → `Library/L034`); threshold/sign-rank/discriminator;
  resolution/Haken, Res(⊕) rank, polynomial calculus degree→size, expanders; Tseitin/rectangle/
  triangle dags, cutting planes, SoS wall; GCT subspace method/riffle rank; BGS oracles, natural
  proofs, algebrization; MCSP/LGP/minimum complex.
- **Status caution**: many `Outside` files are cuts or conditional; a checked lemma is not a
  checked route. The switching lemma is **closed** via `CoreSem.switchingSem` →
  `Chain.stmt034_of_switching` → `Library/L034`; stale headers still say “CONJECTURE”. The
  approximation route (`L007`) is a separate checked parity/AC0 proof.

## 6. Precision anchors (easy to get slightly wrong)

- Thorp shuffle: paper `1600d`; Lean explicit `16040400d`; both are `Θ(d)`.
- ETH counting: Lean `2^{O(n(log log n)²/√log n)}`; paper `2^{n/(log n)^{1/2+o(1)}}`.
- Nonamenable percolation: `p_c < p_{2→2} ≤ p_u` (not `p_c < p_u` alone).
- Mahler: symmetric `4^n/n!` (Hanner); general `(n+1)^{n+1}/(n!)^2` (simplices).
- FFT: `Ω(n√log n)` lower, `O_ε(n(log n)^{1/2+ε})` upper.
- k-server: `O(log²(k+1))`.
- Complete Crouzeix: constant `2`, sharp.
- Yau nodal: `C√λ` on surfaces; fails in dims 3–4; dim 5 faster than `λ^{1/2+ε₀}`.
- MUB dimension 6: Lean proves ≤5, paper claims 3.
- Cayley/Hanner: “Hanner polytopes” for symmetric Mahler equality, not parallelotopes alone.
