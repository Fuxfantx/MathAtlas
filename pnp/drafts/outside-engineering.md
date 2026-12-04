# Outside: the proof engineering of `lean/PEqualNP/Outside/`

Draft for the P vs NP atlas. Repository `pequalnp-proofs`, HEAD `f323a947b` (2026-11-27, "L-meta-27719 (#41756)").
Scope: `lean/PEqualNP/Outside/` (17,306 `.lean` files, 1.20 GB, 20,341,780 lines), `notes/note-1-edge-function-exact-size.md`,
`methods/find/`, `tools/check-lean.mjs`. Indexes: `MathAtlas/pnp/lean-inventory.json`,
`theorem-catalog.json`, `outside-docstrings.md`. Paths are relative to `pequalnp-proofs/`. No web search; nothing in
the repository was modified.

**Reading status.** **[read]** = I opened the cited lines. **[counted]** = computed from the indexes or from one
full-text scan of all 17,306 files (substring counts, top-level-theorem regex, last non-comment line, option tokens).
**[inferred]** = my reading of code structure, not a claim the code makes. Read in full: `CONTRIBUTING.md`,
`README.md`, `tools/check-lean.mjs`, the rule sections of `.github/scripts/outside-guard.mjs` (lines 1–140, 360–545),
`L_meta_1599`, `L_meta_6782`, `R_meta_4504_1`, `V_meta_9507__k4`, and the note. Read in part (head, tail, outline,
selected lemmas): `L_meta_5274`, `L_meta_17473`, `L_meta_17567`, `L_meta_17881`, `L_meta_8545`,
`L_meta_16463`, `L_meta_17154`, `L_meta_10548`, `L_meta_1483`, `L_meta_1484`, `L_meta_614`, `L_meta_6738`,
`L_meta_609`, `R_meta_3364_1`.

---

## 1. The Outside workflow

### 1.1 One gap, one file, one theorem

The directory is a submission surface, not a library. Each file answers exactly one posted "gap" (one Lean statement
published by a desk service) and is named after it: `L_<gap>.lean` for a proof or refutation, `R_<gap>_<n>.lean`
for a reduction (a "cut", `n` = 1…999), `V_<gap>__k<k>.lean` for a claim that a value step's value is `k`
**[read]** (`outside-guard.mjs:16–27, 42–54`; `CONTRIBUTING.md:10–12`). Regexes enforce the grammar; a `V_` file is
judged only by kind `check`, an `R_` file only by `reduce`, and an `L_` file never by `reduce`
(`outside-guard.mjs:43–63`).

The theorem is named after the module (`.../L_gct_101.lean` → `PEqualNP.Outside.L_gct_101`), stands at the top
level with its full name, last in the file. Helpers go
above it inside one namespace block named after the module, or `<module>_aux`; the guard's own-namespace walker
enforces this line by line, and rejects a top-level `namespace`, `section`, `mutual` or any other declaration
(`outside-guard.mjs:438–535`; `CONTRIBUTING.md:24–37`) **[read]**.

**[counted]** 17,290 of 17,306 files contain exactly one textual `theorem PEqualNP.Outside.<stem>` at column 0. The
14 exceptions predate the rule: 13 declare it inside `namespace PEqualNP.Outside` (e.g. `L_meta_614.lean`), one
(`L_meta_168.lean`) after a helper namespace. Two files bundle statements: `L_meta_537.lean` proves `L-meta-168`,
`L-meta-169` and `L-meta-537`; `L_meta_609.lean` (5,146 lines, 200+ helpers) holds three. Every one of the 3,723
`R_` files has exactly one declaration line.

### 1.2 What a file may contain

**[read]** (`CONTRIBUTING.md`; `outside-guard.mjs`):

1. **One file per pull request**, added, plain (`100644`), UTF-8, at most **512 KiB**
   (`MAX_BYTES = 512*1024`, `outside-guard.mjs:67, 127`).
2. **Imports**: only `Mathlib`, Mathlib modules, and the project modules listed for that gap; no `import` word after
   the import block, comments included; at most 16 outside-written modules through the closure
   (`outside-guard.mjs:314–350, 569, 626`).
