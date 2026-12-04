# P vs NP repository — Lean engineering and proof patterns

This note is about *how* the proofs are built: the data structures, the trusted checker, the
recurring proof shapes, and the performance devices. It complements the mathematical taxonomy in
`01-proof-techniques.md`.

## 1. Project pins and checker

- Lean: `leanprover/lean4:v4.36.0`.
- Mathlib: `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (the v4.36.0 release), pinned in
  `lean/lakefile.toml`.
- One library `PEqualNP`; one executable `checklemma` (the verifier half of
  `tools/check-lean.mjs`), plus `CheckerSuite` fixtures.
- `tools/check-lean.mjs` (version 4) builds the file, kernel-rechecks every project declaration the
  theorem rests on, checks the theorem against the recorded statement, rejects `sorry`, forbidden
  axioms and `native_decide`, and prints a `MANIFEST` with source hashes.

A proof file is at most 512 KiB and has one theorem named after its module. Helpers must live in
a namespace named after the module (`..._aux` allowed); only imports, `open`, the four limit
options, comments and the final theorem may stand outside it. No custom data types/instances; no
`#` commands, macros, strings, or `attribute` except `@[simp]`/`@[local simp]`.

The guard (`.github/scripts/outside-guard.mjs`) enforces the naming grammar: `L_[a-z0-9_]+`,
`R_[a-z0-9_]+_[1-9][0-9]{0,2}` (n = 1…999, no leading zeros), `V_...__k(0|[1-9][0-9]{0,3})`.
An `L_` file is judged by `check`, an `R_` by `reduce`, a `V_` by a run of kind `check`. A
top-level `namespace`, `section`, `mutual`, or any declaration outside the own-namespace block is
rejected; the largest accepted file is 521,051 bytes (99.4% of the 524,288-byte cap).

## 2. The circuit data structure

`Defs/CircuitLowerBounds.lean`:

```lean
inductive GateOp | and | or | not | mod (m : ℕ) | maj
structure Gate where
  op : GateOp
  inputs : List ℕ
structure Circuit where
  gates : List Gate
  output : ℕ
```

- `Circuit.wires C x` folds the gates over the input list; wire `j` is the value appended by gate
  `j`; a non-existent wire reads `false`.
- `Circuit.eval C x` is `(C.wires x).getD C.output false`.
- `Circuit.size` is `C.gates.length`.
- `SIZE` allows AND/OR/NOT fan-in ≤2; `Monotone2` allows only AND/OR fan-in ≤2.

`Defs/AndCountCircuit.lean` changes the cost model:

```lean
structure AndCountCircuit (n : ℕ) where
  size : ℕ
  leftVars : Fin size → Finset (Fin n)
  leftGates : Fin size → Finset (Fin size)
  rightVars : Fin size → Finset (Fin n)
  rightGates : Fin size → Finset (Fin size)
  outVars : Finset (Fin n)
  outGates : Finset (Fin size)
```

`sideTrue U B F i val` is "some variable of `B` is in `U`, or some earlier gate of `F` is true";
`gateValFuel` computes gates with fuel; `gateVal` uses `size` fuel. `WellFormed` says each side
reads only earlier gates. This is the normal form used by finite AND-count lower bounds: a gate
is the AND of two OR-sides; `size` is the **AND count**, OR is free. Only `WellFormed` circuits
are circuits; sides may be empty/overlap and the output may be a vertex. Every circuit is false at
`∅`. There is no 4-cycle condition (`MetaComplexity.L112`: 4-cycle edge function size 3, cover 2).

Do not conflate the cost models:

| Model | Where | Gates | Cost |
|---|---|---|---|
| `Circuit` | `Defs/CircuitLowerBounds` | AND/OR/NOT (and MOD/MAJ), fan-in unbounded | all gates |
| `FanInTwo` | `Defs/MetaComplexity` | AND/OR/NOT, fan-in ≤2 | all gates |
| `Monotone2` | `Defs/MetaComplexityLgpMono` | AND/OR, fan-in ≤2, constants/copies | all gates; NOT forbidden |
| `TopForm.IsAO2` | `Defs/TopForm` | AND/OR, exactly 2 inputs, no constants/copies | all gates |
| `Strict` | `Defs/MinimumComplex` | AND/OR on two distinct earlier wires, NOT on one | all gates |
| `AndCountCircuit` | `Defs/AndCountCircuit` | AND of two OR-sides | AND count; OR free |

