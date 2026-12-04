# Readiness brief

Status: **GRH/OAI study complete (20 / 20 rounds); P vs NP proof study complete (21 cases /
42-claim audit); Lean build smoke tests pass.**

- **Fleet playbook**: `fleet-playbook.md` records Desk/lease/reduction mechanics, guard traps, star-cover one-gate traps, and the synthesis tools (C++ partial-cover optimizer, bit-parallel local search, Z3 CEGAR) developed while working the pequalnp.com steps.


- **GRH-compact**: architecture, `src/New` module map, `src/Lib` area map, and Lean idioms are
  documented.
- **OpenAI/math/lean**: all **248 / 248** `docs/NNN.md` scope notes have a curated technique
  entry; 275 flashcards; 5 self-tests; a 130-term rapid index.
- **P vs NP fleet**: 18,610 Lean files, ~20.55M lines; `pnp/` has an overview, a 38-technique
  taxonomy, a route map, 21 case studies, a glossary, and a quantitative Outside index.
- 55 cross-repo technique cards in total (GRH/OAI + six new P vs NP cards).
- At the audit checkpoint, the structural checks passed: 225 main-result paths, 464 comparator
  links, UTF-8/links, the GRH declaration spine, and the P vs NP count/path audit (`AUDIT.md` §9).
- The atlas is a **recognition and navigation** tool, not an independent proof check.

## The three artifacts in one paragraph each

**`grh-compact`** is a 794-file Lean 4 development claiming GRH for all Dirichlet L-functions.
Its proof is not a classical zero-free region: it compares the covolumes of two chains of theta
lifts (definite columns vs. indefinite rows), proves Theorems A (short forms), B (enough forms),
C (long forms), assembles the ★ inequality `m·primeError ≤ (log b)²·f a log³ b`, converts a
one-sided prime bound into a zero-free half-plane via Landau's lemma, and deduces GRH. The
supporting `src/Lib` is a tour of adeles, class field theory, Galois representations, p-adic
Hodge theory, étale cohomology, Shimura varieties, and theta correspondence.

**`openai/math/lean`** is a single 188,622-file Lean library accompanying 730 research
manuscripts, with 225 catalogued main declarations and 248 scope notes spanning analysis,
number theory, algebraic geometry, combinatorics, complexity, probability, geometry, logic,
mathematical physics, and operator algebras. It is heterogeneous, built from 35 external
dependencies, marked `review.status: unchecked` and `automation: agent`, and often formalizes a
supporting estimate rather than the headline theorem.

**`pequalnp-proofs`** is a fleet of 18,610 one-file Lean 4 lemmas toward P vs NP: 13,229 `L_`
proofs, 3,723 `R_` cuts, 354 `V_` value steps. A checker accepts one exact statement per file
(no `sorry`, no `native_decide`, only the three standard axioms), but a checked lemma is not a
checked route and the repository explicitly does not claim P vs NP. The atlas covers the circuit
lower-bound machinery (gate elimination, cover/star circuits, AndCount normalization, finite
orbit certificates), proof complexity (resolution/Res(⊕)/PC/degree-to-size), GCT (subspace/
Hessian/Bézout), barriers, and meta-complexity (MCSP/LGP/minimum complex).

## If the real task is…

| Task type | Start here |
|---|---|
| Prove/formalize something GRH-adjacent | `grh/00-architecture.md` → `grh/01-new-proof.md` → `grh/03-formalization-notes.md`; then the relevant `src/New` folder. |
| Reuse theta/automorphic machinery | `techniques/index.md` T1/T2, `grh/02-lib-map.md` (`Weil`, `SiegelWeil`, `Adelic`), and OAI `RepresentationTheory/Theta`. |
| Audit or extend an OAI result | `formalization.yaml` entry → `file` → `ComparatorChallenges/*.lean` → `docs/NNN.md`; use `oai/03-lean-map.md` for build targets. |
| Explain/survey a field | `oai/01-catalog.md` for the index, `oai/02-techniques.md` for curated entries + synthesis. |
| Build/reuse Lean code | `oai/03-lean-map.md` (packages, deps, build strategy), `grh/03-formalization-notes.md` (tactics/abstractions). |
| Find a technique by name | `techniques/index.md` (55 cards) or the method-tag lists at the end of each batch in `oai/02-techniques.md`. |
| Work a P vs NP step | `pnp/00-overview.md` → `pnp/03-route-map.md` → `pnp/01-proof-techniques.md` → `pnp/02-lean-engineering.md`; Desk mechanics are in `fleet-playbook.md`. |

## Thirty facts worth having loaded

1. GRH spine: A/B/C → ★ inequality → one-sided prime bound → Landau → GRH.
2. Seesaw identity: definite theta chain of a column = constant × indefinite chain of its
   Poincaré series.
3. `HasLogBound` replaces asymptotic bookkeeping with exponent arithmetic.
4. `HeightLe` is a predicate over `ℓ`-adic embeddings; heights add; product formula gives
   non-negativity.
5. Theorem A = small integral columns + index; B = few translates nearly span; C = large
   covolume lower bound.