3. **Plain-file rules**: nothing that runs at build time (`initialize`, `#` commands, `macro`, `syntax`, `notation`,
   `elab`, `attribute`, `native_decide`, `bv_decide`), no string literals, no `axiom`/`opaque`/`unsafe`/`partial`/
   `sorry`/`admit`; only `@[simp]`, `@[local simp]`; only the options `maxRecDepth`, `maxHeartbeats`, `synthInstance.maxSize`, `synthInstance.maxHeartbeats`, each as
   `set_option <name> <n> in` directly above the declaration (`outside-guard.mjs:375–435`; `CONTRIBUTING.md:48–67`).
4. **Use Mathlib's types**: a file with its own data type or instance waits for a person (`CONTRIBUTING.md:66–67`).

The forbidden-word list is a name filter, not a safety proof; the guard says the real containment is the sandbox
plus the checker (`outside-guard.mjs:360–372`).

### 1.3 What the checker proves

`tools/check-lean.mjs` is the only thing that marks a lemma checked **[read]**. It accepts only if: (1) the file
builds in the pinned environment (`lean-toolchain`, `lake-manifest.json`), as does `PEqualNP.Defs`; (2) a separately
built verifier (`lean/CheckLemma.lean`) re-checks with the kernel every project declaration the theorem rests on;
(3) no `sorry` and no axiom outside `propext`, `Classical.choice`, `Quot.sound` — this is what excludes
`native_decide` at kernel level, independently of the token ban; (4) the theorem proves **exactly the recorded
statement**, read against pinned Mathlib and `PEqualNP.Defs` "and nothing else of this project, whatever the file
imports"; (5) for `reduce`, the theorem is
`T1 → ... → Tk → S` with `2 ≤ k ≤ 4`, non-dependent arrows, `S` structurally the recorded statement, each `Ti` closed,
distinct, not `S`, not `False`, and the file declares nothing else. Each child is printed as one `CHILD <i> <text>`
line and refused for string/name literals, meta constants, metadata, >2,000 characters, `S` as subterm, or
`decide`-false (`check-lean.mjs:6–27`).

On acceptance it prints `MANIFEST {"rests_on":[...],"defs":[...]}` with sha256 of every source module rested on and
every module of the definitions root (`check-lean.mjs:218–231`). Exit `1` is REJECTED (a verdict), `3` CHECKER FAULT
(says nothing about the proof), `137` killed for memory (`check-lean.mjs:27–32, 174–187`). The judged tree's
`lakefile.toml`, manifest and toolchain must match its commit, and the verifier binary is hashed before and after the
build (`check-lean.mjs:101–114, 156–196`).

### 1.4 Consequences that shape every proof

- **The statement is data.** Posted statements are pretty-printed Lean with names `x1, x2, …` and local definitions
  written as `have` inside the proposition (`L_meta_17567.lean:4591`). **[counted]** 986 of 13,808 catalogued
  statements contain such a `have`; median statement 402 characters, p90 1,571.
- **No importing your own helpers.** `L_meta_1483.lean:5–40` explains that it is an instance of `L-meta-614` but
  "Outside files may bring in only `Mathlib` and `PEqualNP.Defs`, so the merged proof is copied here in full".
- **The cap is nearly binding.** **[counted]** largest file `L_meta_3340.lean` at 521,051 bytes = 99.4% of 524,288;
  99 files ≥ 512,000 bytes, none above.

---

## 2. Proof-engineering patterns

### 2.1 Kernel finite verification

`decide` closes decidable goals by evaluation; `decide +kernel` forces the kernel reducer, so the proof term is
checked by the same kernel and no compiled evaluator or reduction axiom enters. **[counted]** 619,074 occurrences of
`decide +kernel` in 11,005 files (63.6%): 77.1% of `L_`, 94.4% of `V_`, 12.7% of `R_`; average 46 per `L_` file.
Three sub-patterns:

