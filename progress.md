# Progress log — 20-round study goal

Goal: recognize and remember the mathematical technology in `grh-compact` and
`openai/math/lean`, and leave durable notes for the real task. Priority is breadth of
recognition + recall over re-proving.

## Round plan (adaptive)

| Round | Focus | Output |
|---:|---|---|
| 1 | Recon, scaffold, GRH end-to-end architecture, OAI shape | `README`, `CORE`, `grh/00`, `oai/00`, catalog index |
| 2 | GRH `src/New` module-by-module: data, columns, rows, seesaw, filling | `grh/01-new-proof.md` |
| 3 | GRH `src/Lib` part 1: adeles, reduction, class field theory, cohomology | `grh/02-lib-map.md` §1–3 |
| 4 | GRH `src/Lib` part 2: Shimura, Galois reps, p-adic Hodge, GLn/DiscreteSeries | `grh/02-lib-map.md` §4–7 |
| 5 | GRH `src/Lib` part 3: Weil/SiegelWeil, CM, cyclotomic, analytic; idioms | finish `grh/02`, `grh/03` |
| 6 | OAI catalog 003–040 | `oai/02-techniques.md` batch 1 |
| 7 | OAI catalog 041–080 | batch 2 |
| 8 | OAI catalog 081–120 | batch 3 |
| 9 | OAI catalog 121–160 | batch 4 |
| 10 | OAI catalog 161–200 | batch 5 |
| 11 | OAI catalog 201–240 | batch 6 |
| 12 | OAI catalog 241–248 + synthesis by discipline (start) | `oai/02` synthesis |
| 13 | Synthesis by discipline (finish) + Lean organization | `oai/03-lean-map.md` |
| 14 | Cross-repo technique cards | `techniques/index.md` |
| 15 | Flashcards 1–80 | `recall/flashcards.md` |
| 16 | Flashcards 81–160 + first self-test | `recall/` |
| 17 | Deep dives: theta/Heights/Landau/HasLogBound + 2–3 OAI source files | notes |
| 18 | Gap-fill: weakest areas, verify file paths and theorem names | corrections |
| 19 | Closed-book recall test; fix CORE | `recall/self-test-1.md` |
| 20 | Final consolidation + readiness report for the real task | `READY.md` |

## Round 1 — 2026-11-26

### Done

- Cloned `grh-lean` (794 `.lean`, 112,827 physical lines; `src/Lib` 573, `src/New` 219).
- Partial-cloned `openai/math`; checked out `lean/docs` (248 notes) and
  `lean/ComparatorChallenges` (851 files).
- Parsed:
  - 248 `docs/NNN.md`: title, papers, scope, comparator rows.
  - `formalization.yaml`: 225 main declarations, 186 sources.
  - full Lean tree: 188,622 files, 30 disciplines, per-project file counts.
- Read GRH `README`, `GUIDE`, `Challenge`, `Statements`, `New/Main`, key endgame files,
  `Data/AdmissibleData`, `Seesaw/SeesawTheorem`, `Seesaw/IndexTypes`,
  `Trace/GoodIdempotent`, `Rows/RowVolume`.
- Extracted module docstrings for all GRH files (`grh-docstrings.txt`).
- Wrote:
  - `README.md`, `CORE.md`, `progress.md`, `sources.md`
  - `grh/00-architecture.md`
  - `oai/00-overview.md`
  - `oai/01-catalog.md` (initial auto-index of all 248 docs)

### Key facts fixed in memory

- GRH is a **claimed** proof; architecture is theta-lift covolume comparison + Landau lemma,
  not a classical zero-free region.
- Three theorems A/B/C → `star_inequality` → one-sided prime bound → GRH.
- OAI: 188,622 Lean files, 30 disciplines, 225 main declarations, 248 docs, 851 comparator
  files. The `docs` "Scope" sections are the best recognition source.

### Open questions / next

- Fill in exact roles of `src/New/{Columns,Rows,Filling,Exchange,Selmer}` and how they feed A/B/C.
- Build `src/Lib` area map with representative theorem names.
- Curate OAI catalog in thematic batches; auto-gists are a starting point, not final.
- Check whether `HasLogBound` is a typeclass or structure and document its API precisely.

## Round 2 — 2026-11-26

### Done

- Read `New/Columns/ColumnDefs`, `New/Filling/FillingTheorem`, `New/Exchange/ExchangeTheorem`,
  `New/Rows/LiftVolumeHeight`; extracted "This file" roles for all 219 `src/New` files.
- Wrote `grh/01-new-proof.md`: dependency flow; `Data`, `Curve`, `Columns`, `Seesaw`, `Filling`,
  `Exchange`, `Rows`, `Heights`, `Trace`, `TwistedHecke`, `DiscreteSeries`/`RealPlace`,
  `SiegelWeil`, `Selmer`/`Patching`/`Lift`, `Endgame`; concrete proofs of A/B/C; ★ assembly.
- Wrote `grh/02-lib-map.md`: 16 `src/Lib` areas with file counts, contents, representative
  theorems, why GRH needs them, and ten anchors to memorize.
- Verified `HasLogBound` is a **class** (`Data/Magnitudes.lean:18`), with `HasLogUpper` /
  `HasLogLower` abbreviations and `out : ite u (|F| ≤ exp l) (exp l ≤ F)`.

### Key facts fixed in memory

- Theorem A = small integral columns + index; Theorem B = few translates almost span; Theorem C
  = almost-spanning small-index family has large covolume.
- Seesaw identity: definite chain of lifts of a column = nonzero constant × indefinite chain of
  lifts of its Poincaré series.
- Filling theorem is the engine of B: translates cannot be confined to a proper subspace.
- C is height bookkeeping: `(𝔷θ/𝔷1)² · (𝔷1²/𝔷θ²)=1`, heights add, product formula ≥ 0.
- `HasLogBound` is a typeclass over `Data`, indexed by a `Bool` (upper/lower) and an exponent.

### Next (Round 3)

- Expand `grh/02-lib-map.md` §Adelic/ClassField/Cohomology with exact theorem names and
  statements; trace which `Lib` files are imported by `Endgame` and `Selmer`.
- Start `grh/03-formalization-notes.md` with `HasLogBound` API, `grw`/`bound` idioms,
  `HeightLe`, and the `Data` record style.
- Begin OAI catalog batch 003–040 if time permits.

## Round 3 — 2026-11-26

### Done

- Parsed `openai/math/CONTENTS.md` into 375 family records (description + paper abstracts);
  saved as `.scratch/grh-study/oai-contents.json`. This gives method context that the Lean
  scope notes often omit.