## 3. Recurring proof shapes

### 3.1 `decide +kernel` finite verification

11,005 files use `decide +kernel` (619,074 occurrences); 3,015 files' last proof step is a
`decide` step (1,240 are a bare `· decide +kernel`). The pattern is:

```lean
set_option maxRecDepth 32768 in
set_option maxHeartbeats 0 in
theorem check : <decidable finite proposition> := by
  decide +kernel
```

`decide +kernel` evaluates in the kernel (not `native_decide`), so it is accepted by the checker.
Typical propositions: a finite graph/circuit has a property, a list of gates computes a given
truth table, a table of small cases is exhaustive. `maxRecDepth` values seen: 8192, 32768,
1000000; `maxHeartbeats 0` disables the heartbeat limit for the check.

### 3.2 `omega` arithmetic assembly

`omega` appears in 65.0% of `L_` files, 44.4% of `R_` and 60.2% of `V_`; it is usually the
final arithmetic assembly, not always the last line. The pattern: a combinatorial argument produces inequalities
`a ≤ b`, `x + c ≤ y`, etc.; `omega` closes the linear integer goal. It is used pervasively after
`rcases`/`obtain` and is the main reason many proofs are short.

### 3.3 Explicit witnesses

For upper bounds, the proof often builds a concrete gate list:

```lean
refine ⟨⟨gs, o⟩, ?monotone, ?size, ?eval⟩
```

and proves `eval` by `funext x` plus a fold lemma (`wf_snoc`, `eval_eq`, `V_read`). For graph/star
circuits, the gates are built from a cover list and an owner list; the invariant says the last
wire is the OR over processed owners.

### 3.4 `Finset`/`List` computation

- `Finset` is used for sets of vertices, gates, literals, edges, support; `ncard` is the
  set-cardinality used in statements.
- `List` is used for wires, clauses, derivations, gate lists, truth tables; `getD` gives a default
  for out-of-range indices, matching the circuit semantics.
- `List.foldl` is the universal evaluator (`wires`, `rvals`, `rvals` of `AndCount`), with
  `foldl_append`/`getD_append` lemmas to split at a gate.

### 3.5 `rcases`/`obtain`/`by_contra`

13,601 files use `rcases`; 11,217 use `obtain`; 8,961 use `by_contra`. The style is to destruct a
finite case split (`rcases op <;> ...`) or an existential witness, then close each branch by
`simp`, `omega`, or a named lemma. `push_neg`/`by_contra!` is common for lower bounds.

### 3.6 `simp`, `grind`, `aesop`

`simp` is everywhere (2.4M occurrences); `grind` is used in 3,062 files, often to discharge
typeclass/arithmetic side goals. `aesop` is rare (311 files). The code prefers small explicit
lemmas over a global `simp` set, because helpers must not leak instances/simp lemmas.

## 3.7 Statement/assembly split and definition pinning

Two house patterns are easy to misread:

- **`Stmt… : Prop` interfaces.** A helper defines a propositional interface and proves an assembly
  theorem `StmtA → StmtB → Result`; the corresponding `L` file discharges `StmtA`/`StmtB` with
  other checked lemmas. Examples: `ProofComplexity/Helpers/PhpFinal.php_not_poly` (discharged by
  `L017` with `L046`/`L047`), `LinKWire` (`StmtSimRefutation → …`), `LiftRankPlan`,
  `Hierarchy/Wall` (`KernelPSD → …`), `DegSizeArith.final_of_assembly`. A helper is not
  necessarily a conditional result; check whether an `L` file discharges it.
- **Definition pinning.** `ProofComplexity/L062`/`L070` prove that a rule-by-rule, index-based
  restatement of the Res(⊕) predicate is equivalent to `IsLinRefutation`; `L068`/`L069`
  re-record earlier lemmas under corrected titles. Because the checker reads the statement, these
  files guard against a definition change silently changing what a recorded theorem says.

## 4. The `ReadTwo` proof-tree machinery

`Defs/ReadTwo.lean` is a specialized language for read-twice AND/OR circuits on an incidence
relation:

- `wval`, `in0`/`in1`, `isAnd`/`isOr`, `andOn`.
- `orp C n a b`: an OR-only path from wire `a` to wire `b`.
- `Sk`: a skeleton (`lf v` or `nd j s t`); `ptv C n top s` validates it; `ptl` lists leaves.
- `tree2`: a read-2 tree for an incidence `(p,l)` with at least one AND, leaves only `p` or `l`,
  each read once or twice.
- `Has2`: every incidence has a read-2 tree.
- `Exs`/`Epp`: incidences with no read-2 tree having a big tight x-leaf.
- `fpl`: the incidence function `∃ p l, I p l ∧ z p ∧ z l`.

The mathematical use: read-2 trees are the combinatorial certificate that a circuit has enough
AND gates for an incidence; counting/covering arguments on `Exs`/`Epp` yield lower bounds. Many
`L_meta` proofs for projective planes/Singer graphs are stated in this language.

## 5. Edge ownership and star profiles

`Defs/EdgeOwnership.lean`:

- `pairInput u v : Fin n → Bool` is true exactly at `u` and `v`.
- `gateVal n C j x` is the value of gate `j` on input `x`.
- `cones n C`/`InCone n C i j`: gate `i` is strictly inside the cone of `j`.
- `Owns n C j u v`: `j` is an AND gate, true at `1_uv`, and no AND gate in its cone is true there.
- `HasStarProfile n G C`: every AND gate owns edges sharing a vertex.
- `EveryEdgeOwned n G C`: every edge is owned by some AND gate.

The key proof pattern: prove `EveryEdgeOwned` for any AND/OR circuit computing `graphFun G ∅`
(`Outside/L_meta_1599`), then use a star profile/matching argument to count AND gates. For a
perfect matching of size `ν`, each star owns at most one matching edge, so `ν ≤ nAnd`.

## 6. Circuit normalization and `AndCount` conversion

`Outside/L_meta_17473` contains a reusable **converter** from a `Monotone2` `Circuit` to an
`AndCountCircuit`:

- `Form n = Option (Finset (Fin n) × Finset ℕ)`: a side is `none` (constant true) or a pair of
  variables and earlier gate indices.
- `St n`: a list of side-forms and a list of `Rec n` records (left vars/gates, right vars/gates).
- `step`: an OR gate unions forms; an AND gate creates a new record; constants/copies are
  simplified.
- `toACC`: the resulting `AndCountCircuit`.
- `Inv U s`: the stored forms evaluate to the circuit's wires on input set `U`.
- `Convert` (in this file specialized to `n = 42`): for every `Monotone2` `C` with a false input,
  produces `D` with `D.size ≤ nAnd C` (the `Nat.card` of the AND gates) and
  `D.eval U = circuitFun C U` for all `U`.

`WellFormed` is preserved; `D.size` is exactly the number of non-simplified AND gates, at most
`nAnd C`. This is the bridge that lets a finite search over `AndCountCircuit`s prove a statement
about all `Monotone2` circuits.

## 7. Symmetry certificates in the 42-input projective-plane proof

`Outside/L_meta_17473`/`17475` are the template for a large finite lower bound:

1. Convert/normalize a `Monotone2` circuit to a `AndCountCircuit` `C` with
   `C.size ≤ nAnd`.
2. `Plane.ActiveNorm.normalizeSingleton` produces a normalized `S` with `outVars = ∅`, singleton
   gates false, disjoint sides, and no change to the function/size bound.
3. The `Plane` theorem is proved by a **reflection/orbit** argument:
   - `AdjEquiv e` is a graph automorphism of the 42-vertex incidence graph.
   - `SingleOrbit`, `PairOrbit`, `AllFive`, `TwoOrbit` reduce arbitrary single/pair/five-point
     configurations to a finite list of representatives.
   - `Stage`/`floor_one`/`floor_two`/`floor_three` prove lower bounds on the active graph by
     induction/transport; `Plane.Reflection.Stage.from_certified_orbits` (around line 4426) is
     the generic orbit-table lifter.
   - `root_cards`/`root_neigh` and base cases are `decide +kernel`.

   `L_meta_6782` is the compact version of the same idea: explicit permutation/inverse tables,
   chunked `decide +kernel` on all `42×42` pairs, and a lifter to `G ≃g G`. For the order-4
   plane, `Tt v` sends vertex `v` to `0` (a cyclic shift for points), and `St j` fixes point `0`
   and sends line `21+j` to line `22` when `j` is not in the difference set; these cover
   `SingleOrbit`/`PairOrbit`. `L_meta_6738` defines the canonical monotone→`AndCountCircuit`
   conversion interface; `L_meta_17473` re-proves it because imports are restricted.