- **Chunking.** `L_meta_6782.lean:217–243` checks `T0…T6` over `List.range' 0 6` … `36 6` and `S0…S2` over 7-element
  ranges, then `Tall`/`Sall` glue with `List.range 42 = … ++ …` and `List.all_eq_true` **[read]**.
- **Tables + lifter.** The same file defines `isPerm`/`isHom` as `Bool` checks on permutation lists, proves
  `perm_facts`/`hom_facts` by `simp only [...] at h`, then builds `G ≃g G` (`mk`) with `map_rel_iff'` discharged by
  rewriting (`L_meta_6782.lean:28–72`).
- **Certificate checking.** `V_meta_9507__k4.lean:88` is `checkW_sound F kk 11 pw (by decide +kernel)`: a hex-packed
  LRAT-style refutation checked by kernel evaluation.

### 2.2 Option discipline

Limits are per declaration; file-global limits are refused (`outside-guard.mjs:426–428`). **[counted]** 6,597 files
(38.1%) raise `maxRecDepth` (310,365 occurrences), 6,507 raise `maxHeartbeats` (291,334), 65 touch
`synthInstance.maxSize`; `L_meta_8973.lean` alone has 1,606 `maxRecDepth` lines. Extremes: `V_meta_9507__k4.lean:85–86`
uses `maxRecDepth 1000000` and `maxHeartbeats 0`; `L_meta_1483.lean:1042` uses `synthInstance.maxSize 10000`
**[read]**.

### 2.3 Arithmetic and case analysis

**[counted]** in `L_` files: `omega` 65.0% (≈59 per file), `by_contra` 57.0%, `interval_cases` 25.2%, `grind` 22.6%,
`linarith`/`nlinarith` 3.3%/2.6%, `aesop` 2.3%. The endgame is `omega` after a `Nat.find`/`Finset.card` argument:
`L_meta_1599.lean:229–235` takes `Nat.find` of the first true AND gate; `L_meta_1483.lean:1068` closes with `omega`
after `step614`. `by_contra` is structural, not decorative: `L_meta_1599.lean:196–228` assumes no AND gate is true on
the pair input, derives that the output needs a single true input (`single`), and contradicts looplessness **[read]**.

### 2.4 Normalization, relabeling, gate elimination

Lower bounds need a canonical circuit, so a "Section 1" of a large file is often a self-contained normalizer:
`L_meta_10528.lean:1` is titled "Section 1: Self-contained circuit simplification, relabeling, and gate elimination";
`L_meta_659`, `L_meta_27469` open the same way **[read]**. `L_meta_17881.lean` is the model: `shiftW`/`unshiftW`/
`shiftGate`/`unshiftG` (`:11–20`) renumber around a deleted wire, `delDead` (`:23`) erases the gate,
`delDead_size`/`_length`/`_gateAt`/`_readsBack` (`:32–57`) are the structural lemmas, and the semantic transport is
proved for an **arbitrary carrier** `α` via `evalStep`/`foldl_evalStep_*` (`:75–195`) so it applies to `Bool` and to
packed `Nat` values alike; `andCount_delete : nAnd C ≤ nAnd (delDead n k C) + 1` (`:366`) is the counting payoff.
`L_meta_7889` removes the unique reader of input zero; `L_meta_27719` writes the normal form into the statement.

### 2.5 `AndCountCircuit`: conversion and normalization

`AndCountCircuit n` has `WellFormed`, `Computes`, `outVars`, `leftVars`/`rightVars`, `outGates`, and `gateVal` on a
`Finset (Fin n)` of true variables. `L_meta_6738.lean` proves a monotone fan-in-two circuit becomes an AND-count
circuit on `n+1` variables (the last always true) with `size ≤ #AND gates` and the same function. `L_meta_17473.lean`
re-proves it in-file as `Convert` (`:401`) because it may not import it, tracking each wire as
`Form n = Option (Finset (Fin n) × Finset ℕ)` — a variable set plus a set of earlier AND gates whose OR is the wire —
with an invariant `Inv` and `eval_eq`/`wf` lemmas (`:8–397`) **[read]**.

### 2.6 Symmetry and orbit certificates