- Curated OAI batch 1 (`003–020`, 10 notes): quasi-RH, Catalan, two-point Chowla/Elliott,
  Deligne–Drinfeld, Bogomolov–Pop, joint Dickman, Ostmann, torus packets, π exponent, power-free
  polynomial values.
- Wrote `oai/02-techniques.md`: method taxonomy v0 + 10 entries + batch synthesis.
- Wrote `recall/flashcards.md`: 37 cards (G1–G22, O1–O15) over the GRH architecture, Lib map,
  OAI shape and batch 1.

### Key facts fixed in memory

- 003: `Re s > 7/8` uniform zero-free; 11/12 alternate; Siegel-zero gap `c/log q`.
- 007: ordinary two-point Chowla + Elliott; uniform nonpretentiousness is the technical lever.
- 009: reconstruction up to Frobenius and ℓ-adic unit scaling.
- 012: joint Dickman law in *ordinary natural density*; ordering density 1/2.
- 015: torus packets, no escape of mass, degrees 5/4/6.
- 020: number-field factorization + determinant estimates + adaptive auxiliary primes.

### Next (Round 4)

- OAI batch 2: `021–040` (Jacobsthal, Patterson cubic Gauss sums, totients, Egyptian fractions,
  prime gaps, Hodge conjecture for CM abelian varieties, Iitaka, Nagata/Seshadri, etc.).
- Add `techniques/index.md` cards for theta lift, seesaw, HasLogBound, Landau lemma.
- Expand `grh/03-formalization-notes.md` with the `HasLogBound` API and `HeightLe`.

## Goal round 1/20 — 2026-11-26

### Done

- OAI batch 2 (`021–040`, 10 notes): Jacobsthal, Patterson cubic Gauss sums, totient
  asymptotics, Egyptian fractions, large prime gaps, character-variety integral density,
  Gaussian moat, CM Hodge conjecture, Iitaka subadditivity, Nagata/Seshadri. Added 10 entries
  and a batch synthesis to `oai/02-techniques.md`.
- Added O16–O25 to `recall/flashcards.md`.
- Wrote `grh/03-formalization-notes.md`: project config, `Parameters`/`Data` pattern,
  `HasLogBound` API, `HeightLe` predicate, tactic idioms (`grw`, `bound`, `grind`, `field`,
  `seal`), trust/checking, navigation tips.
- Wrote `techniques/index.md`: 20 cross-repo technique cards (theta correspondence, seesaw,
  covolume/height, Poincaré series, Landau, adelic measure, Galois reps, Selmer/Ribet/Taylor–
  Wiles, p-adic Hodge/Kisin, étale cohomology, Chebotarev/CFT, sieve, pretentiousness, mixing,
  concentration, minimal counterexample, forcing, PDE compactness, MMP/positivity, Hodge theory).

### Verified

- `HeightLe` is a `def` (not a structure) with an existential over a clearing factor `H`,
  archimedean exponent `α`, and per-prime exponents `e_l`; additivity and `HeightLe.nonneg` are
  as described.
- `lakefile.toml` pins Mathlib `56a0058…`, sets `maxHeartbeats = 4000000`, `--tstack=400000`.
- All new files are under `MathAtlas/`; no source repo files modified.

### Next

- OAI batch 3 (`041–060`): algebraic geometry (Griffiths positivity, tangent splittings,
  semialgebraic covers), analysis (Koebe, Brennan, Falconer, Fourier convergence), etc.
- Add `oai/03-lean-map.md` (library organization, `Main`/`All` conventions, build strategy).
- Add a "how to use this atlas for the real task" section to `CORE.md` once more batches are in.

## Goal round 2/20 — 2026-11-26

### Done

- OAI batch 3 (`041–070`, 6 notes): affine cancellation (047), stable-coordinate counterexample
  (049), Griffiths positivity (050), tangent splittings (052), semialgebraic bounded domains
  (058), bounded klt complements (066). Added 6 entries + synthesis to `oai/02-techniques.md`.
- Added O26–O31 to `recall/flashcards.md`.
- Wrote `oai/03-lean-map.md`: package layout, Lean 4.34.1 / Mathlib pin, 35 external deps +
  compatibility patches, 28 library targets, `Main`/`All`/`Final` conventions, catalog→file
  navigation, trust metadata (`review.status: unchecked`, `automation: agent`), build strategy.
- Updated `CORE.md` with version/trust facts for both repositories.

### Key facts fixed in memory

- OAI is Lean **4.34.1**, Mathlib `d13f23b…`, 35 external deps, compatibility patches; 28
  `lean_lib` targets; `OAI.lean` has 928 imports covering 24/30 disciplines.
- `formalization.yaml` explicitly says `review.status: unchecked`, `automation: agent`,
  `scope: "Partial progress."` — the archive does not claim human review.
- 066 is a strong example of Lean scope being only a supporting lemma (chart-retraction
  compactness), not the paper's bounded-complement theorem.
- 052: integrable tangent splitting → product universal cover; rational connectedness gives
  automatic integrability.
- 049: stable coordinate counterexample uses LNDs and all fibers `A³`.

### Also done in this round: batch 4a

- OAI `071–085` (11 notes): Koebe circle domain, Brennan, Falconer, `L log L` Fourier
  convergence, ultraflat Littlewood polynomials, wave local smoothing, Riesz/rectifiability,
  triangular Hilbert, Lipschitz-direction Hilbert, Erdős similarity, centered disk maximal
  function. Added 11 entries + synthesis to `oai/02-techniques.md`.
- Added O32–O42 to `recall/flashcards.md`.
- Coverage so far: **37 / 248** scope notes have a curated technique entry.

### Next

- OAI batch 4b (`087–100`): Mahler, projection bodies, `L₁` embeddings, lattice energies,
  Brunn–Minkowski, covering density, dimension reduction, hyperbolicity cones, Gaussian
  propeller, Steinitz, edit-distance distortion, cylinder coverings.
- Consider adding a small `recall/self-test-1.md` after ~60 docs.
- Start cross-linking OAI technique tags to `techniques/index.md` cards.

## Goal round 3/20 — 2026-11-26

### Done

- OAI batch 4b (`087–100`, 13 notes): Mahler conjectures, Petty projection inequality,
  `L₁` embeddings of planar/bounded-treewidth graphs, triangular-lattice optimality,
  log/Lp Brunn–Minkowski, covering density `Θ(n log n)`, subpolynomial `L_p` dimension reduction,
  non-spectrahedral hyperbolicity cones, Gaussian propeller, Euclidean Steinitz–Bergström,
  compact doubling counterexamples, edit-distance distortion, tetrahedron cylinder cover.
  Added 13 entries + synthesis to `oai/02-techniques.md`.