6. The window lemma chooses `x₁` to avoid PNT in progressions.
7. `OAI.lean` has 928 imports covering 24/30 disciplines; the library has 28 targets.
8. OAI uses Lean 4.34.1, Mathlib `d13f23b…`, 35 external deps, compatibility patches.
9. `formalization.yaml`: `review.status: unchecked`, `automation: agent`, `scope: partial`.
10. Comparator files independently restate theorems with `sorry`.
11. Mahler: `4^n/n!` (Hanner), `(n+1)^{n+1}/(n!)^2` (simplices).
12. Triangular lattice is universally optimal; Gaussian Fourier minorants certify it.
13. Covering density is `Θ(n log n)`.
14. Edit-distance `ℓ₁` distortion is `exp(Θ(√(log d log log d)))`.
15. UGC: 3SAT → unique games with `1−ε` vs `δ`, translations over `F₂^s`.
16. `ω=9/4`; permanent border determinantal complexity is `Ω(m³)`.
17. `L=RL=BPL`; parity ∉ QAC⁰; ETH is false.
18. Free group factors are all isomorphic; Kadison similarity holds; quasitraces can be
    nonadditive.
19. Thorp shuffle mixes in `Θ(log N)`; `SLE` has the explicit Hausdorff gauge
    `r^d(log log(1/r))^{(2-d)/2}`.
20. Strongly polynomial LP exists; the polynomial Hirsch conjecture is false.
21. P vs NP cost measures: `Monotone2` (AND/OR ≤2, constants/copies), `TopForm.IsAO2` (exactly
    2, no constants), `AndCountCircuit` (AND count; OR free), `Strict` (distinct wires).
22. Exact graph-function size on forests/cycles/long threads is `|E| + τ(G) − 1`, NOT gates
    included; paths `n+⌊n/2⌋−2`, cycles `n+⌈n/2⌉−1`.
23. Cover circuit: `OR_{c∈C}(x_c ∧ OR_{v∈N(c)}x_v)`, size `|E|+|C|−1`, star profile.
24. Edge ownership + a perfect matching gives `ν ≤ nAnd`; `L_meta_1599` proves every edge owned.
25. The 42-input projective-plane template: `Convert` → `normalizeSingleton` → finite `Plane`
    by graph orbits + `decide +kernel`; 19/20 and 21 AND gates remain open.
26. The switching lemma is closed: `CoreSem.switchingSem` → `Chain.stmt034_of_switching` →
    `Library/L034`; headers still say “CONJECTURE” (stale).
27. Proof complexity has a semantic-weakening fault line: `L004Refutation` gives polynomial
    Res(lin)/ℤ refutations under semantic weakening; lower bounds must name the weakening rule.
28. GCT here has **no** occurrence/multiplicity obstruction; it is subspace/Hessian/adjugate/
    Bézout. `Gct/L056`/`L074` are unconditional and stronger than the docstring's LMR bound.
29. Natural-proofs vacuity in `L093` is a MOD-2 gate artifact, not Razborov–Rudich; the real
    barrier content is the fan-in-two `L086`/`L087`.
30. The fleet checks one lemma per file; a checked lemma is not a checked route, and the repo
    does not claim P vs NP.

## Caveats to carry into the real task

- The GRH repository is a **claimed** proof of an open problem; Lean acceptance and the reported
  Comparator run are evidence about the formal artifact, not a peer review of the mathematics.
- OAI’s catalog is explicitly **unchecked**; many Lean artifacts formalize a supporting lemma,
  not the paper’s headline. Check the `Scope` paragraph first.
- Exact counts and paths are pinned in `sources.md`; if the task uses a newer commit, re-check
  `formalization.yaml` and `docs/`.
- The atlas summarizes; for any load-bearing claim, open the cited Lean file/declaration.
- The cleanup removed `lean/.lake` and `.pnp/`. On 2026-11-28 the proxy recovered,
  `tools/pnp.sh setup` restored Mathlib's cache, and `lake build PEqualNP.MetaComplexity.L112`,
  `PEqualNP.Library.L034`, `PEqualNP.ProofComplexity.L009`, and
  `PEqualNP.Library.L115`/`PEqualNP.Gct.L064` completed successfully. The old `.pnp`
  synthesis/LRAT helpers are still gone; rebuild them only if a Desk step needs them.

## File map

```
README.md                     how the atlas is organized
AUDIT.md                      path/count/declaration audit
CORE.md                       dense recall skeleton (read first)
progress.md                   round log / coverage
sources.md                    commits, paths, conventions
grh/00-architecture.md        GRH proof end to end
grh/01-new-proof.md           src/New module map
grh/02-lib-map.md             src/Lib area map
grh/03-formalization-notes.md Lean idioms, HasLogBound, HeightLe
grh/04-reuse-guide.md         what to reach for in GRH
oai/00-overview.md            repository shape
oai/01-catalog.md             all 248 scope notes, indexed
oai/02-techniques.md          248 curated entries + syntheses
oai/03-lean-map.md            library/build/navigation
oai/04-reuse-guide.md         what to reach for in OAI
pnp/00-overview.md            P vs NP fleet architecture/checker
pnp/01-proof-techniques.md    circuit/proof-complexity/GCT techniques
pnp/02-lean-engineering.md    AndCount/ReadTwo, reflection, normalization
pnp/03-route-map.md           route/directory map
pnp/04-case-studies.md        21 worked proof case studies
pnp/05-glossary.md            P vs NP terms
pnp/06-outside-index.md       quantitative Outside index
pnp/07-status-and-gaps.md     checked vs conditional vs plan
pnp/08-proof-systems.md       proof-system table and caveats
pnp/09-proof-families.md      family-by-family status index
pnp/10-claim-audit.md         42 claims with source/line evidence
fleet-playbook.md             Desk/lease/reduction mechanics
techniques/index.md           55 cross-repo technique cards
recall/rapid-index.md         one-line recognition index
recall/pnp-rapid-index.md     55 P vs NP recognition cues
recall/flashcards.md         275 Q/A cards
recall/self-test-1..5.md     retrieval tests
```