`L_meta_6782.lean` shows the primitive: the order-4 plane graph on 42 vertices (points 0–20, lines 21–41, difference
set `{0,5,7,17,20} mod 21`), 42-row `Tt` and 21-row `St` permutation tables with inverses, `Tok`/`Sok` checks
(`:212–215`), chunked kernel checks, a 21×21 `pairOK` table, then `partA` (vertex-transitivity) and `partB` (every
non-incident pair maps to `(0,22)`) **[read]**. `L_meta_17473.lean` abstracts it: `Plane.Reflection.Stage.from_certified_orbits`
(`:4426`) takes `SingleOrbit`, `PairOrbit`, `AllFive` and returns the counting theorem; `singleEquiv` (`:4660`),
`allFive` (`:4769`), `pairAll` (`:4775`) are finite instances, and `Plane` (`:4785`) is the application. Symmetry
becomes a table plus a parametric theorem.

### 2.7 Reflection: `List`, `Finset`, `BitVec`

Three styles: `Finset`/`List` as object language (`L_meta_5274.lean:339` proves `Qof_inj`, the injection of 130
shifted quadrangles into `Finset (Fin 13)`); `BitVec` as truth table (`L_meta_16463.lean:101–107`: `W := BitVec 60`,
`ops x y = [x &&& y, x ||| y, x &&& ~~~y, y &&& ~~~x]`, `sep`, `cuts`); wide `BitVec` as atlas key
(`L_meta_10548.lean:12`: `Sig := BitVec 512`, with `Live` and `checkRow` at `:1968`) **[read]**. In each, a
`Bool` checker is proved sound and complete, then run by kernel.

### 2.8 Computed certificates: `solve (fullBound ...)`

**[counted]** 421 files end with a `solve (...)` application (214 `fullBound alls0 …`, 202 `fullBound allgb`). In
`L_meta_10548.lean`: `bound0…bound6` are `Complete gNAtlas` theorems by `decide +kernel`; `fullBound` (`:3520`)
assembles seven `Slice` certificates into `Lower true fullRoots fullWord 11`; `solve` (`:3596`) eliminates the
remaining NOT gates and returns a normalized circuit, so the main theorem is one application **[read]**. `V_` files
are the purest form: upper witness circuit plus a refutation of the smaller-size SAT encoding.

---

## 3. Case studies

**3.1 `L_meta_5274` — fooling-set injection and sensitivity** (47,310 B, 1,056 lines). For a fan-in-two AND/OR
circuit on 26 inputs accepting every incident point-line pair of the Singer difference set on 13 points and rejecting
every quadrangle, `8 ≤ nAnd C ∧ 18 ≤ nOr C` **[read]**. AND: 10 base quadrangles × 13 shifts give 130 rejecting
inputs, mapped to Boolean profiles on AND gates (`Φ`, `:547`); injectivity (`Qof_inj`, `:339`) gives `130 ≤ 2^nAnd`,
so `nAnd ≥ 8` since `2^7 = 128 < 130`. OR: a fixed rejecting input with 19 false coordinates (`S0_card`, `:917`) has
all of them sensitive at the output (`hS0_sub`, `:927`), and OR gates are counted. Engineering: wire semantics `wv`,
selector layer `evSel`/`pickOf`, sensitivity operator `sens`, generic DAG bound `dag_expand_ub` (`:717`). Reuse: the
"inject into gate profiles, count `2^k`" template and the `sens` invariant.

**3.2 `L_meta_17473` / `L_meta_17475` — AndCount + certified orbits, instantiated twice** (200,972 B, 4,850 lines
each). For a monotone circuit on 42 inputs computing the order-4 plane incidence graph, 11–14 AND gates (`17473`) or
15–18 (`17475`) force at least 21 **[read]**. Convert to `AndCountCircuit`, normalize singletons, apply the floor
theorem `Plane` (`:4785`): a well-formed circuit for the plane with `outVars = ∅`, no constant-true singleton gate,
disjoint sides and size ≤ 20 has size ≥ 19 plus two read-counting bounds; then `bound` (`:4814`) gives `False` for
≤ 18 ANDs. **[counted]** the two files differ in 49 of 4,850 lines (namespace suffix and thresholds) — one template,
two ranges. Reuse: split a strong theorem into weak posted statements; `from_certified_orbits` for any
vertex-transitive structure.