4. The conclusion `Plane` gives `19 ≤ C.size` plus support inequalities:
   `support(v) + 16 ≤ size` and `support(p,l) + 14 ≤ size` for nonincident pairs.
5. `bound` combines `D.size ≤ nAnd C ≤ 18` with `19 ≤ D.size` to get a contradiction; `omega`
   closes.

This is "certified finite model checking modulo symmetry": a huge search is reduced to a small
number of orbits, the base cases are kernel computations, and the transport is a general lemma.

## 8. `AndCount`/`ReadTwo` performance devices

- `set_option maxRecDepth` / `maxHeartbeats` on the finite checks; `maxHeartbeats 0` for long
  kernel evaluations.
- The project uses `attribute [local grind]` in some files and explicit `simp only` elsewhere;
  helpers must not leak instances/simp lemmas.
- `List.getD`/`Finset.get` with explicit proofs, avoiding `simp` loops on large lists.
- `decide +kernel` on `Fin n`/`Finset` goals rather than `native_decide`.
- `omega` after `have` chains, not `linarith` for integers.
- `simp only` with explicit lemmas; `simp` at `*` is avoided in large proofs.

## 9. Writing a proof in this repository

1. Read the exact statement from the desk; it is read against `PEqualNP.Defs` only.
2. Import only the allowed modules; do not import `PEqualNP.Defs` if the desk did not allow it
   (usually it is allowed).
3. Put helpers in `namespace PEqualNP.Outside.L_<gap>`; the theorem is last, with full name.
4. Prefer a direct construction or a finite `decide +kernel` check; if the search is large,
   normalize and reduce by symmetry first.
5. Use `omega` for the final arithmetic; avoid `native_decide`, `sorry`, custom instances.
6. Run `tools/pnp.sh check <step>`; the checker is the only judge.

## 10. Quantitative shape of the corpus

From a full-text scan of the 17,306 `Outside` files:

- 17,290 contain exactly one textual `theorem PEqualNP.Outside.<stem>` at column 0; 14 are legacy
  files that declare the theorem inside `namespace PEqualNP.Outside`; 2 bundle several statements
  (`L_meta_537`, `L_meta_609`). All 3,723 `R_` files have exactly one declaration of any kind.
- 5,872 files are under 4 KiB (33.9%); 4,135 are over 2,048 lines (23.9%). The middle is thin:
  there is a large population of small finite checks and a smaller population of long reductions.
- 3,128 files have a `decide` tail and at most 128 lines: the “finite check” population.
- 13,808 files have a catalogue statement; median statement length 402 characters, p90 1,571
  (the 1,600 cap is a catalogue truncation).
- 17,183 files import `PEqualNP.Defs`; 6,387 also import `Mathlib`; only 98 import Mathlib modules
  alone.
- 14,815 distinct gap ids across `L_`/`R_`/`V_`; 1,170 gaps have more than one file; `meta_4071`
  has 8 files, the maximum.
- 99 files are at 512,000 bytes or more; the cap is 524,288 bytes. `L_meta_3340` is the largest at
  521,051 bytes (99.4% of the cap).

## 11. What is reusable

- The `Circuit`/`Gate`/`AndCountCircuit`/`ReadTwo`/`EdgeOwnership` definitions are a small
  library for formal circuit lower bounds.
- `Convert` (Circuit → AndCount) and `normalizeSingleton` are reusable normal-form bridges.
- `decide +kernel` + `set_option` is the standard trusted finite-search pattern.
- `AdjEquiv`/orbit transport is a reusable symmetry-reduction pattern.
- `LratEncoding` is a reusable CNF encoding for circuit-size UNSAT certificates. `L_meta_19337`
  is a 13-line shim that invokes `Library.LRAT.Floor301Cert`; it is the minimum viable proof
  file and shows how a value step reuses a library certificate.
- Reuse is concentrated: 17,183 of 17,306 `Outside` files import `PEqualNP.Defs`; only 98 import
  Mathlib modules alone. A proof usually re-proves its interfaces rather than importing a
  neighbour, because the import list is restricted.
- The `R_` cut format is a reusable way to split a hard theorem into independent children.
