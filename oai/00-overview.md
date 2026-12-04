# openai/math → lean/ — repository overview

Source: `openai/math` `README.md`, `lean/README.md`, `lean/formalization.yaml`,
`lean/docs/*.md`, and `git ls-tree` of the checkout. Counts are from the current `main`
(commit at study time; see `sources.md`).

## 1. What the repository is

A collection of **730 mathematical manuscripts organized into 375 result families**, produced
by an unnamed internal OpenAI model, with supporting proof artifacts. The top-level README
describes the manuscripts as "a form of raw research data, rather than polished academic
papers," with results at different stages of verification. About **42% of top-line results**
have Lean formalizations.

`lean/` is **one Lake library** (`OAI`) that formalizes a slice of that collection:

| Artifact | Count | Role |
|---|---|---|
| `.lean` files under `lean/OAI/` | **188,622** | the library (huge generated dependency cones) |
| discipline directories | **30** | top-level organization |
| `formalization.yaml` `main_results` | **225** | catalogued top-line declarations (`declaration`, `file`, `comparator_config`) |
| `lean/docs/NNN.md` | **248** | scope notes for formalized families (paper links, scope, comparator table) |
| `lean/ComparatorChallenges/` | **851 files** (`.lean` + `.json`) | independent theorem restatements checked by Comparator |
| source papers listed in `formalization.yaml` | **186** | `sources` entries |
| `OAI.lean` | 45 KB | umbrella import file |

The library is not a uniform "Mathlib for everything"; it is a working formalization archive
with per-project dependency cones, generated at scale. Some directories contain thousands of
small files; the top-line theorem often sits in a `Main.lean`, `Final.lean` or `All.lean`.

## 2. Discipline map

File counts are `.lean` files under `lean/OAI/<Discipline>/`; "main" is the number of
`formalization.yaml` main declarations whose `file` lies in that discipline.

| Discipline | Files | Main | What lives there (recognizable examples) |
|---|---:|---:|---|
| Analysis | 29,354 | 57 | harmonic analysis, PDE, operator algebras, several complex variables, spectral theory, Fourier restriction, geometric measure theory |
| NumberTheory | 29,312 | 11 | L-functions and zero-free regions, Diophantine problems, exponential sums, algebraic number theory, p-adic Hodge |
| AlgebraicGeometry | 24,361 | 8 | moduli, abelian varieties, Hodge theory, MMP, intersection theory, etale/crystalline cohomology |
| Combinatorics | 16,640 | 31 | extremal graph/hypergraph theory, Ramsey, additive combinatorics, matroids, designs, descent |
| Computability | 16,253 | 23 | circuit lower bounds, proof complexity, fine-grained complexity, automata, games, derandomization |
| Geometry | 14,597 | 33 | Riemannian/Lorentzian geometry, geometric analysis, CAT(0), convexity, isometric immersions, packing |
| Probability | 12,965 | 20 | mixing, percolation, spin glasses, SLE, first-passage percolation, random graphs, Stein/entropy methods |
| Hierarchy | 9,819 | 1 | complexity-class hierarchy and Valiant-style algebraic complexity |
| MathematicalPhysics | 6,734 | 2 | nonlinear Schrödinger, Navier–Stokes, Boltzmann, Coulomb, quantum spin systems |
| GroupTheory | 4,192 | 5 | geometric group theory, amenable/simple groups, Artin groups, polycyclic recognition |
| Algorithms | 3,977 | 1 | subexponential SAT (one large project) |
| RepresentationTheory | 3,321 | 2 | theta correspondence, symmetric-group representations, Foulkes, Kazhdan–Lusztig |
| MeasureTheory | 2,999 | 2 | Falconer distance, self-similar measures, Kakeya, dyadic analysis |
| LinearAlgebra | 2,958 | 7 | spectral books, finite Fourier, matrix multiplication, Hadamard matrices |
| Algebra | 2,117 | 7 | Auslander–Reiten, finitistic dimension, group rings, Kaplansky-type counterexamples |
| ThreeFlat | 1,596 | 0 | routing/network design (`ThreeFlat`, RAM, diagonal routing) |
| Optimization | 1,528 | 2 | strongly polynomial linear programming |
| Topology | 1,287 | 1 | Artin groups, coarse assembly, Eilenberg–Ganea, Pontryagin |
| SetTheory | 1,018 | 1 | partition principle, forcing/choice models |
| Dynamics | 663 | 0 | standard map, entropy, billiards, multiple mixing |
| AlgebraicTopology | 625 | 0 | de Rham/cubical/singular cohomology, duality, Künneth |
| ArithmeticGeometry | 625 | 0 | ordinary locus, descent, models |
| RingTheory | 536 | 3 | multiplicity, direct finiteness, Bass trace, Tachikawa |
| InformationTheory | 339 | 4 | entanglement, quantum circuits, Boolean noise, amplitude damping |
| CategoryTheory | 318 | 1 | Grothendieck homotopy hypothesis, Thomason model structures |
| GameTheory | 303 | 0 | Snaky and Maker–Breaker games |
| ModelTheory | 42 | 2 | categoricity, choiceless separation |
| LieTheory | 6 | 0 | semisimple Lie theory |
| HyperbolicObstruction | 3 | 0 | hyperbolic obstructions |
| Internal | 1 | 0 | internal glue |