**3.3 `L_meta_17567` — the floor plus a structural witness** (191,331 B, 4,613 lines). Under the same hypotheses, it
also produces a non-output gate `k` and a 6-element set of plane edges that `k` reads and no output gate reads, with
`k` reaching an output along gates true on the edge **[read]**. `Floor.floor_certificate` (`:4328`) is the numeric
theorem (same statement as `Plane`); `Origins.residual_path_witness` (`:4567`) is the witness, using
`Finset.exists_subset_card_eq` and `Relation.ReflTransGen`. Reuse: separate "numeric floor" from "structural
witness"; `ReflTransGen` is the corpus's way to say "this gate feeds that output".

**3.4 `L_meta_17881` — deleting a dead gate** (19,674 B, 431 lines). From a circuit with an unread input and a gate
model, produce a circuit one gate smaller computing the same function after renumbering, with AND count increasing by
at most one **[read]**. The generic `evalStep` transport (§2.4), `exists_unread` (`:295`), `packed_eq` (`:346`) and
`andCount_delete` (`:366`) make it the most reusable circuit-surgery file in the corpus.

**3.5 `L_meta_8545` — an explicit cover circuit with a star profile** (21,713 B, 463 lines). Every graph `G` has a
monotone circuit of size ≤ `|E| + τ(G) − 1` computing the edge function with `HasStarProfile` **[read]**. Take a
minimum cover `C`; for each `c` OR the neighbours not already handled, AND with `x_c`, OR the terms. The functional
layer `V fs x = List.ofFn x ++ fs.map (· x)`, `Sem`, `Val` (`:21–28`) with `val_ext`/`val_congr`/`val_new` makes the
construction compositional; the final proof is `funext x`, rewrite with the semantics, then `omega` from `sumN_le`
(`:327`). Reuse: upper and lower bounds meet on a shared vocabulary (`HasStarProfile`).

**3.6 `L_meta_1599` — every edge owned** (11,142 B, 236 lines). If an AND/OR-only circuit computes the edge function
of `G`, every edge has a gate true exactly on its two endpoints **[read]**. Fix `uv` and the input true only there;
if no AND gate is true, induction on the wire index (`single`, `:159`) forces a single true input, contradicting
looplessness; otherwise take the first true AND gate (`Nat.find`, `:229`) and use `Nat.find_min`. Reuse: the
"first gate that becomes true" bridge from semantics to structure.

**3.7 `L_meta_6782` — automorphisms by table** (28,283 B, 309 lines). See §2.6: a group action can be *data*; the
42×42 work is chunked `decide +kernel`, and the final theorem is `exact ⟨partA, partB⟩`.

**3.8 `L_meta_16463` — reflective search over 60-bit tables** (318,860 B, 6,093 lines). If a particular 6-input
function (a 60-bit constant) has a circuit of size `s`, it has a monotone one of size ≤ `s` **[read]**. Wires are
`BitVec 60` truth tables; `live`/`build` state "the available set builds the goal in `k` steps"; `optimized` and
`search` (`:242`, `:299`) are `Bool` procedures with completeness theorems (`optimized_complete`, `search_complete`,
`:265`, `:303`); `compile` (`:450`) turns a circuit into the reachability statement; `sample_rows` (`:501`) and
`bound_from_impossible` (`:505`) close the instance. 5,085 outline entries, `maxRecDepth 32000`, `maxHeartbeats 0`.
Reuse: the hand-written solver architecture — checker, soundness, completeness, concrete run.

