# OpenAI/math/lean — reuse guide

How to find, check, and build a result in the OAI library. Paths are relative to `lean/`.

## 1. Locate a result in four steps

1. **Search the catalog**: `formalization.yaml` → `status.main_results` entry with
   `declaration`, `file`, `comparator_config`.
2. **Open the file**: the declaration lives in namespace `OAI.<Project>...`.
3. **Open the comparator**: `ComparatorChallenges/<Name>.lean` restates the theorem with
   `sorry`; this is the human-readable claim and the trust boundary.
4. **Read the scope note**: `docs/NNN.md` gives paper links, exact inclusions/exclusions, and the
   comparator table.

If the result is not in `main_results`, search `docs/NNN.md` for the comparator name and then
the project directory.

## 2. Build only what you need

- One Lake package, 28 `lean_lib` targets. Build a discipline, not `OAI`:
  `lake build OAI.NumberTheory`, `lake build OAI.Analysis`, etc.
- The umbrella `OAI.lean` has 928 imports; building it is not a quick check.
- For a single declaration, build its project directory/module, or use `lake env lean <file>` if
  dependencies are already built.
- Lean `v4.34.1`; Mathlib `d13f23b…`; 35 `require`s; `lakefile.lean` applies
  `patches/*-lean4341.patch` to pinned dependencies.
- Comparator workflow: install `comparator`, `landrun`, `lean4export`; from `lean/`, run
  `lake update`, `lake exe cache get`, then
  `lake env comparator ComparatorChallenges/<Name>.json`.

## 3. Where the mathematics lives

| Area | Representative projects | Good for |
|---|---|---|
| Number theory | `NumberTheory/DirichletL`, `Ostmann`, `Catalan`, `PadicHodge`, `CubicMoment` | L-functions, zero-free regions, Diophantine problems, p-adic Hodge |
| Analysis | `Analysis/Littlewood`, `PDE`, `Fourier`, `FreeWords`, `JiangSu`, `MutuallyUnbiased` | harmonic analysis, PDE, operator algebras, MUBs |
| Algebraic geometry | `AlgebraicGeometry/HodgeConjecture`, `AbelianModuli`, `PELModuli`, `Seshadri`, `StableCoordinate` | Hodge theory, moduli, MMP, positivity |
| Combinatorics | `Combinatorics/Progressions`, `Ramsey`, `MatchingCount`, `ContingencyTables` | Szemerédi/Ramsey, counting, matroids |
| Probability | `Probability/SKBarriers`, `CriticalPercolation`, `ThorpRouting`, `SLE` | spin glasses, percolation, mixing, SLE |
| Computability | `Computability/UniqueGames`, `SubexponentialSAT`, `DepthThree`, `MatchingCount` | PCP/UGC, circuit lower bounds, FPRAS |
| Representation theory | `RepresentationTheory/Theta`, `Weil`, `FoulkesHowe`, `Saxl` | theta correspondence, symmetric groups |
| Geometry | `Geometry/SurfaceImmersion`, `NodalSets`, `Relativity`, `BallPacking` | differential geometry, GR, symplectic |
| Mathematical physics | `MathematicalPhysics/NavierStokes`, `DefocusingNLS`, `Boltzmann`, `ContinuumCoulomb` | PDE/fluid/quantum many-body |
| Optimization | `Optimization/LinearProgramming` | strongly polynomial LP |
| Logic/set theory | `ModelTheory/Categoricity`, `SetTheory/PartitionPrinciple` | categoricity, forcing/choice |
| Operator algebras | `Analysis/FreeWords`, `Pureness`, `FiniteFactor`, `JiangSu` | free group factors, C*/vN |

## 4. Reusable proof patterns

The library is heterogeneous, but several patterns recur:

- **Explicit counterexample**: a finite algebra/group/graph/polynomial and a verification of its
  properties (e.g. `RingTheory/DirectFiniteness`, `Algebra/FiniteTensor`).
- **Reduction to a finite instance**: PCP/UGC, automata, and combinatorial results often end in
  a finite check or a concrete certificate.
- **Variational formula**: free energy/pressure (SK, perceptron, Parisi) is characterized as an
  infimum over trial laws.
- **Functional inequality with equality cases**: Lieb–Thirring, Crouzeix, Mahler/Petty.
- **Information-theoretic bound**: channel capacities, entropy inequalities, memory-sample
  tradeoffs.

## 5. Trust and scope

- `formalization.yaml` says `review.status: unchecked`, `automation: agent`,
  `scope: "Partial progress."` The Lean kernel checks proofs, not the mathematical significance
  or the paper's claims.
- Many `docs/NNN.md` notes explicitly state that only a supporting lemma is formalized. Examples:
  `066` (chart-retraction compactness, not bounded klt complements), `195` (ring candidate, not
  the no-CM-module theorem), `266` (≤5 MUBs, not 3), `280` (first VOA step), `301` (ideal
  transport, not classification).
- Comparator statements are the right target for "what is actually claimed"; the paper abstract
  is not.

## 6. Suggested workflow for a new task

1. Identify the mathematical area and the closest `docs/NNN.md`.
2. Read its `Scope`; decide whether the needed statement is actually formalized.
3. Open the comparator for the exact claim.
4. Open the main file and search for the declaration; use `Main.lean`/`All.lean` to find the
   dependency cone.
5. If reusing a lemma, check its hypotheses and whether it depends on a project-specific setup
   (e.g. a `Data` record or a fixed dimension).
6. Build the smallest target that contains it; do not build `OAI`.