- Added O43–O55 to `recall/flashcards.md`.
- Added `recall/self-test-1.md` (12 questions + answer key) at the 50-doc mark.
- Coverage: **50 / 248** scope notes now have a curated technique entry; 77 flashcards.

### Key facts fixed in memory

- Mahler symmetric constant `4^n/n!`, equality Hanner; general constant `(n+1)^{n+1}/(n!)^2`,
  equality simplices.
- Petty projection inequality proved for `n≥4`; Brannen's simplex maximum fails at `n=20`
  (two 10-simplices).
- Triangular lattice universally optimal for completely monotone potentials; Gaussian Fourier
  minorants are the certificate.
- Covering density `Θ(n log n)`; `L_p` dimension reduction `n^{o(1)}` for `D>1`, `Θ(n²)` for
  exact.
- Edit-distance `ℓ₁` distortion `exp(Θ(√(log d log log d)))`.

### Next

- OAI `102–120`: Unique Games, L=RL=BPL, mean-payoff/parity games, 2-to-1 games, coloring
  3-colorable graphs, matrix multiplication, permanent lower bound, integer multiplication,
  k-server, matroid prophet, depth-three circuits, perfect matchings, polymatroid bases,
  contingency tables, noncommutative identity testing, sparsest cut, bin packing,
  Courtade–Kumar.
- Add a `recall/self-test-1.md` at the 60-doc mark.
- Add cross-repo cards for convex geometry and metric embeddings.

## Goal round 4/20 — 2026-11-26

### Done

- OAI batch 5 (`102–119`, 18 notes): Unique Games, `L=RL=BPL`, mean-payoff/stochastic/parity
  games, perfect-completeness 2-to-1 games, 3-colorable graph hardness, matrix multiplication
  exponent, cubic permanent lower bound, integer multiplication below `n log n`, randomized
  k-server, one-sample matroid prophet, depth-three circuit lower bound, FPRAS for perfect
  matchings, polymatroid bases, contingency tables, noncommutative identity testing, uniform
  sparsest cut, bin packing gaps, Courtade–Kumar/Hellinger.
- Added 18 entries + synthesis to `oai/02-techniques.md`.
- Added O56–O73 to `recall/flashcards.md` (95 cards total).
- Added T21–T24 cross-repo cards (PCP/UGC, algebraic complexity, FPRAS/MCMC, online algorithms).
- Coverage: **68 / 248** scope notes with curated entries.

### Verified

- Technique entries: 68; flashcard count: 95; cross-repo cards: 24.
- Key anchors: UGC reduction form, `L=RL=BPL`, `ω=9/4`, `Ω(m³)` permanent, `n(log n)^{1/2+o(1)}`
  integer multiplication, `O(log² k)` k-server, `2^{ω(√n)}` depth-three lower bound, FPRAS for
  matchings/polymatroids/contingency tables, `√log n` sparsest-cut gap, Courtade–Kumar.

### Next

- OAI `121–140`: edit distance, trace reconstruction, scheduling, k-median, semidefinite
  complexity, sensitivity, superstring, automata, Fourier transforms, graph switches,
  sensitivity/block sensitivity, Weisfeiler–Leman, star height, matrix multiplication circuits,
  one-tape simulation, log-concave sampling, Gaussian regression.
- Add a second self-test after ~80 docs.
- Add T25–T28: convex geometry, metric embeddings, hardness of approximation, information
  theory.

## Goal round 5/20 — 2026-11-26

### Done

- OAI batch 6 (`121–140`, 17 notes): edit-distance approximation, trace reconstruction,
  3-machine scheduling, metric k-median, matching-polytope PSD rank, PTF sensitivity, shortest
  common superstring, two-way automata, exact Fourier gate complexity, switch-chain mixing,
  sensitivity/block-sensitivity separation, Weisfeiler–Leman complexity, generalized star height,
  depth-five IMM, one-tape simulation, log-concave sampling, Gaussian memory-sample bounds.
- Added 17 entries + synthesis to `oai/02-techniques.md`.
- Added O74–O90 to `recall/flashcards.md` (112 cards total).
- Added T25 (convex geometry/volume inequalities) and T26 (metric embeddings) cross-repo cards;
  26 total.
- Coverage: **85 / 248** scope notes with curated entries.

### Verified

- 85 technique entries, 112 flashcards, 26 cross-repo cards.
- Scope caveats recorded: 126 only `n^C` (not exponential); 134 star height 3 (paper 13);
  140 only the stated memory regime; 104 Lean has a counterexample + randomized zero-threshold
  algorithm.

### Next

- OAI `143–160`: Hilbert 16th, Banach spectrum, Rokhlin mixing, standard map, self-similar
  measures, mass-action systems, triangular billiards, entropy conjecture, periodic tiling,
  Borsuk, Colin de Verdière, 5-coloring plane, Szemerédi bounds, van der Waerden, Sidorenko,
  Ryser.
- Add `recall/self-test-2.md` at ~100 docs.
- Add T27–T30: hardness of approximation, information theory, convex geometry applications,
  probabilistic method.

## Goal round 6/20 — 2026-11-26

### Done

- OAI batch 7 (`143–160`, 15 notes): Hilbert 16/quintic Liénard, Banach simple Lebesgue
  spectrum, Rokhlin multiple mixing, standard-map positive entropy, self-similar entropy-rate
  dimension formula, mass-action permanence, triangular billiards, `C¹` entropy counterexample,
  zero-entropy smooth-model counterexample, periodic tiling in `Z³`, Borsuk in dimension 9,
  Hadwiger/list-Hadwiger, plane not 5-colorable, Erdős reciprocal sums, van der Waerden numbers.
- Added 15 entries + synthesis to `oai/02-techniques.md`.
- Added O91–O105 to `recall/flashcards.md` (127 cards total).
- Added T27 (smooth ergodic theory) and T28 (extremal combinatorics) cross-repo cards; 28 total.
- Added `recall/self-test-2.md` (15 questions + answer key) at the 100-doc milestone.
- Coverage: **100 / 248** scope notes with curated entries (40%).

### Verified

- 100 technique entries, 127 flashcards, 28 cross-repo cards.
- Scope caveats: 143 only quintic Liénard; 152 finite entropy only; 159 reciprocal-sum
  consequence only; 157 fractional/Colin de Verdière outside Lean.

### Next