**3.9 `L_meta_17154` — circuit → `BDag` + potential function** (146,414 B, 3,004 lines). Any representation of the
directed cycle relation (`v = u` or `v = u+1 mod n`) needs `2n − 1 + (n+2)/4` **[read]**. Compile to
`BDag = List (Bool × ℕ × ℕ)` on `2n` wires, evaluate on one-hot `oneEach u v`, reduce to `ReprSub` (`:1744`), then
run a potential argument: `NoShortRun`, `starts`, `phi` (`:216–223`), `four_mul_starts_le`, trimming steps, induction
on `|S|` with `card_ge_four_of_nonempty`, closing by `omega`. `compile_monotone2` (`:883`) is the only circuit-facing
lemma; after it the file is pure combinatorics. Reuse: the potential-on-a-cycle template and the `BDag` abstraction.

**3.10 `V_meta_9507__k4` — exact value by certificate** (17,976 B, 108 lines). `HasCircuitSize 4 f 4 ∧ ∀ t,
HasCircuitSize 4 f t → 4 ≤ t` **[read]**. Upper: an explicit 4-gate circuit (`:7`). Lower: refute the SAT encoding of
"size ≤ 3" — `FormulaSat (enc2 4 3 gg rows)` is false by an LRAT-style certificate (`kw`, `pw`, `:17–83`) checked by
`checkW_sound` (`:88`); from a hypothetical size-`t` circuit, `valid_ofCirc` builds a model, `exists_nf2` normalizes,
`enc2_sat` yields a satisfying assignment (`:92–102`). Two hex literals hold the certificate; the proof is five lines.
Reuse: value steps = upper witness + kernel-checked unsatisfiability, which is how 354 `V_` files claim exact sizes
without native code.

**3.11 `R_meta_4504_1` — a three-way cut** (4,962 B, 44 lines). Given three child theorems — no monotone 13-gate
circuit; no circuit whose NOT gates all read inputs; no circuit with a NOT gate reading a gate — conclude
`¬ HasCircuitSize 8 f 13` for the Petersen-minus-vertex edge function **[read]**. `by_cases` twice, `funext` to turn
`circuitFun` into the literal function, apply the hypothesis. Children are the same statement plus one structural
hypothesis, so each becomes a new gap. `R_meta_3364_1` (17,506 B, 319 lines) scales this up: three children, two of
them about projective planes of order `q ≥ 199`, still one declaration.

**3.12 `L_meta_1483` — an instantiation file** (44,442 B, 1,071 lines). Heawood's edge function needs 20 gates: a
direct instance of `n + τ ≤ size + 1` at `n = 14`, `τ = 7` **[read]**. The graph hypotheses are discharged by
`decide`/`decide +kernel` (`hdegree` `:965`, `htwins` `:1040`, `hadj` `:1046`). Because `L_meta_614` cannot be
imported, `step614` (`:795`) and its machinery are copied in (1,000 lines) and 60 lines instantiate them.

---

## 4. Quantitative patterns

### 4.1 Families

**[counted]** Bytes and physical lines; "family" is the filename prefix.

| Family | Files | Median B | p90 B | Max B | Median lines | p90 lines | Total lines |
|---|---:|---:|---:|---:|---:|---:|---:|
| `L_meta` | 12,643 | 26,337 | 243,965 | 521,051 | 568 | 4,188 | 19,135,539 |
| `R_meta` | 3,723 | 5,135 | 15,271 | 302,323 | 41 | 263 | 445,168 |
| `V_meta` | 354 | 134,208 | 258,948 | 504,867 | 554 | 2,524 | 315,818 |
| `L_lib` | 358 | 14,675 | 57,206 | 182,504 | 336 | 1,247 | 191,451 |
| `L_pcx` | 126 | 44,153 | 122,078 | 475,345 | 874 | 2,661 | 163,523 |
| `L_gct` | 65 | 13,193 | 54,241 | 471,762 | 290 | 1,027 | 32,398 |
| `L_clb` | 37 | 61,029 | 139,856 | 202,731 | 1,287 | 2,756 | 57,883 |
| **All** | **17,306** | **10,602** | **220,391** | **521,051** | **188** | **3,930** | **20,341,780** |