The **main-count column is not proportional to file count**: `AlgebraicGeometry` has 24k files
but 8 catalogued main results; `Analysis` has 29k files and 57. The extra files are supporting
lemmas, generated case analyses, and alternate routes.

## 3. How the catalog is structured

`formalization.yaml` has:

```yaml
status:
  scope: "Partial progress."
  main_results:
    - declaration: OAI.AbhyankarSathaye.exists_noncoordinate_polynomial
      file: OAI/AlgebraicGeometry/AbhyankarSathaye/Counterexample.lean
      comparator_config: ComparatorChallenges/AbhyankarSathaye.json
```

A `docs/NNN.md` scope note looks like:

```markdown
# The quasi-Riemann hypothesis

The following describes the scope of the Lean formalization related to the following
accompanying paper(s):
- [The Quasi-Riemann Hypothesis ...](../../preprints/.../paper.pdf)

## Scope
...prose description of exactly which statements are formalized, and which are not...

## Comparator links
| Result | Comparator statement |
| --- | --- |
| Riemann zeta 7/8 bound | [QuasiRiemannHypothesis.lean](../ComparatorChallenges/QuasiRiemannHypothesis.lean) |
```

The "Scope" prose is unusually valuable: it states **what is included, what is excluded, and
which hypotheses are retained**. For recognition, these notes are the primary source.

## 4. Formalization and trust pattern

- **Comparator**: each top-line theorem is restated in a standalone `ComparatorChallenges/*.lean`
  file with `sorry`, importing only Mathlib (or a small interface), and compared against the
  real proof. This is the trust boundary: the comparator statement is the human-readable claim;
  the library proof is checked against it.
- **One library, many cones**: `lean/OAI.lean` imports the top-level files. Building everything
  is impractical; the README recommends compiling small portions. The repo warns about Linux
  `vm.max_map_count` and suggests building Lean with `-DMMAP=OFF`.
- **Scale**: 188k files is not a typo; many projects have thousands of small lemmas. Any study
  must navigate by project directory and `Main`/`All` files, not by reading linearly.

## 5. How to use the catalog in this atlas

- `oai/01-catalog.md`: 248 entries, one per `docs/NNN.md`, grouped by thematic range, with
  "what it proves" and technique tags.
- `oai/02-techniques.md`: synthesis of recurring proof methods by discipline.
- `oai/03-lean-map.md`: directory-level map and formalization idioms.
- For a specific result: search `oai/01-catalog.md` for the number/title, then open the
  corresponding `lean/docs/NNN.md` and the comparator `.lean` file.

## 6. Caveats

- The manuscripts are research outputs, not peer-reviewed papers; the README explicitly says
  some unformalized results could have issues.
- A Lean formalization certifies the stated theorem, not the novelty, priority or mathematical
  significance of the result.
- The 225 `main_results` are a curated top-line catalog, not all theorems proved in the library.