- OAI `161–180`: Sidorenko/Ryser counterexamples, Harary–Hill crossing numbers, planar distinct
  distances, Kazhdan–Lusztig, Shareshian–Wachs, off-diagonal Ramsey, Euclidean Ramsey,
  Seymour second-neighborhood, thin spanning trees, expectation thresholds, Kahn–Kalai,
  coboundary expanders, circulant Hadamard, Barnette, Erdős–Gallai, power savings, halving lines,
  correspondence coloring, infinite matroid, influence/thresholds.
- Write `recall/self-test-2.md` now that 100 docs are covered.
- Add T29–T32: Ramsey/extremal, matroids, graph minors, probabilistic method.

## Goal round 7/20 — 2026-11-26

### Done

- OAI batch 8 (`161–180`, 15 notes): Sidorenko counterexample, Ryser covering counterexample,
  Harary–Hill/Zarankiewicz crossing numbers, planar distinct/unit distances, combinatorial
  invariance of Kazhdan–Lusztig polynomials, Shareshian–Wachs elementary positivity,
  off-diagonal Ramsey exponents, Euclidean Ramsey classification, Seymour second-neighborhood,
  strong thin spanning trees, Talagrand expectation thresholds, second Kahn–Kalai, bounded-degree
  coboundary expanders, circulant Hadamard/Barker, Barnette Hamiltonian cycles.
- Added 15 entries + synthesis to `oai/02-techniques.md`.
- Added O106–O120 to `recall/flashcards.md` (142 cards total).
- Added T29 (probabilistic method/random thresholds) and T30 (graph structure/topological graph
  theory) cross-repo cards; 30 total.
- Coverage: **115 / 248** scope notes with curated entries.

### Verified

- 115 technique entries, 142 flashcards, 30 cross-repo cards.
- Scope caveats: 161 forcing consequence outside Lean; 167 separate unit-distance power-saving
  theorem not included; 172 Lean covers the classification/sufficient conditions, not every
  paper corollary.

### Next

- OAI `182–200`: power savings for polynomial differences, planar halving lines, correspondence
  coloring, infinite matroid intersection, sharp thresholds, Snaky, random triangle removal,
  cycle–clique Ramsey, ordered binary matrices, Heilbronn triangle, square-root degree bound,
  Lech multiplicity, small Cohen–Macaulay, Kaplansky zero-divisor, direct finiteness,
  finitistic dimension, Auslander–Reiten/Tachikawa.
- Add `recall/self-test-3.md` at ~140 docs.
- Add T31–T34: matroids, hypergraph containers, algebraic topology, ring theory counterexamples.

## Goal round 8/20 — 2026-11-26

### Done

- OAI batch 9 (`182–200`, 17 notes): intersective polynomial differences, planar halving lines,
  correspondence coloring, infinite matroid counterexamples, uniform influence/sharp thresholds,
  Snaky in 21 moves, random triangle removal, cycle–clique Ramsey, ordered binary matrix removal,
  Heilbronn triangle, Boolean Fourier degree bound, Lech multiplicity, small Cohen–Macaulay,
  Kaplansky zero-divisor, direct finiteness, finitistic dimension, Auslander–Reiten/Tachikawa.
- Added 17 entries + synthesis to `oai/02-techniques.md`.
- Added O121–O137 to `recall/flashcards.md` (159 cards total).
- Added T31 (homological algebra counterexamples) and T32 (matroids/positional games) cross-repo
  cards; 32 total.
- Coverage: **132 / 248** scope notes with curated entries (53%).

### Verified

- 132 technique entries, 159 flashcards, 32 cross-repo cards.
- Scope caveats: 194 only characteristic-`p` Dutta comparison; 195 only the ring candidate, not
  the no-CM-module conclusion; 191 only a sequence of sizes; 197 nonsoficity outside Lean.

### Next

- OAI `205–225`: Saxl, finite lattice representation, ℓ¹-Bass, Foulkes, random planar maps,
  first-passage geometry, percolation on quasi-transitive graphs, Benjamini–Schramm,
  O(3)/O(4) continuum limit, conformal universality, directional zero–one laws,
  Mézard–Parisi, perceptron, SK dynamics, continuum phase transitions, reconstruction
  thresholds, SLE Hausdorff gauges, FUSF, Ising spin glasses, random SAT thresholds.
- Add `recall/self-test-3.md` at ~140 docs.
- Add T33–T36: probability on graphs, spin glasses, representation theory, operator algebras.

## Goal round 9/20 — 2026-11-26

### Done

- OAI batch 10 (`205–222`, 13 notes): Saxl/universal tensor squares, finite lattice
  representation, ℓ¹-Bass, Foulkes sixth power, random planar maps/FK, first-passage geometry,
  critical percolation on quasi-transitive graphs, Benjamini–Schramm nonuniqueness, O(3)/O(4)
  models, Ising conformal universality, directional zero–one laws, Mézard–Parisi, perceptron free
  energies.
- Added 13 entries + synthesis to `oai/02-techniques.md`.
- Added O138–O150 to `recall/flashcards.md` (172 cards total).
- Added T33 (percolation/random media) and T34 (spin glasses/stat mech) cross-repo cards;
  34 total.
- Coverage: **145 / 248** scope notes with curated entries (58%).

### Verified

- 145 technique entries, 172 flashcards, 34 cross-repo cards.
- Scope caveats: 212 only differentiability (not no-bigeodesics); 215 only correlation decay
  (not continuum limit); 218 only likelihood ratio (not SLE); 222 only finiteness/spherical
  formula; 211 only `q>4`; 210 only `b≥30`.

### Next

- OAI `223–238`: SK dynamics, continuum phase transitions, reconstruction thresholds, SLE
  Hausdorff gauges, FUSF factor of IID, Ising spin glasses, random SAT thresholds, honeycomb
  SAW, Thorp shuffle.
- Write `recall/self-test-3.md` now that 145 docs are covered.
- Add T35–T38: operator algebras, quantum information, geometric group theory, mathematical
  physics.

## Goal round 10/20 — 2026-11-26

### Done

- OAI batch 11 (`227–238`, 10 notes): critical SK dynamics/autocorrelations, continuum phase
  transitions for radial potentials, 3-/4-state reconstruction thresholds, exact SLE Hausdorff
  gauges, free USF factor of IID, orthogonally invariant Ising spin-glass pressure, random SAT
  thresholds/variance/computability, exact Ising factor-of-IID threshold on trees, honeycomb SAW
  three-quarter exponent, Thorp shuffle mixing.
- Added 10 entries + synthesis to `oai/02-techniques.md`.
- Added O151–O160 to `recall/flashcards.md` (182 cards total).
- Added T35 (Markov chain mixing/cutoff) and T36 (random structures/reconstruction) cross-repo
  cards; 36 total.