The distribution is bimodal, not log-normal: 5,872 files under 4 KiB (certificates, cuts, shims such as
`L_meta_19337.lean`, 523 B / 13 lines), 4,135 over 2,048 lines (structural lower bounds). `V_` files look large but
are mostly data: `V_meta_9507__k4` is 18 KB in 108 lines; the median `V_` is 134 KB of hex certificate.

### 4.2 Proof tails

**[counted]** Last non-comment line, exact string (10,650 distinct tails):

| Tail | Files |
|---|---:|
| `· decide +kernel` | 1,240 |
| `omega` | 920 |
| `exact ⟨witness, witnessFit, by decide, by decide +kernel⟩` | 226 |
| `solve (fullBound alls0 alls1 alls2 alls3 alls4 alls5 allgb)` | 214 |
| `solve (fullBound allgb)` | 202 |
| `· decide` | 164 |
| `· exact (hasNot ⟨g, hg, h⟩).elim` | 163 |
| `· exact False.elim (hnot ⟨g, hg, h⟩)` | 154 |
| `R0.main` | 146 |

Two regimes: kernel-check tails (`decide`, `decide +kernel`, `solve (...)`) and reduction tails (`omega`, an
elimination, a named main lemma) — the first in small files, the second in large ones. Files with a `decide` tail
and ≤128 lines: 3,128; files over 2,048 lines: 4,135; the middle is thin.

### 4.3 Features, options, imports

**[counted]** Presence by family:

| Feature | `L_` (13,229) | `R_` (3,723) | `V_` (354) |
|---|---:|---:|---:|
| `decide +kernel` | 77.1% | 12.7% | 94.4% |
| `omega` | 65.0% | 44.4% | 60.2% |
| `by_contra` | 57.0% | 24.9% | 60.2% |
| `interval_cases` | 25.2% | 1.3% | 15.8% |
| `grind` | 22.6% | 0.2% | 16.9% |
| `Finset` | 54.9% | 58.2% | 6.2% |

Averages per `L_` file: 46.2 `decide +kernel`, 58.9 `omega`, 77.1 `Finset`; per `R_` file: 0.43 / 6.6 / 11.6.

Imports: 17,183 files (99.3%) import `PEqualNP.Defs`; 6,387 also import `Mathlib`; only 98 import Mathlib modules
alone. Beyond `Defs`, the most-imported project modules are `PEqualNP.Library.LRAT.LinkN2` (259 files) and
`...LRAT.Floor301Cert` (through shims like `L_meta_19337`): the definition root is universal, a few LRAT helpers
serve the value steps.

Gap accounting: 14,815 distinct gap ids; 1,170 gaps have more than one file (an `L_` proof and an `R_` cut, or
several `R_` numbers). `meta_4071` has 8 files.

### 4.4 Statements

13,808 files have a catalogue statement: median 402 characters, p90 1,571, max exactly 1,600 — a catalogue
truncation, not a property of the statements **[inferred]**. 10,894 begin with `∀`, 9,771 contain `∃`, 7,832 mention
`List.ofFn`, 1,750 `Finset`, 461 `SimpleGraph`, 986 a local `have`; 3,674 exceed 1,000 characters.

**Caveat.** The catalogue lists 18,610 `.lean` files, matching disk exactly, including all 17,306 Outside files; but
`CheckLemma.lean` is 30,349 B on disk versus 30,131 B in the inventory — a small drift outside Outside. All Outside
counts are HEAD-accurate.

---

## 5. What the corpus teaches

