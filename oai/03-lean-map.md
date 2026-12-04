# OpenAI/math/lean — library map and build model

Source: `lean/lakefile.lean`, `lean/lean-toolchain`, `lean/OAI.lean`,
`lean/formalization.yaml`, `lean/ComparatorChallenges/README.md`, and `git ls-tree` counts.

## 1. One package, many libraries

`lean/lakefile.lean` declares the package `OAI` (`version := v!"0.1.0"`,
`fixedToolchain := true`, `leanOptions := #[⟨`autoImplicit, false⟩]`).

- **Lean**: `leanprover/lean4:v4.34.1` (`lean/lean-toolchain`).
- **Mathlib**: pinned to `d13f23b723b8a846827a245b89c10fc7d3f11612` (not the same pin as GRH).
- **External dependencies**: 35 `require` entries, including `mathlib`, `PrimeNumberTheoremAnd`,
  `carleson`, `SphereEversion`, `TauCeti`, `ClassFieldTheory`, `complexitylib`, `cslib`,
  `HexBareiss`, `HexLLLMathlib`, `leancert`, `LeanArchitect`, `doc-gen4`, `checkdecls`, and
  several `lana-agents/*` projects.
- **Compatibility patches**: `lakefile.lean` applies `patches/*-lean4341.patch` to pinned
  dependencies before/after resolution. The patch machinery checks the dependency's commit and
  origin, applies only if not already applied, and verifies the reverse patch. This is a
  non-trivial build-engineering layer: the archive is pinned to a specific Lean version and
  patches upstream projects to compile with it.
- The `OAI` package exposes **28 `lean_lib` targets**: 24 discipline libraries (Analysis,
  NumberTheory, AlgebraicGeometry, ...), the umbrella `OAI`, `ComparatorChallenges`, a separate
  `HodgeConjecture` library, and a few special targets.

`lean/OAI.lean` is the umbrella import file: **928 imports**, covering 24 disciplines. Six
discipline directories are not imported there (`AlgebraicTopology`, `ArithmeticGeometry`,
`Hierarchy`, `HyperbolicObstruction`, `LieTheory`, `ThreeFlat`); they have their own library
targets and are built separately.

## 2. Directory conventions

```
lean/
  OAI.lean                     umbrella imports (928)
  OAI/<Discipline>/<Project>/  the actual library
  docs/NNN.md                  scope notes
  ComparatorChallenges/        independent restatements + JSON configs
  formalization.yaml           catalog of 225 main declarations
  lakefile.lean                package + 28 libraries + dependency patches
  patches/                     Lean 4.34.1 compatibility patches
```

Inside a project:

- `Main.lean` is the usual top-level theorem file (428 occurrences across the tree).
- `All.lean` (12) aggregates modules; `Final.lean` (5), `Solution.lean` (6),
  `Statement.lean` (11) are alternative entry points.
- `Basic.lean` (165), `Defs.lean`/`Definitions.lean` (52), `Model.lean` (261) are the
  definition-heavy layers.
- The rest are topic files (`Coordinates.lean`, `Comparison.lean`, `Normalization.lean`,
  `BaseChange.lean`, ...).

There is no uniform "one theorem per project" layout: some projects have thousands of files
(`Analysis/MutuallyUnbiased` 3,386; `NumberTheory/Ostmann` 7,716; `Algebra/AuslanderReiten` 732),
others are a handful.

## 3. How to find a result

Given a `formalization.yaml` entry:

```yaml
- declaration: OAI.AbhyankarSathaye.exists_noncoordinate_polynomial
  file: OAI/AlgebraicGeometry/AbhyankarSathaye/Counterexample.lean
  comparator_config: ComparatorChallenges/AbhyankarSathaye.json
```

1. Open `file`; the declaration is in namespace `OAI.AbhyankarSathaye`.
2. Open the comparator `.lean` next to the config; it restates the theorem with `sorry`.
3. Open `docs/NNN.md` (if the family is documented) for the exact scope and exclusions.
4. Use `grep` on the project directory for the declaration name; `Main.lean` usually imports the
   pieces.

Given a doc number:

1. `docs/NNN.md` lists paper links, the scope, and comparator statements.
2. The comparator file name (`QuasiRiemannHypothesis.lean`, etc.) identifies the theorem.
3. The corresponding library project is usually named after the comparator or the paper topic;
   `formalization.yaml` gives the exact `declaration`/`file` for main results.

## 4. Trust and review status

`formalization.yaml` contains:

```yaml
status:
  scope: "Partial progress."
automation:
  methods:
    - method: "agent"
review:
  status: "unchecked"
```

This is important: the catalog itself marks the formalizations as **unchecked** and produced by
an **agent** method. A Lean proof still certifies its stated theorem (modulo the kernel and
imports), but the repository does not claim human review of the mathematics or the formalization
choices. The Comparator layer is the mechanism for checking the top-line statement against the
library proof.

## 5. Build practicalities

- The README warns that compiling the whole library can fail if Linux `vm.max_map_count` is too
  low; one workaround is building Lean with `-DMMAP=OFF`, and/or setting
  `GLIBC_TUNABLES=glibc.malloc.mmap_max=0:glibc.malloc.arena_max=1`.
- Build only a sub-library, e.g. `lake build OAI.Analysis` or a single module, rather than the
  whole `OAI` target. The dependency cones are enormous.
- Comparator workflow (from `ComparatorChallenges/README.md`): install `comparator`, `landrun`,
  `lean4export` on `PATH`; from `lean/`, run `lake update`, `lake exe cache get`, then
  `lake env comparator ComparatorChallenges/<Name>.json`.
- The `HodgeConjecture` library has its own source directory
  (`ComparatorChallenges/HodgeConjectureCMAbelianVarieties`) because it builds on the external
  `HodgeConjecture` project.

## 6. What this means for study

- Do **not** try to read the library linearly. Use the catalog → project → `Main.lean` path.
- Expect heterogeneous style: some projects are compact, some are generated at scale; external
  dependencies bring their own conventions.
- Treat the `docs/NNN.md` "Scope" paragraph as the contract: it often explicitly excludes the
  paper's main theorem or includes only a supporting lemma (e.g. `docs/027.md`, `docs/066.md`).
- The 225 `main_results` are curated; the library contains many more theorems. For recognition,
  the catalog + docs are the right resolution; for reuse, the declaration/file path is the entry
  point.

## 7. Open questions

- Which of the 35 dependencies are actually used by which discipline (import graph)?
- How many of the 225 main declarations have a matching `docs/NNN.md` entry? (Not one-to-one:
  248 docs, 225 main results, 464 comparator statements.)
- Are the `review.status: unchecked` and `automation: agent` fields reflected in any per-result
  metadata? Not in the current `formalization.yaml`.