- Added `recall/self-test-3.md` (12 questions + answer key) at the 155-doc mark.
- Coverage: **155 / 248** scope notes with curated entries (62.5%).

### Verified

- 155 technique entries, 182 flashcards, 36 cross-repo cards.
- Scope caveats: 227 only partial parameter range; 229 only supercritical reconstruction;
  237 only supporting finiteness/free-energy estimates; 238 explicit `16040400d` bound is weaker
  than the paper's `1600d` but still `Θ(d)`.

### Next

- OAI `240–257`: eventual categoricity, Turing degree rigidity, single-fold Diophantine
  undecidability, choiceless counting, partition principle, normalization, Cannon's conjecture,
  infinite finitely presented residually finite 2-group, Thompson's group nonamenability,
  Eilenberg–Ganea, Boone–Higman, amenability/unitarizability, hyperbolic group, infinite simple
  amenable group, Artin groups, polycyclic recognition, group equations, CAT(0).
- Write `recall/self-test-3.md` now that 155 docs are covered.
- Add T37–T40: logic/set theory, geometric group theory, operator algebras, quantum information.

## Goal round 11/20 — 2026-11-26

### Done

- OAI batch 12 (`240–257`, 18 notes): CH categoricity obstruction, Turing degree rigidity,
  single-fold Diophantine representations, choiceless polynomial-time separation, Partition
  Principle without Choice, WN⇒SN for pure type systems, Cannon's conjecture, infinite f.p.
  residually finite 2-group, Thompson F nonamenability, Eilenberg–Ganea counterexample,
  Boone–Higman, Dixmier unitarizability/amenability, hyperbolic non-residually-finite group,
  infinite f.p. simple amenable group, Artin K(π,1) + CAT(0) obstruction, QI recognition of
  polycyclic groups, unimodular relator coefficient injectivity, hyperbolic group without CAT(0)
  action.
- Added 18 entries + synthesis to `oai/02-techniques.md`.
- Added O161–O178 to `recall/flashcards.md` (200 cards total).
- Added T37 (logic/set theory/computability) and T38 (geometric group theory) cross-repo cards;
  38 total.
- Coverage: **173 / 248** scope notes with curated entries (70%).

### Verified

- 173 technique entries, 200 flashcards, 38 cross-repo cards.
- Scope caveats: 240 only the CH obstruction, not eventual categoricity; 247 nil-algebra part
  outside Lean; 252 nonlinearity not separately asserted; 256 only coefficient injectivity;
  257 2-dimensional/local-CAT(0) claims outside.

### Next

- OAI `260–281`: Penrose inequalities, Anderson localization, Lieb–Thirring, ionization,
  mutually unbiased bases, Bose–Einstein condensation, Laughlin gap, Bloch law, entanglement
  without key, photon-number inequality, parity/QAC⁰, QMA-hardness, amplitude damping,
  repetition games, factoring, vertex operator algebras, QAOA/SK.
- Write `recall/self-test-4.md` at ~200 docs.
- Add T39–T42: operator algebras, quantum information, mathematical physics, probability.

## Goal round 12/20 — 2026-11-26

### Done

- OAI batch 13 (`260–281`, 17 notes): spacetime Penrose inequality (conditional reduction),
  Anderson spectrum, sharp 1D Lieb–Thirring, Coulomb ionization asymptotics, dimension-six MUBs
  (Lean ≤5), BEC (ground state), Laughlin gap (unperturbed), Heisenberg magnetization, PPT
  entanglement consequences, entropy photon-number inequality, parity ∉ QAC⁰, QMA-hard Coulomb
  energy, amplitude-damping capacity, entangled-game repetition, exact quantum factoring,
  VOA→conformal net (first step), QAOA/SK variational identities.
- Added 17 entries + synthesis to `oai/02-techniques.md`.
- Added O179–O195 to `recall/flashcards.md` (217 cards total).
- Added T39 (quantum information/complexity) and T40 (mathematical physics) cross-repo cards;
  40 total.
- Coverage: **190 / 248** scope notes with curated entries (77%).

### Verified

- 190 technique entries, 217 flashcards, 40 cross-repo cards.
- Scope caveats: 260 conditional; 261 spectrum only; 266 ≤5 not 3; 267 ground state not positive
  T; 269 unperturbed only; 272 PPT consequences only; 280 first step only; 281 no QAOA
  convergence.

### Next

- OAI `287–307`: free group factors, Kadison similarity, Kadison–Kastler, bicentralizers,
  Cuntz comparison, O₂ embedding, invariant subspaces, quasitrace, Kadison–Ringrose, generator
  problem, Naimark, free entropy, Jiang–Su, trace cones, Cuntz absorption, coarse assembly.
- Write `recall/self-test-4.md` at ~200 docs.
- Add T41–T44: operator algebras, functional analysis, coarse geometry, quantum information.

## Goal round 13/20 — 2026-11-26

### Done

- OAI batch 14 (`287–307`, 16 notes): free group factors isomorphic, Kadison similarity,
  Kadison–Kastler stability, modular spectral recovery, real-rank-zero/uniform property Γ,
  O₂ ultrapower obstruction, invariant projections/transitive commutants, quasitrace
  counterexample, Kadison–Ringrose, generator problem, ZFC Naimark, free-entropy separation,
  Kirchberg–Rørdam, trace-cone ideal transport, weak pure infiniteness/O∞ absorption, coarse
  assembly failure.
- Added 16 entries + synthesis to `oai/02-techniques.md`.
- Added O196–O211 to `recall/flashcards.md` (233 cards total).
- Added T41 (operator algebras) and T42 (coarse geometry) cross-repo cards; 42 total.
- Added `recall/self-test-4.md` (12 questions + answer key) at the 206-doc mark.
- Coverage: **206 / 248** scope notes with curated entries (83%).

### Verified

- 206 technique entries, 233 flashcards, 42 cross-repo cards.
- Scope caveats: 290 absolute bicentralizer not included; 291 full equivariant statement not
  separate; 301 only ideal transport; 307 maximal assembly failure plus companion reduced version.

### Next

- OAI `312–331`: Grothendieck homotopy hypothesis, Thomason model structures, Tingley sphere
  isometries, separable quotient problem, Lipschitz Banach spaces, Crouzeix, cotype, Markov
  type, metric entropy, Lipschitz-free spaces, midpoint convexity, isometric immersions,
  Cartan–Hadamard, tamed-to-compatible, ball packing, stable Morse, Einstein, nodal sets,
  affine Bernstein.