1. **Submission discipline is a proof-engineering technology.** One theorem, one file, one namespace, a 512 KiB cap
   and a fixed import list yield 17k independently checkable units with no dependency graph — at the price of
   duplication (`L_meta_1483` copies 1,000 lines; `L_meta_17473` re-proves `L_meta_6738`'s conversion).
2. **The kernel is the workhorse.** 619,074 kernel evaluations in 11,005 files, plus 310k recursion-depth and 291k
   heartbeat bumps; the corpus prefers a checked computation to a clever tactic proof.
3. **Interfaces matter more than proofs.** `HasStarProfile`, `AndCountCircuit`, `ReprSub`, `Lower`, `Live`,
   `from_certified_orbits` let independently written files combine. When a helper cannot be imported, the file
   re-proves the *interface*, not the whole theory.
4. **Finite structure is handled by certified symmetry.** Orbit tables plus chunked `decide +kernel` replace 42×42
   case analyses; that is what makes the projective-plane results feasible.
5. **Cuts are cheap, proofs are expensive.** A cut is a 41-line one-declaration implication whose hypotheses are
   substantial theorems; the strategy is to move all mathematics into the children.

---

## 6. Representative files and what they teach

Sizes are bytes / lines; all paths under `lean/PEqualNP/Outside/`.

| File | Size / lines | What it teaches |
|---|---|---|
| `L_meta_5274.lean` | 47,310 / 1,056 | Injection `130 ≤ 2^nAnd`; sensitivity count for OR; `Qof_inj`, `sens`, `dag_expand_ub` |
| `L_meta_17473.lean` | 200,972 / 4,850 | `AndCountCircuit` conversion + certified orbits, range 11–14 |
| `L_meta_17475.lean` | 200,972 / 4,850 | Same template at 15–18; 49 of 4,850 lines differ |
| `L_meta_17567.lean` | 191,331 / 4,613 | Numeric floor + 6-edge structural witness (`residual_path_witness`) |
| `L_meta_17881.lean` | 19,674 / 431 | Dead-gate deletion, explicit renumbering, semantics-generic `evalStep` |
| `L_meta_8545.lean` | 21,713 / 463 | Star-profile cover circuit of size `#E + τ − 1`; `Sem`/`Val` layer |
| `L_meta_1599.lean` | 11,142 / 236 | First-true-AND minimality; every edge owned; `wf`/`take` toolkit |
| `L_meta_6782.lean` | 28,283 / 309 | Automorphism tables + chunked `decide +kernel` + lifter to `G ≃g G` |
| `L_meta_16463.lean` | 318,860 / 6,093 | Reflective `BitVec 60` search; soundness, completeness, concrete run |
| `L_meta_10548.lean` | 266,776 / 3,598 | `Sig = BitVec 512` model, `Atlas`/`checkRow`, `solve (fullBound …)` |
| `L_meta_17154.lean` | 146,414 / 3,004 | Circuit → `BDag` compilation + potential function on cycles |
| `L_meta_1483.lean` | 44,442 / 1,071 | Instantiation of `L-meta-614`; inline port under import isolation |
| `L_meta_614.lean` | 33,641 / 802 | The reusable `n + τ ≤ size + 1` bound; legacy namespace shape |
| `L_meta_6738.lean` | 21,329 / 480 | Canonical monotone → `AndCountCircuit` conversion interface |
| `L_meta_609.lean` | 222,079 / 5,146 | Legacy bundle: 200+ helpers, three statements |
| `L_meta_537.lean` | 239,355 / 5,089 | Legacy multi-gap file (`L-meta-168`, `-169`, `-537`) |
| `L_meta_19337.lean` | 523 / 13 | Shim invoking `Library.LRAT.Floor301Cert`; minimum viable submission |
| `L_meta_1484.lean` | 44,769 / 1,079 | Plane of order 3: 38 gates; second `L-meta-614` instantiation |
| `L_lib_722.lean` | 32,484 / 803 | Toolkit: circuit evaluation one gate at a time |
| `L_gct_109.lean` | 26,384 / 348 | Algebraic bound: doubly centred 3×3 permanents, `finrank ≤ 1` |
| `L_clb_042.lean` | 22,955 / 508 | de Bruijn reachability circuit, `3·n·4^w + 2^w + 2` gates |
| `V_meta_9507__k4.lean` | 17,976 / 108 | Value step: 4-gate circuit + LRAT certificate refuting size ≤ 3 |
| `V_meta_9718__k6.lean` | 504,867 / 2,316 | Largest value certificate; hex data dominates the file |
| `R_meta_4504_1.lean` | 4,962 / 44 | Three-way cut on NOT-gate structure; children are the new gaps |
| `R_meta_3364_1.lean` | 17,506 / 319 | Large cut: three projective-plane children, one declaration |