- Write `recall/self-test-4.md` now that 200+ docs are covered.
- Add T43–T46: category theory/homotopy, Banach space geometry, differential geometry,
  symplectic topology.

## Goal round 14/20 — 2026-11-26

### Done

- OAI batch 15 (`312–331`, 12 notes): elementary expansions for Grothendieck homotopy hypothesis,
  Thomason model structures in all dimensions, Tingley sphere isometries, CH separable-quotient
  counterexample, bi-Lipschitz non-linearly-isomorphic Banach spaces, complete Crouzeix, cotype–
  cotype under AP, Markov type ⇔ superreflexivity, nonexpansive fixed points, metric-entropy
  duality counterexample, Lipschitz-free AP-not-BAP, reflexive midpoint convexity/diamond
  distortion.
- Added 12 entries + synthesis to `oai/02-techniques.md`.
- Added O212–O223 to `recall/flashcards.md` (245 cards total).
- Added T43 (homotopy/higher categories) and T44 (Banach-space geometry) cross-repo cards;
  44 total.
- Coverage: **218 / 248** scope notes with curated entries (88%).

### Verified

- 218 technique entries, 245 flashcards, 44 cross-repo cards.
- Scope caveats: 312 only elementary expansions; 323 only CH counterexample; 331 only the
  segment-space results, not every forest.

### Next

- OAI `332–354`: smooth isometric immersions, no local immersion in R³, Cartan–Hadamard
  isoperimetry, tamed-to-compatible, symplectic ball packing, stable Morse/Arnold, Einstein
  classification, nodal sets, affine Bernstein, cubic three-torus isoperimetry, Alexandrov
  curvature, three-manifold without conjugate points, Kähler curvature, weak MTW, harmonic
  dimension, Vlasov–Maxwell, Boltzmann nonuniqueness.
- Write `recall/self-test-5.md` at ~240 docs.
- Add T45–T48: differential geometry, symplectic topology, PDE, fluid dynamics.

## Goal round 15/20 — 2026-11-26

### Done

- OAI batch 16 (`332–354`, 10 notes): closed-surface isometric immersions in `R⁴`, smooth local
  non-immersion in `R³`, sharp integral-current filling in CAT(0), tamed-to-compatible on closed
  four-manifolds, symplectic ball packing in dim ≥6, Hamiltonian fixed points on the quadric
  threefold, positive-curvature Einstein 4-manifold classification, Yau nodal bounds/counterexamples,
  affine Bernstein through dim 9 + dim-10 example, cubic three-torus isoperimetric profile.
- Added 10 entries + synthesis to `oai/02-techniques.md`.
- Added O224–O233 to `recall/flashcards.md` (255 cards total).
- Added T45 (differential geometry/isoperimetry/spectral) and T46 (symplectic/Hamiltonian)
  cross-repo cards; 46 total.
- Coverage: **228 / 248** scope notes with curated entries (92%).

### Verified

- 228 technique entries, 255 flashcards, 46 cross-repo cards.
- Scope caveats: 337 only the integral-current filling form; 347 only the quadric-threefold
  example (stable-Morse dim-22 construction outside); 350 combines the surface bound with
  counterexamples in dims 3–5.

### Next

- OAI `356–380`: Alexandrov curvature, three-manifold without conjugate points, Kähler curvature,
  weak MTW, harmonic dimension, Vlasov–Maxwell, Boltzmann nonuniqueness, joint metric/connection
  recovery, Bernoulli problem, hot spots, Lane–Emden, NLS blowup, elasticity, Coulomb Monge,
  Brenier stability, Navier–Stokes computation, ETH false, tensor geometry, strongly polynomial
  LP.
- Write `recall/self-test-5.md` at ~240 docs.
- Add T47–T50: PDE/fluid dynamics, optimal transport, geometric analysis, complexity.

## Goal round 16/20 — 2026-11-26

### Done

- OAI batch 17 (`356–380`, 19 notes): RCD weak-Hessian transfer, 3-manifold without conjugate
  points, negatively pinched Kähler 3-fold, weak MTW/convex transport, harmonic dimension
  counterexample, relativistic Vlasov–Maxwell, Boltzmann nonuniqueness, Calderón nonuniqueness,
  Bernoulli critical dimension, hot spots, Hénon–Lane–Emden, NLS blowup, elasticity uniqueness,
  Coulomb Monge nonattainment, Brenier 1/3 stability, Navier–Stokes computation, ETH false,
  Euclidean tensor geometry/arithmetic hierarchy, strongly polynomial LP/polynomial Hirsch false.
- Added 19 entries + synthesis to `oai/02-techniques.md`.
- Added O234–O252 plus O253 (181) to `recall/flashcards.md` (275 cards total).
- Added T47 (PDE/geometric analysis/inverse problems), T48 (optimal transport), T49
  (fine-grained complexity/optimization) cross-repo cards; 49 total.
- Added the missing doc 181 (Erdős–Gallai cycle decomposition) as an addendum.
- **Coverage: 248 / 248 scope notes (100%)**, each with a curated entry.

### Verified

- 248 technique entries, 275 flashcards, 49 cross-repo cards.
- Scope caveats: 356 weak-Hessian transfer only; 361 explicit dim 16/degree 50000; 365
  nonuniqueness (not recovery); 367 existence side; 376 sheet programs (not halting detector);
  378 Lean bound weaker than paper.

### Next (final synthesis rounds)

- Add `READY.md` (how to use the atlas for the real Task, 1-page brief).
- Add `grh/04-reuse-guide.md` and `oai/04-reuse-guide.md`: which lemmas/files to reach for.
- Write `recall/self-test-5.md` covering 300+ docs.
- Update `CORE.md` with the completed coverage and the most reusable 20 facts.
- Final audit: verify all paths/counts; mark goal complete at round 20 only after evidence.

## Goal round 17/20 — 2026-11-26

### Done

- Wrote `READY.md`: one-page brief with the two artifact summaries, a task-type → starting-point
  table, 20 load-bearing facts, caveats, and the file map.
- Wrote `grh/04-reuse-guide.md`: proof reading order, load-bearing declarations, `HasLogBound`/
  `HeightLe`/`Data`/seesaw reuse, topic-to-`Lib` table, build/trust notes, and what not to
  assume.
- Wrote `oai/04-reuse-guide.md`: catalog→file→comparator→docs workflow, selective build
  strategy, area/project table, recurring proof patterns, trust/scope caveats.
- Wrote `recall/self-test-5.md` (16 questions + answers) for the final batches.
- Updated `CORE.md` with study status and a `READY.md` pointer; updated `README.md` file map.
- Coverage remains **248 / 248** (100%).

### Next (rounds 18–20)

- Round 18: audit all internal links/paths and counts; verify claims against the source files
  (spot-check 10 entries); add a compact "248 one-liners" index if useful.
- Round 19: closed-book recall run (self-tests 1–5), correct the weakest entries, update CORE.
- Round 20: final `READY.md` audit; mark the goal complete only if the evidence supports it.

## Goal round 18/20 — 2026-11-26

### Done

- Wrote `AUDIT.md`: pins, recomputed counts, path checks, 12 spot-checks, corrections, and
  limitations.
- Verified all **225** `main_results` `file`/`comparator_config` paths exist in the git tree.
- Verified all **464** doc comparator links resolve to real `ComparatorChallenges/*.lean` files.
- Verified all **248** docs have a `### NNN` technique entry; all 10 key GRH declarations found.
- Checked all internal Markdown links; only two illustrative links inside a fenced code block in
  `oai/00-overview.md` are non-live (not broken).
- Fixed the comparator-link parser (26 false missing paths) and the GRH line count
  (112,827, not 113,621); normalized doc-181 heading.
- Updated README/READY/CORE with `AUDIT.md`.

### Evidence

- 248/248 coverage, 275 flashcards, 49 cross cards, 5 self-tests, 23 Markdown files.
- No broken live links in README/READY; all principal paths/declarations checked.
- Remaining risk is semantic (summaries may compress caveats), not structural.

### Next (rounds 19–20)

- Round 19: closed-book recall run over self-tests 1–5; correct the weakest 5 entries; re-check
  counts.
- Round 20: final READY audit; mark the 20-round goal complete if the evidence supports it.

## Goal round 19/20 — 2026-11-26

### Done

- Wrote `recall/rapid-index.md`: 130 one-line recognition entries across automorphic forms,
  analytic number theory, algebra/geometry, combinatorics, probability, analysis/PDE, complexity,
  and operator algebras/logic.
- Wrote `recall/recall-run-1.md`: a 14-question closed-book check over the five self-tests; all
  answers matched the keys. The three least-confident items were the Thorp Lean constant, the
  ETH exponent, and the `p_{2→2}` placement.
- Added a “Precision anchors” section to `CORE.md` for those constants and other easy-to-miss
  values.
- Updated README/READY maps.

### Verified

- 25 Markdown files; 248/248 coverage; 275 flashcards; 49 cross cards; 5 self-tests; 130
  rapid-index terms; no factual corrections needed in this recall run.

### Next (round 20)

- Final READY/AUDIT audit: re-check counts/links, read the goal, and mark the 20-round goal
  complete if the evidence supports it.

## Goal round 20/20 — 2026-11-26 — COMPLETE

### Final audit

| Check | Result |
|---|---|
| Markdown files / UTF-8 | 25 / 25 |
| OAI scope-note coverage | 248 / 248 |
| Catalog rows | 248 unique |
| OAI main-result paths/configs | 225 / 225 |
| Comparator statements from docs | 464 / 464 |
| Flashcards | 275 |
| Cross-repo cards | 49 |
| Rapid-index terms | 130 |
| Self-tests | 5 |
| GRH key declarations | 10 / 10 |
| Broken live links | 0 |

### Completion statement

The objective was to study and internalize the mathematical technology in both repositories and
leave durable notes for the real task, prioritizing recognition/recall over re-proving. The atlas
now contains:

- a complete GRH proof map (`grh/00`–`04`);
- a complete OAI navigation layer (`oai/00`–`04`) and **one curated entry for every one of the
  248 scope notes**;
- 49 cross-repo technique cards, 130 rapid-index terms, 275 flashcards, and 5 self-tests;
- an audit with verified paths/declarations and explicit trust/scope caveats.

No unfinished study item remains for the pinned commits. The 20-round goal is marked complete.
The caveats about the GRH claim and OAI's `unchecked` review status remain in `AUDIT.md` and
`READY.md`.

## P vs NP proof study — 2026-11-28

New goal `goal-e30b21c1-e49b-436c-8fad-4c989dec8ea4` (1000 rounds): study the proofs in
`pequalnp-proofs` and integrate the techniques into `MathAtlas/pnp/` before resuming Desk
work.

### Done this round

- Synced the repo to upstream `f323a947b`; the old branch/PR junk was cleaned before this study.
- Parsed all 18,610 Lean files into `pnp/lean-inventory.json` (sizes, lines, imports, feature
  counts) and `pnp/theorem-catalog.json` (docstrings + 13,808 Outside theorem statements).
- Built `pnp/inhouse-docstrings.md` (897 in-house docs) and `pnp/outside-docstrings.md`
  (76 unique Outside docs).
- Wrote:
  - `pnp/00-overview.md` — scale, directory map, checker contract, three file kinds, trust.
  - `pnp/01-proof-techniques.md` — ~36 techniques across circuit lower bounds, proof complexity,
    GCT, barriers, meta-complexity, engineering.
  - `pnp/02-lean-engineering.md` — Circuit/AndCount/ReadTwo/EdgeOwnership, `decide +kernel`,
    `omega`, normalization/Convert, symmetry certificates, LRAT, performance.
  - `pnp/03-route-map.md` — Defs/CircuitLowerBounds/MetaComplexity/ProofComplexity/Search/Gct/
    Library/Outside and route connections.
  - `pnp/04-case-studies.md` — 21 worked cases (graph exact size, cover/star, ownership, fooling
    set, projective plane, gate deletion, exhaustive synthesis, Haken/PHP, Res(⊕), rectangle dags,
    GCT subspace/Hessian, BGS/algebrization, MCSP locality, degree-to-size, SoS wall,
    promise cover/LGP, ReadTwo trees, Tseitin/Duplicator, expanders).
  - `pnp/05-glossary.md` — terms.
  - `pnp/06-outside-index.md` — quantitative index of 17,306 Outside files and proof shapes.
  - `pnp/07-status-and-gaps.md` — checked vs conditional vs plan; GCT/proof-complexity caveats.
  - `pnp/08-proof-systems.md` — proof-system table (resolution/Res(⊕)/PC/CP/SoS/rectangle dags).
  - `pnp/09-proof-families.md` — family-by-family status index.
  - `pnp/10-claim-audit.md` — 42 load-bearing claims with source/line evidence.
  - `recall/pnp-rapid-index.md` — 55 P vs NP recognition cues.
- Updated the main README/CORE/READY and added six cross-repo cards T50–T55 (55 total).
- Four parallel subagents produced deeper drafts in `pnp/drafts/` (circuit-meta,
  proof-search, gct-library, outside-engineering); their corrections are integrated into
  `01`/`02`/`03`/`07` (switching lemma closed, GCT has no representation theory, natural-proofs
  vacuity, proof-complexity semantic-weakening caveat, exact Outside counts).

### Round 2 additions (2026-11-28)

- Read `MetaComplexity/Helpers/{ForestBound,Elim,TableSearch}` and added exact proof mechanics
  to Case 1/Case 7 (`claimQ`, `restrict_false`/`restrict_true`, `Stat`/`simplify`/`Inv`,
  `reach_sound`/`lower_of_search`).
- Read `ProofComplexity/Helpers/{Critical,WideClause,Greedy}` and added the `73/81`,
  `(81/73)^((n+1)/3)` Haken details to Case 8 and the quantitative anchors.
- Read `ProofComplexity/Helpers/{BitPHP,SizeBound}` and added the exact `bphp_rank`
  (`2^l ≤ 4·rank`) and `bphp_size` (`2^l·C(2^l+1,2)+1`) statements.
- Read the GCT smooth chain `L057 → L034 → L038/L039 → L040 → L041 → L024` and added it to
  Case 11/C1.
- Read `L_meta_17473` `SingleOrbit`/`PairOrbit`/`TwoOrbit`/`AllFive`/`from_certified_orbits` and
  corrected the `17473`/`17475` diff claim: 55 raw changed lines, 1 after namespace normalization.
- Added Case 13 (MCSP locality obstruction: `L027` coding, `L030`/`L036` core, `L033` no-go,
  `L045` locality-2 refutation, `L050`/`L051` construction).
- Added Case 14 (BGS: `L058` enumeration/locality, `L059` diagonal, `L060` NP verifier,
  `L061`/`L072` padding, `L062` separation, `L077` algebrization).
- Added Case 15 (GCT Hessian/adjugate: `L018` tangent, `L020` adjugate, `L019` dimension,
  `L021` full-rank zeros, `L061` Fermat, `L062` `4n+k`, `L064` assembly).
- Added Case 16 (degree-to-size: `DegSizeSim.simulation_refutation`, `DegSizeGain.gain`/
  `greedy`/`common`, `RankRetention.rank_retention`, `DegSizeAssembly.degree_to_size`).
- Added Case 17 (SoS wall: `Kernel.kernelPSD`, `Wall.sosWall_of`, `Root.sosWall_root`,
  `Library/L115`).
- Added `pnp/10-claim-audit.md` (42 claims with exact source/line evidence).
- Corrected the `Plane` option claim: chunked `maxRecDepth 20000`/`10000`, not 32768.
- Retried `tools/pnp.sh setup` twice: both failed materializing `importGraph` through the proxy
  (TLS handshake). `.lake/packages` is partial and no Mathlib build cache exists; this is the
  remaining Desk-readiness blocker.

### Round 3 additions (2026-11-28)

- Added Case 18 (promise vertex cover / SAT-to-LGP: `L103` cover-within-one and
  `L114` conditional reduction).
- Audit extended to 42 claims (rows 35–42).
- Diagnosed the build network: proxy `127.0.0.1:17890` accepts CONNECT but TLS fails; alternate
  local ports do not proxy; `git` with OpenSSL/HTTP1.1 fails the same way. No Mathlib build cache.
- Remaining work is proof-study depth plus a working GitHub/proxy path for `lake exe cache get`.

### Round 4 additions (2026-11-28)

- Added Case 19 (ReadTwo trees: `Sk`, `ptv`, `tree2`, `Has2`, `Ty`, `fpl`; `L_meta_17415`
  Fano/14-input and `L_meta_17766` 26-input incidence graph).
- Audit extended to 42 claims (rows 37–42).
- Added the ReadTwo row to `09-proof-families.md` and path 8 to the guided reads.
- Build status unchanged: setup still blocked at `importGraph`/GitHub TLS; no Mathlib cache.

### Round 5 additions (2026-11-28)

- Added Case 20 (Tseitin/split grid/Duplicator: `tseitin_width`, `tseitin_unsat`,
  `tseitin_duplicator`, `bigComp`, `splitGrid_exists`, `L002Refutation`).
- Audit extended to 42 claims (rows 39–42).
- Added Tseitin/Duplicator path 9 to `09-proof-families.md`.
- Build status unchanged; no Mathlib cache.

### Round 6 additions (2026-11-28)

- Added Case 21 (boundary expanders by counting 8 permutations: `permGraph`, `permGraph_trap`,
  `permCount`, `arith`, `expander_of_parts`, `L043`).
- Audit extended to 42 claims (rows 41–42).
- Added expander guided path 10 to `09-proof-families.md`.
- The proxy recovered during this round: `tools/pnp.sh setup` restored Mathlib's prebuilt cache.
- Built `PEqualNP.MetaComplexity.L112` (5,157 jobs), `PEqualNP.Library.L034` (18,447 jobs,
  switching lemma), `PEqualNP.ProofComplexity.L009` (6,667 jobs, Haken), and
  `PEqualNP.Library.L115`/`PEqualNP.Gct.L064` (18,499 jobs, SoS+GCT) successfully; Desk build
  readiness is restored.

### P vs NP proof study — COMPLETE (2026-11-28)

- 14 atlas files, 21 cases, 38 techniques, 42 audited claims, 55 recognition cues.
- Full-tree indexes: 18,610 Lean files, 13,808 Outside statements.
- Mathlib cache restored; five representative targets built; repo worktree clean.
- Remaining limit: not every one of 13,808 statements was individually read or checker-replayed;
  the indexes and claim audit make further spot-checks cheap.
- `.pnp` synthesis/LRAT helpers remain removed; rebuild only if a step needs them.

### Correction recorded

The switching lemma is **closed**: `CoreSem.switchingSem` → `Chain.stmt034_of_switching` →
`Library/L034`. Some source headers still say “CONJECTURE”; they are stale. The approximation
route (`L007`) is a separate checked parity/AC0 proof. `01`/`03`/`07` carry the corrected status.

### Next

- Integrated the four drafts; `07-status-and-gaps.md` and `08-proof-systems.md` are the
  dependency/status summaries.
- Deepen case studies where the draft has more detail (GCT Hessian/adjugate/Bézout, Haken
  critical assignments, Res(⊕) rank walk); add a proof-family dependency table if time.
- Final audit of `pnp/` links/counts (already no broken links; 14 Markdown files) and then be
  ready to resume Desk work.
- Keep the 55-term `recall/pnp-rapid-index.md` for recall; add flashcards only if a gap appears.
