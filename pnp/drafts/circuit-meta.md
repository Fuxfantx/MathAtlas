# Circuit lower bounds and meta-complexity (`pequalnp-proofs`, HEAD `f323a947b`)

Draft chapter. Scope: the eight `Defs` files named in the brief, plus the directories
`lean/PEqualNP/CircuitLowerBounds/` (28 row files `L###.lean`, 42 helper modules) and
`lean/PEqualNP/MetaComplexity/` (132 row files, 299 helper modules, 1 `LGP/` file). For scale:
the repository has 18,610 `.lean` files, of which 17,306 are one-theorem `Outside/` proofs; the
two directories here are the small, hand-curated "circuit wing" that those outside rows are
stated against. `Defs/` has 86 files.

Evidence discipline used below. Three levels are kept apart: (i) **module docstring** — the
author's claim, occasionally stale; (ii) **theorem statement** — what is actually quantified;
(iii) **proof body** — the mechanism, read for about fifteen files and sampled elsewhere. I did
not run `lake build`; "proved" here means "the file carries a closed proof term and the project's
checker (`lean/CheckLemma.lean`, `tools/check-lean.mjs`) is the authority", not that I replayed
the kernel. The repository's own contract (`README.md`) is: no `sorry`, no `native_decide`, only
`propext` / `Classical.choice` / `Quot.sound`.

Two navigation traps worth fixing up front.

- Row ids are **per program**, so `L005` is ambiguous: `PEqualNP.CircuitLowerBounds.L005` is "some
  language is not in P/poly", while `PEqualNP.MetaComplexity.L005` is "P ⊆ P/poly". Always qualify.
  Local numbering is also sparse (no `L009`–`L011`, `L013` in `CircuitLowerBounds`), because ids are
  desk statement ids, not file indices.
- A docstring saying "helper module, proofs only, no statement may use it" is a **status
  convention**, not a claim of unimportance: `Helpers/Approx.lean` and `Helpers/Count.lean` both
  carry that boilerplate and both are load-bearing for recorded rows (`L007`, `L008`, `L032`,
  `L005`).

---

## 1. The circuit model and its cost measures

### 1.1 Root semantics

`lean/PEqualNP/Defs/CircuitLowerBounds.lean` defines the only circuit type the fleet uses, as a
straight-line program (the module says the pinned Mathlib has no Boolean circuits):

- `GateOp` = `and | or | not | mod (m : ℕ) | maj`; `GateOp.eval` gives AND = `List.all id`
  (empty ⇒ `true`), OR = `List.any id` (empty ⇒ `false`), NOT = negation of `headD false`
  (empty ⇒ `true`), `mod m` = "count of trues divisible by `m`", `maj` = `length ≤ 2 * count true`
  ("at least half").
- `Gate` = operation + `List ℕ` of wire indices, repetitions allowed, fan-in unbounded.
- `Circuit` = `gates : List Gate` + `output : ℕ`. Gate `j` produces wire `n + j`; `Circuit.wires`
  is a `foldl` appending one bit per gate; `Circuit.eval` reads `getD output false`, so a wire that
  does not exist yet reads `false`. Acyclicity is by construction: a gate can only name wires that
  exist when it is evaluated (a forward reference silently reads `false`, it does not error).
- `Circuit.size = gates.length` (inputs free). `Circuit.depths`/`Circuit.depth` compute
  `1 + max` over the wires a gate reads, with input wires at depth `0` and missing wires at `0`;
  **every** gate counts, NOT included.
- `Circuit.Decides C L n` is the per-length correctness predicate.

Classes are then cheap: `SIZE s` (basis `{and,or,not}`, per-gate fan-in ≤ 2, `size ≤ s n`, one
circuit per length, no uniformity), `PPoly` (some `Polynomial ℕ` bound), `SizeDepth B s d` (gates
from `B`, arity ≤ `s n`, size ≤ `s n`, depth ≤ `d`), and `AC0`, `AC0Mod m`, `ACC0`, `TC0` built
from it. `THRTHR s` is the depth-two threshold class as *data*: `k ≤ s n` bottom gates with
integer weights `Fin k → Fin n → ℤ`, thresholds, top weights and top threshold; the docstring notes
negative weights simulate negation, so no NOT gate is needed. `ThrCircuit` (weights/threshold/top
as lists), `ThrCircuit.Satisfiable`, `satCount`, and the self-delimiting codes `encodeNat`,
`encodeInt`, `encodeList`, `encodeThr` exist so that counting and machine statements can speak
about "the circuit as a string".

Two machine-facing predicates are defined here rather than in the library: `DecidableWithin`
(some machine decides `S` within `T a` steps, where the bound may depend on the input, unlike
`PEqualNP.Library.DecidableInTime`), and `ComputableWithin` (same for a function). These are the
hooks used by the meta-complexity rows.

### 1.2 Seven cost measures, and why they are not interchangeable

| Measure | Where | What is counted | What is free / excluded |
|---|---|---|---|
| `Circuit.size` | `Defs/CircuitLowerBounds.lean` | all gates | inputs; fan-in unbounded unless a class says otherwise |
| `HasCircuitSize n f s` + `FanInTwo` | `Defs/MetaComplexity.lean` | all AND/OR/NOT gates, fan-in ≤ 2 | inputs; constants allowed (0-input AND = `true`) |
| `Monotone2` | `Defs/MetaComplexityLgpMono.lean` | AND/OR gates, fan-in ≤ 2 | NOT forbidden; a 1-input gate copies |
| `IsAO2 n C` | `Defs/TopForm.lean` | AND/OR gates, **exactly** two inputs, earlier wires | no constants, no NOT, no copies |
| `Strict n C` / `cc n f` | `Defs/MinimumComplex.lean` | AND/OR on two *distinct* earlier wires, NOT on one | output must be a real wire |
| `AndCountCircuit.size` | `Defs/AndCountCircuit.lean` | AND gates only | OR is free (sides are free sums) |
| `repSize` / `repSize2` / `litSize` / `generalSize` | `Defs/Represents.lean` | least size, as `ℕ∞` (`sInf`) | depends on the model: NOT counted, or negated inputs free |
| `SizeDepth` | `Defs/CircuitLowerBounds.lean` | size *and* depth | arity bounded by `s n`, not by `n` |
| `THRTHR s` | same | bottom gates `k` | weight magnitude free |
| `HasLineDegree` | `Defs/LineDegree.lean` (used by rows here) | syntactic degree: marked input 1, AND sums, OR maxes | a label, not a semantic measure |

The docstrings are unusually explicit about the seams, and those caveats are the most reusable
part of these files. Three examples worth quoting in spirit:

- `AndCountCircuit` (`Defs/AndCountCircuit.lean`): only `WellFormed` circuits are circuits (a
  side naming a later gate is ignored); the output may name vertices as well as gates; sides may
  be empty and may overlap; *every* circuit is false at `∅`; `size` is the AND count, "not the gate
  count of `Defs/CircuitLowerBounds`"; and "no 4-cycle condition is built in: on the 4-cycle one
  gate computes the edge function while the cover number is 2", which is exactly what
  `PEqualNP.MetaComplexity.L112` records (4-cycle edge function has size exactly 3).
- `NestedCoverCircuit` (`Defs/NestedCoverCircuit.lean`): one circuit may carry several valid
  labellings, so a row that *counts* nested circuits must say whether it counts circuits,
  labellings, or classes up to reordering; and the predicate does **not** assert that the circuit
  computes `graphFun` — that is a theorem of the underlying note under a "no cycle in a minimum
  cover" hypothesis.
- `Represents` (`Defs/Represents.lean`): `generalSize` and `litSize` are different numbers;
  `repSize` allows constants (empty graph 0, complete graph ≤ 1) while `repSize2` has no constant
  gate (a missing wire may still be the output); an output may be an input wire, so the "one left
  vertex joined to everything" graph has `repSize 0`.

`MinimumComplex` adds a *different* strict model and says so loudly: for `n ≥ 1` a constant costs
2 gates there, `cc` is `sInf` of a possibly empty set (`0` for `n = 0`), and `cc` is not the main
size `HasCircuitSize`. `Represents` uses `ℕ∞` precisely to avoid this `0`-on-empty artefact;
`MinimumComplex` keeps `ℕ` and documents the artefact instead.

---

## 2. Standard bounds that are actually formalized

### 2.1 Upper bounds

- **Shannon expansion, reusable form.** `MetaComplexity/Helpers/Shannon.lean`,
  `theorem shannon (k)`: for every `f` on `k` inputs and every ambient width `m ≥ k` there are
  gates `gs` and an output wire `out` with `(∀ g ∈ gs, Ok g)`, `gs.length + 4 ≤ 5 * 2 ^ k`,
  `out < m + gs.length`, and correctness **on the first `k` wires of any `m`-bit input**:
  `(wiresFrom gs w).getD out false = f (fun i => w.getD i false)`. This "works at an offset"
  formulation is why the lemma is reused (Lupanov, hierarchy, embedding). Row
  `MetaComplexity.L001` reads it as `HasCircuitSize n f (5 * 2 ^ n)`; `CircuitLowerBounds.L004`
  converts to the class form `L ∈ SIZE (n ↦ (n + 2) * 2 ^ n)` through
  `CircuitLowerBounds/Helpers/ShannonBound.lean` (`shannon_count_le`, `hasCircuitSize_all`), which
  only has to check `5 * 2 ^ n - 4 ≤ (n + 2) * 2 ^ n`.
- **Lupanov.** `MetaComplexity.L003`: `∃ c, ∀ n ≥ 1, ∀ f, HasCircuitSize n f (c * 2 ^ n / n)`. The
  construction is split into three modules with clean interfaces: `LupanovLibrary.lupanovLibrary`
  (a circuit evaluating *every* function of the first `k` variables, returning an index function
  `idx g` with `evl : … getD (idx g) … = g (fun i => w i)`), `LupanovMux.lupanovMux` (a
  multiplexer on the remaining `j = n - k` variables), `LupanovTwoLevel.lupanovTwoLevel`
  (`2 ^ 2 ^ k * (5 * 2 ^ k) + 4 * 2 ^ (n - k)` for **every** split `k ≤ n`), and
  `LupanovCount` (the arithmetic that optimizes `k`). Note the interface style: the library and the
  mux are stated as hypotheses about an arbitrary wire list, so the two-level theorem is a pure
  composition (`lib ++ mx`).
- **Depth 3 is universal.** `CircuitLowerBounds.L031` via `Helpers/Depth3.depth3_universal`: a NOT
  layer, one AND per accepted string, one OR on top, size `(n + 2) * 2 ^ n`, depth 3. This is the
  trivial upper bound that makes the AC0 lower bounds interesting.
- **Exact sizes for small functions** (all stated as `↔`): OR is `n - 1`
  (`Helpers/OrChain.or_size` → `L012`), the path function is `n + n / 2 - 2`
  (`Helpers/PathSizeUpper.path_size` → `L102`), the cycle is `n + ⌈n/2⌉ - 1`
  (`Helpers/CycleCore` → `L106`), the 4-cycle is `3` (`Helpers/ExactCycle4` → `L112`), MAJORITY of
  three is `4` (`Helpers/ExactMaj3.maj3_size` → `L100`). These are the calibration points for the
  gate-elimination machinery: each one is an upper construction plus a finite or structural lower
  bound.
- **Cover circuits.** `Defs/MetaComplexityCoverCircuit.lean` (`blockGates`, `coverGatesB`,
  `coverCircuitB`) builds one explicit circuit from a vertex cover and owner lists: per owner an OR
  chain, an AND with the owner, then one OR joining blocks. Rows `L395` (size = Σ list lengths +
  owners − 1), `L398` (semantics: "some owner is true together with one of the inputs on its
  list"), `L402` (monotone, every gate exactly two wires). `MetaComplexity/Helpers/EdgeUpper.lean`
  (`edge_upper`) and `EdgeUpperMono.lean` (`edge_upper_mono`, explicitly NOT-free) give the same
  bound `|E| + |T| - 1`; `L105`/`L154` are the row forms, and `L376` turns the pair
  (lower bound, cover upper bound) into "an edge-function circuit of size `|E| + |T| - 1` is
  minimal iff `T` is a minimum cover".

### 2.2 Lower bounds

- **Shannon counting.** Two independent formalizations exist, and the contrast is instructive.
  `CircuitLowerBounds/Helpers/Count.lean` normalizes a circuit (clamp every index to `n + s`, pad
  with constant-`false` gates to exactly `s` gates), represents it as
  `CD n s = List.Vector (GD (n + s + 1)) s × Fin (n + s + 1)` (operation out of three, two optional
  wire indices), proves `card_CD = count n s = (3 * ((n + s + 2) * (n + s + 2))) ^ s * (n + s + 1)`,
  and concludes `exists_hard` by `Fintype.card_le_of_surjective` + `omega`. Row
  `CircuitLowerBounds.L005` packages the diagonal language (`Shannon.lean`: `bestSize`, `hard`,
  `hardLang`, `hardLang_not_ppoly`; `hard` is a `Classical.choose`, hence noncomputable).
  `MetaComplexity/Helpers/Counting.lean` does the same with `capGate` (clamp to `B = n + s`), codes
  `Code B t = (Fin t → GCode B) × Fin (B + 1)`, a `Σ t : Fin (s+1), Code B t` enumeration, and
  `pow_bound : 4 * n + 8 ≤ 2 ^ n` for `n ≥ 5`; row `MetaComplexity.L002` is
  `2 ^ n / (4 * n)` gates at length `n ≥ 5`. Both are `Nat`-arithmetic proofs (`omega`,
  `nlinarith`, `Nat.pow_lt_pow_right`), not measure-theoretic.
- **Hierarchy.** `MetaComplexity.L004`: for `n ≥ 5` and `n ≤ s ≤ 2 ^ n / (4 * n)` there is `f` with
  a `5 * s` circuit and none with `s`. The proof (`Helpers/Hierarchy.lean`) is *not* the textbook
  counting argument: it assumes the negation (`∀ f, HasCircuitSize f (5s) → HasCircuitSize f s`) and
  uses it as a **compression oracle**. `add_minterm` shows that adjoining one minterm
  `decide (x = a)` costs `2n + 2 ≤ 4s` gates; `hno` then compresses the result back to `s`. By
  induction on a `Finset` of points `A`, every `g ∧ 1_A` has an `s`-gate circuit; at
  `A = univ` that is `g`, contradicting `counting`. The whole row is ~40 lines.
- **Dependence ⇒ `n - 1`.** `Helpers/Support.dep_lower` (row `MetaComplexity.L011`): if `f` depends
  on every input, no circuit has fewer than `n - 1` gates. The mechanism is a *support* calculus:
  each wire gets a `Finset (Fin n)` support, `gateSupp` unions the supports of the wires read, and
  `Cnt t L` bounds the joint support of any wire set `W` by `t + |W|` (a fan-in-two gate replaces
  itself by at most two earlier wires). At the output, `S.card = n`, hence `n ≤ t + 1`.
- **Parity.** A three-step ladder in the *same* `HasCircuitSize` model: `L020` `2(n-1) ≤ s`
  (`Helpers/Parity`), `L025` `3(n-1) ≤ s` (`Parity3`), `L031` `4(n-1) ≤ s` (`Parity4`), with the
  matching construction `L026` at `4(n-1)` gates (`Helpers/XorChain`: each XOR is
  `(a or b) and not (a and b)`). The three lower bounds are consistent (the strongest subsumes the
  others); together with `L026` they pin the size to `4(n-1)`. I verified the four statements, not
  their relation to the literature.
- **AC0: parity, MOD, and average case.** `L007` (parity ∉ AC0) is proved by the polynomial method,
  not by the switching lemma: `Helpers/Approx.approx` (approximation of a size-`s`, depth-`d`
  circuit over `ZMod p` by a polynomial of total degree `((p - 1) * l) ^ d`, wrong on at most
  `s * 2 ^ n / 2 ^ l` points), `Helpers/ParitySmol` (`StmtSmolensky` — a degree-`D` polynomial
  agreeing with parity on `A` forces `A.card ≤ Σ_{i ≤ n/2+D} C(n,i)`; proved by a linear-algebra
  argument in `Fn n →ₗ[ZMod 3] (A → ZMod 3)`), and `Helpers/ParityAssembly` (`exists_large`,
  `pow_beats`, `parity_not_AC0`, with the parameter choice `n = 16 * ((2 l) ^ d + 1) ^ 2`,
  `4 q(n) < 2 ^ l`). `L008` generalizes to MOD `q` ∉ AC0[`p`] (`Smolensky3.modq_not_in_ac0p_of`,
  by padding the input with `j` true bits to obtain the indicator of every residue and combining).
  `L032` is the average-case form (`SmolenskyAvg.parity_avg_hard`: agreement ≤
  `(1/2 + 1/(2K)) * 2 ^ n`).
- **Switching lemma / Håstad.** `CircuitLowerBounds/Helpers/Switching/` is a ten-module development:
  `CoreBasic` (DNFs as ordered term lists, restrictions, canonical decision-tree depth, count of
  restrictions with `l` stars), `CoreEncode` (Razborov's encoding: a restriction with large
  canonical depth is injectively encoded by `s` fixed variables), `CoreCount`
  (`card_R n l = n.choose l * 2 ^ (n - l)`, `card_bad`, `card_bad_ratio`, `cert_of_cdt`),
  `CoreSem` (**`switchingSem : Plan.SwitchingSem`**, line 134), `Bridge` (gate list → graded family
  of Boolean functions, two entries per wire), `Wire` (`stmt034_of_round`), `Round` (union bound
  over level-two gates), `Basic` (base case, parity under restriction, arithmetic, iteration),
  `Chain` (`stmt034_of_switching`). `Plan.lean` is statements-only in *style* — every `def … : Prop`
  is a named obligation (`SwitchingSem`, `Round`, `BridgeStmt`, `Iterate`, `FinalArith`,
  `Stmt034`) — and the last is consumed by `Library/L034` (Håstad: depth `d`, size `s`, parity ⇒
  `n ≤ (c log₂ s) ^ (d - 1)`). **Docstring/state mismatch:** `Plan.lean` and `Core.lean` still say
  "CONJECTURE until the checker accepts…", but `CoreSem.switchingSem` proves the hypothesis and
  `L034` applies it; the plan has been closed and the header was not updated.
- **Depth-two threshold circuits.** `L014` parity ∈ `THRTHR (n ↦ n)` (thresholds `≥ j + 1` with
  alternating top weights; `ThresholdParity.altSum`). Lower bounds: `L016` Lindsey's lemma (sign
  matrix of inner product has orthogonal rows ⇒ rectangle sums `≤ sqrt(|A||B| 2 ^ n)`, stated
  squared), `L020` one linear threshold gate has correlation `≤ (n + 1) 2 ^ (-n/2)` with inner
  product (`Staircase.threshold_ip_bound`: the accepting region is a staircase split into `k + 1`
  rectangle families), `L021` any weighted threshold of linear thresholds needs total top weight
  `≥ 2 ^ (n/2) / (2 (n + 2))` (`ThresholdTop` + `Discriminator`), `L023` Forster's sign-rank bound
  `2 ^ n ≤ (m V + 1) ^ 2`, `L025` small integer weights with `Σ |c' j| ≤ (s + 2) ^ (s + 2)`, `L026`
  inner product needs `2 ^ n ≤ (2 (k+2)^(k+2)(n+2))^2` at `k = s (2n)` bottom gates (about
  `n / log n` gates), `L027` a short code `100 * (n + s n + 3) ^ 4`, `L018` a counting lower bound
  (Chow's theorem as an injection `chow_inj`). Closure: `L029` complement at the same gate count
  (`t0 ↦ 1 - t0`) and `L030` XOR with polynomial blow-up (Hansen–Podolskii exact thresholds).
- **SAT slices.** `L037` every one of the `6q` input bits of the SAT slice matters
  (`Helpers/SatSlice.s1`: flipping the sign bit of a block gives `x0` and `¬x0`; flipping any other
  bit breaks well-formedness); `L039` any fan-in-two AND/OR/NOT circuit deciding SAT at length `6q`
  has `≥ 6q - 1` gates; `L040` therefore no bound `100 s n ≤ 99 n + c` puts SAT in `SIZE s`
  (`SatSlice.s3_of`); `L041` strengthens the slice bound to `5k + 1` at length `4k + 2`
  (`Helpers/SatFiveMain`, fixing `k` positions each saving two gates via `PermInputs.fix_many`).

---

## 3. Meta-complexity: the definitions and what is proved with them

### 3.1 MCSP and its variants

`Defs/MetaComplexity.lean` adds, on top of the root circuits, only: `FanInTwo`, `HasCircuitSize`,
`tableIndex`/`tableFun` (truth tables, least significant bit first), `MCSP` (unary `s`, a `false`,
then a table of length `2 ^ n`), `Large` and `UsefulAgainst` (the two Razborov–Rudich conditions,
with `Large` stated as a counting inequality over lists of length `2 ^ n`), `encodePartial`
(two bits per entry), `Consistent`, `PartialMCSP`. The unary bound is justified in the docstring by
`L001` (`5 * 2 ^ n` always suffices).

Variants: `MetaComplexitySparse.SparsePartialMCSP` (rows `(x, b)` instead of a full table, used by
`L047` and `Helpers/SparseCore.sparseOfCnf_mem : sparseOfCnf φ ∈ SparsePartialMCSP ↔ Satisfiable φ`);
`MetaComplexityLocal.QueryLocal n q w` ("certificate complexity at most `q` at every output
position", the only notion of a local reduction the program uses); `MetaComplexityTypedRank`
(`IsTyping`, `typedMatrix`, `HasTypedRank`; a 0/1, disjoint-support restriction of span-program
size, used by ~20 outside rows computing exact typed ranks of AND, XOR₂, OR, maj₃, …).

Recorded results: `L007` MCSP ∈ NP (via reduction to partial MCSP), `L021` PartialMCSP ∈ NP,
`L023` short witnesses (`a * (n + t + 1) ^ 2`, one row rebuilt into the full witness), `L017`/`L024`
zero-completion both ways, `L008`/`L034` "MCSP ∈ P ⇒ a P-property that is large and useful against
every polynomial size" (the `(n + 1) ^ k` and `2 ^ (n/2)` variants), `L009`/`L016` Murray–Williams
(NP-hardness of (partial) MCSP ⇒ a language in `DTIME (2 ^ (n ^ k) + k)` outside NP ∩ P/poly),
`L037` MCSP ∈ P ⇒ no exponentially secure PRF against fan-in-two circuits, `L010` P = NP ⇒ MCSP ∈ P.

### 3.2 The local-reduction chain

This is the most sustained argument in the directory, spanning `L027`–`L059`:

- `L027` (weak integer coding lemma): a set of cube points with no two neighbours, each non-member
  excluded by a subcube fixing `≤ k` coordinates, has `≤ 2 k 2 ^ (m - m/(2k))` points. `L028` its
  parity corollary (parity is not a small union of width-`k` CNFs).
- `L029` a `q`-local map sending all odd inputs into partial MCSP lands in the *instance format*
  once `2 q (log M + 2) < n`; `L030`/`L036` the core: the image of the all-false input is a
  non-member whose unary bound `s` satisfies `2 ^ ((n - 3q) / (4q)) ≤ 8 q (s + 1) · #(circuits with
  `s` gates)`; `L032` the finite form; `L033` the target statement (for `2a < b` no such local map
  with `q ^ b ≤ n ^ a` exists at large `n`), and `L039`/`L040` the total-MCSP analogue.
- Both directions of adequacy are checked: `L035`/`L050` construct a `q`-local reduction with
  output length `2 ^ (2⌈n/q⌉ + 1) + ⌈n/q⌉`, `L051` shows the hypotheses of `L036` are satisfiable,
  `L042` covers `n ≤ 4q`. `L041`/`L043` show the other side of the no-go: in a 1-local (or
  `q`-local) reduction every input, odd or even, has a table of small circuit size (majority of
  three, resp. `2q + 1` of `4q + 1`, neighbours), so the obstruction is quantitative, not local.
  `L038`/`L044`/`L046` are the "private witnesses" lemmas (`L046` allows the format to vary with the
  input), and **`L045` refutes** the locality-2 form: `¬ ∀ … QueryLocal n 2 w → …`. `L052`/`L053`
  (large partial size at even inputs; changing `k` entries changes size by little) are the patch
  lemmas, `L059` prices a *uniform* local reduction into an EXP language.

### 3.3 LGP (last-gate problem) and monotone LGP

`Defs/MetaComplexityMinimal.lean`: `circuitFun`, `IsMinimalCircuit` (minimal among `FanInTwo`
circuits), `NearMinimal` (≤ min + 1), `LgpYes` = minimal, `LgpNo` = near-minimal and not minimal.
`Defs/MetaComplexityLgp.lean`: gate/instance codes (`encodeGateOp`, `encodeGate`, `encodeLgp` with
`n` in unary "on purpose: a large `n` with a small circuit is not a short instance") and
`LgpInP` ("some poly-time test separates the two sides; free elsewhere").
`Defs/MetaComplexityLgpMono.lean`: `Monotone2`, `IsMinimalMonoCircuit`, `NearMinimalMono`,
`MonoLgpYes`/`MonoLgpNo`, `MonoLgpInP`.

Rows: `L095` both sides inhabited on every `n` (empty circuit minimal; append a dead gate for NO),
`L096` appending a 0-input OR keeps the output wire and yields a NO instance, `L097` AND on two
inputs is minimal while its duplicate is a NO instance, `L098` the OR has a minimal circuit of
`n - 1` gates. `L114` is the payoff: a poly-time reduction of `SATᶜ` into the LGP promise plus
`LgpInP` gives `SAT ∈ P` (via `Library.L007`/`L008`). `L665` states the equivalence form:
given that reduction, `LgpInP ↔ P = NP`. The `P = NP ⇒ LgpInP` half is proved in
`Helpers/LgpB/LgpInP.lean` (`lgpInP_of`, `l109`) by evaluating the circuit on all inputs at once
(`LgpB/Columns`: every wire carries a whole column, one entry per input, indexed by `tableIndex`)
and encoding rows/states as symbol strings (`LgpB/RowCode`, `LgpB/Lookup` — bit `2a+b` of a string
is bit `b` of the parity-`b` subsequence at `a`). Sizeable machine-level infrastructure
(`Helpers/MachineOwn*`, `MachinePrint*`, `MachinePoly`, `MachinePair`) proves that the cover
circuit and the owner lists are poly-time computable from a renamed CNF (`L498`–`L508`).

### 3.4 Cover promise

`Defs/CoverPromise.lean`: `Vertex = Literal ⊕ (ℕ × ℕ)`, `satAdj`/`satGraph` (the textbook graph of
a CNF: two literal vertices per occurring variable, a clique per clause, occurrence-to-literal
edges), a local `IsVertexCover`, `coverOf` (the cover read off an assignment, keeping every
occurrence except the first true one), `fresh`, `cvcFormula` (append a fresh `y` to every clause and
add `¬y`), `cvcGraph`, `cvcCover`. Row `L103` proves the three properties at once: it *is* a cover,
it is within one of every cover, and it is minimum **iff** the formula is unsatisfiable.

### 3.5 Minimum complex and escape window — a definition-only module

`Defs/MinimumComplex.lean` is the most speculative file in scope: the strict gate model, `cc`, the
gate-set map, and then the simplicial complex `M(f)` represented by predicates on finite sets of
*functions* (`IsFacet`, `IsFace`, `IsUseful`, `IsForced`, `IsReducedFacet`), the one-above family
`M₁(f)`, padding, the flip graph `FlipAdj` at window `k`, `EscapesWithin`, and
`escapeWindow = sInf {k | EscapesWithin n f k}`. The docstring's caveats are the interesting part:
`cc` and `escapeWindow` are `sInf` of possibly empty sets (`0`), `escapeWindow = 0` conflates "already
padded", "no one-above set" and "no window works", and a statement about the window must exclude two
of the three.

**Verified observation:** the simplicial-complex half is orphaned. A repository-wide grep finds
`escapeWindow`, `IsOneAboveFacet`, `IsReducedFacet`, `IsFacet` only inside
`Defs/MinimumComplex.lean`; what other files use is `MinimumComplex.Strict` (about fifteen
`Outside` rows on 9–11-input graphs, e.g. `L_meta_8367`, `L_meta_17215`, `R_meta_5234_*`). So the
strict model is live; the complex is an interface waiting for statements.

---

## 4. Proof techniques actually used in these files

For each: the mathematical idea, the theorems that use it, the Lean encoding, and what is reusable.

**T1 — Counting by surjection, twice.** *Idea:* fewer descriptions than functions ⇒ a hard
function. *Where:* `Helpers/Count.exists_hard` → `L005`; `Helpers/Counting.counting` → `L002`.
*Encoding:* build a finite type of codes, prove the evaluation map is **surjective** onto all
functions (using that every circuit normalizes into a code), then `Fintype.card_le_of_surjective`
plus `omega`/`nlinarith`. Two different code types (dependent `List.Vector`; `Σ t, Code B t`) show
the pattern is portable. *Reusable:* the normalization lemmas (`clamp`, `capGate`,
`normalize_eval`, `wiresFrom_capGate`) are the hard part and are stated independently of counting.

**T2 — Shannon by induction on variables, at an offset.** *Idea:* `f = (x_k ∧ f|1) ∨ (¬x_k ∧ f|0)`
with a constant gate at `k = 0`. *Where:* `Helpers/Shannon.shannon`, hence `L001`, `L004`, Lupanov.
*Encoding:* strong induction on `k`; the statement is about `wiresFrom gs w` for *any* `w` of length
`m ≥ k`, so it composes (`wiresFrom_append`, `getD_wiresFrom`). *Reusable:* the `Ok` gate predicate
and the offset formulation; nothing depends on the ambient width.

**T3 — Library + multiplexer as an interface.** *Idea:* Lupanov's `O(2^n / n)`. *Where:*
`LupanovLibrary`, `LupanovMux`, `LupanovTwoLevel`, `LupanovCount` → `L003`. *Encoding:* each stage is
a theorem producing `(gates, outputWire, Ok, length bound, **evaluation equation**)`; the two-level
step concatenates gate lists and rewrites with the two evaluation equations. *Reusable:* this
"producer returns semantics + size" tuple is the standard shape for every circuit construction in
the repository (`path_upper`, `edge_upper`, `lupanovMux`, …).

**T4 — Diagonalization by padding subcubes.** *Idea:* if `SIZE(s) = SIZE(5s)` then every subfunction
`g ∧ 1_A` is in `SIZE(s)`, because `hno` compresses the `2n + 2` cost of a minterm. *Where:*
`Helpers/Hierarchy.hierarchy` → `L004`; `add_minterm` is the gadget (`andChain`/`litGate` build the
literal test). *Encoding:* `Finset.induction_on` over the set of points, with `hno` applied inside
the induction step — a nice example of using a hypothesis as a rewrite rule. *Reusable:* `add_minterm`
(2n + 2 gates) and the "hypothesis as compressor" trick.

**T5 — Gate elimination as abstract interpretation.** *Idea:* fix the last input to `b`; a gate
reading a constant becomes a constant or an alias, so it is not emitted. *Where:*
`Helpers/Elim.lean` (`normGate`, `Stat` = `const c | wire j`, `simplify`/`simpAnd`/`simpOr`/`simpNot`,
`elim`/`elimStep`, `Inv`, `elim_len_lt`, `gate_elim`) → `L014`. *Encoding:* the pass carries a list
of statuses plus the new gate list; `Inv` says "the new wire `j` evaluates to the old wire's value at
`Fin.snoc y b`", and `Stat.Valid` bounds the wire indices so the result is a legal circuit. If some
gate reads the fixed input, `elim_len_lt` gives a strict size decrease; if none does, `Support`'s
`supp_noread` shows the function does not depend on it. *Reusable:* the status/simplify machinery is
a small, self-contained constant-folding + copy-propagation engine that any restriction argument can
reuse (the `Readers`/`ReadTwo` files do the same job for specific shapes, e.g. `L107`'s "pair
funnel": fixing one input saves 3 or 4 gates).

**T6 — Support calculus.** *Idea:* a wire's value depends only on its support; a fan-in-two gate
merges at most two supports. *Where:* `Helpers/Support.lean` (`gateSupp`, `suppsFrom`, `Agree`,
`Cnt`, `agree_wiresFrom`, `dep_lower`) → `L011`, `L012`, `L098`. *Encoding:* `Agree x y L w w'`
(three conjuncts: lengths and pointwise equality on supports) is preserved by one gate step; `Cnt`
is the counting invariant. *Reusable:* any "these two inputs agree on the support ⇒ same output"
argument; the `Agree` predicate is the reusable interface.

**T7 — Restriction + induction on the graph.** *Idea:* for the edge function of a forest, peel a
leaf: fixing it to `false` deletes its edge, fixing it to `true` deletes two edges and moves a
vertex into the `A` set; track the cover number. *Where:* `Helpers/ForestBound.lean`
(`F_true`, `F_eq` — function equality from logical equivalence, `restrict_false`, `restrict_true`,
`cov_insert`, `cov_swap`, `ncard_del1`, `ncard_del2`, `claimQ` by strong induction on `|E|`,
`forest_bound`) → `L104`. *Encoding:* the graph is a `SimpleGraph (Fin n)`, restrictions are
`Function.update`, and the arithmetic is `Set.ncard` on `edgeSet` (`edgeSet_deleteEdges`,
`Set.ncard_sdiff_singleton_add_one`). *Reusable:* the `F_eq` pattern (prove pointwise `↔`, get
function equality) and the deletion/cover bookkeeping; `CycleCore`/`PathSizeUpper` are the cyclic
analogues.

**T8 — Reflection to bitmask truth tables, then `decide +kernel`.** *Idea:* a truth table on `n`
inputs is a natural number (bit `p` = value at point `p`); a circuit's wire tables can be computed
by a fold; "is there a circuit of `k` gates with a good output table" is a finite search.
*Where:* `Helpers/TableSearch.lean` (`gt`, `tabs`, `wires_tabs` abstraction lemma, `cands`, `next`,
`reach`, `reach_sound`, `lower_of_search`), used by `Helpers/ExactMaj3.maj3_search` (`by decide
+ kernel`, tables `170/204/240 → 232`), by the generated `N8b*` tables behind `L7430`, and by
`LGP/ExchangeDraft`. *Encoding:* `lower_of_search` is the reflection theorem: from a table encoding
hypothesis (`∀ p < B, ∃ x, ofFn x = T0.map (testBit p) ∧ f x = tgt.testBit p`) and a *failed*
`reach … = false`, conclude `¬ HasCircuitSize n f k`. *Reusable:* this is the only scalable way to
get exact small-case lower bounds, and `decide +kernel` (not `native_decide`) is what the checker
accepts. *Cost:* tables are `2 ^ (2 ^ n)`, so the search is only viable for `n ≤ 4`–5 unless pruned
by `nub` and a target table.

**T9 — Canonical forms and monotone measures.** *Idea:* put a least circuit into a normal form so
that a counting measure decreases. *Where:* `TopForm.TopForm` ("no AND gate below `F` lies strictly
inside the cone of an AND gate") with `andPairs` as the measure, `junk`/`tops`/`orT`/`orN` as the
classification, `lam`/`mixing`/`Ustar`/`starEdges` as the residue; `CleanedNonEdge.IsCleanedNonEdge`
for AND/OR circuits; `Elim.normGate` (NOT reads one wire), `Count.normalize`, `Counting.capGate`.
*Encoding:* all these are `Prop`s with `Decidable` instances, and the measure is a `Finset.card` over
a filtered product (`andPairs`), so "take a least circuit minimizing the measure" is a well-founded
choice. *Reusable:* the classification-by-predicate + `Finset.filter` measure is the house style for
"assume a minimal counterexample and derive a smaller one".

**T10 — Cover and star circuits; ownership.** *Idea:* every AND gate of a monotone circuit for the
edge function "owns" the edges it is the first to accept; if all owned edges at a gate share a
vertex, the circuit is a star profile and can be charged to a cover. *Where:*
`Defs/EdgeOwnership.lean` (`pairInput`, `cones`/`InCone` via `coneStep`, `Owns`, `HasStarProfile`
with an explicit vacuous disjunct, `EveryEdgeOwned`), `Defs/AndCountCircuit.starCircuit` (one gate
per cover vertex: `({t}, ∅)` and `(N(t), ∅)`), and the outside rows that build a star-profiled
minimum circuit (`L_meta_19000`, `R_meta_2448_*`). *Encoding:* `InCone` is computed by a `foldl`
over gates exactly like `Circuit.wires`, so it is decidable and cheap; `Owns` is a `Prop` with a
`Decidable` instance, which is what makes "check this 26-vertex row" possible. *Reusable:* the
`coneStep` fold and the "ownership" definition are independent of any particular graph family.

**T11 — Counting threshold functions (Chow).** *Idea:* a linear threshold function is determined by
a small integer weight vector, so there are at most `2 ^ O(n² log n)` of them; counting beats
`2 ^ (2 ^ n)`. *Where:* `Helpers/ThrCount.lean` (`bz`, `chow0`, `chow1`, `chow_inj`, `thrSet`,
`card_thrSet_le`, `circSet`, `thrCount`, `exists_not_thrthr`) → `L018`. *Encoding:* an injection from
threshold functions into a finite combinatorial type, then `Fintype.card_le_of_injective` and
`Nat.lt_two_pow_self`-style arithmetic; the hard language is again a `Classical.choose`.
*Reusable:* the injection plus the `thrCount` arithmetic; `L025`'s small-weights normal form is the
bridge from arbitrary integer weights to this counting.

**T12 — Polynomial method with a counting invariant.** *Idea:* approximate every wire by a low-degree
polynomial, losing a small set of points per gate. *Where:* `Helpers/Approx.lean`. *Encoding:* the
invariant `Approximated p n l ws ds m` bundles `N` polynomials `F : ℕ → MvPolynomial (Fin n) (ZMod p)`,
an exceptional set `E`, per-wire degree bounds `((p - 1) * l) ^ ds.getD i 0`, the counting bound
`E.card * 2 ^ l ≤ m * 2 ^ n`, and correctness off `E`. `approximated_step` is one gate;
`approximated_fold` is the circuit; `approx` is the interface (degree `((p-1)l)^d`, error
`s * 2^n / 2^l`). *Reusable:* this is a template for replacing "random restriction, union bound"
by "count over all restrictions" — the probability is never introduced, only the inequality.

**T13 — Sign rank without determinants.** *Idea:* if a matrix has the inner-product sign pattern, its
columns live in a low-dimensional space of functions on the rows, so `|T| ≤ (dim W|_T)²`.
*Where:* `Helpers/SignRank.lean` (`exists_onb`, `lev_exists`, `lev_T`, `final_T`, `signrank_core`,
`signrank_ip`) → `L023`; `Helpers/Lindsey.lean` (`lindsey`, by Cauchy–Schwarz on the ±1 sums);
`Helpers/Staircase.lean` (`stairSum_bound`, `threshold_ip_bound`: the accepted region is nested, so
it splits into `k + 1` rectangle families); `Helpers/Discriminator.lean` (`discriminator`,
`gate_rect_bound`, `ip_bound_of_gate_bound`: a bottom gate with few values splits into few
rectangles). *Encoding:* `Matrix (Fin n → Bool) (Fin n → Bool) ℚ`, `Submodule`, `finrank`, and
strong induction on a `Finset` of rows; determinants and matrix rank are avoided entirely.
*Reusable:* `lev_exists` (leverage weights via a Kneser-type argument) and the
`signrank_core → signrank_ip` split.

**T14 — Closure and transfer tricks.** `ThrThrClosure`: `¬ (t0 ≤ S) ↔ 1 - t0 ≤ -S`, so keep the
bottom gates and negate the top. `ThrThrXor`: make the top weights small (`WeightBound`), write a
threshold as a sum of at most `1 + ((n+2)² + 1)(n n)` *exact* thresholds, then combine. `Smolensky3`:
pad the input with `j` true bits to turn "count ≡ 0 mod q" into the indicator of every residue.
`Hardwire.hardwire` (`L018` row, +1 gate) and `Hardwire.fix_last` are the "fix inputs" transfers.
*Encoding:* all are short algebraic rewrites plus `Finset.sum` manipulations. *Reusable:* the
pattern "prove it for a normalized weight vector, then transfer" recurs in all threshold arguments.

**T15 — The arithmetic layer.** A large fraction of these files is `Nat` arithmetic: `omega`,
`nlinarith`, `Nat.pow_le_pow_right`, `Nat.lt_two_pow_self`, `Nat.findGreatest`
(`Shannon.bestSize`), `Nat.find`, `sInf` (`cc`, `escapeWindow`), integer division as floor
(`2 ^ n / (4 * n)`, `n + n / 2`). Typical lemmas: `exists_lin_lt_two_pow`, `poly_le_pow`,
`count_le`, `pow_bound`, `smolensky`'s `exists_params`, `EncodeLength`'s bit counts. *Reusable:* the
"find the length where the polynomial bound drops below `2 ^ (2 ^ n)`" lemma
(`exists_count_lt`) and `poly_le_pow` (every `Polynomial ℕ` is dominated by `n ^ e`) are the two
workhorses for turning a class bound into a pointwise contradiction; both are stated independently
of circuits.

**T16 — Adequacy and refutation rows.** The corpus does not only prove gaps; it also shows the
statements are non-vacuous and sometimes false. `L095`/`L096`/`L097`/`L098` inhabit both sides of the
LGP promise; `L035`/`L042`/`L050`/`L051` exhibit local reductions (so `L033`'s no-go is a real
trade-off); `L045` proves the locality-2 private-witness lemma **false**; `L969Refutation` proves the
negation of the statement of `Outside/L_meta_970` (no monotone circuit of size ≤ 11 computes that
8-vertex graph function), and the other `*Refutation` rows do the same for `L2122`, `L2136`, `L2232`,
`L582`, `L583`, `L621`. This is the fleet's mechanism for "the posted statement seems false".

---

## 5. Claims vs. what I verified

- **Stale status header.** `Switching/Plan.lean`, `Switching/Core.lean` and `Switching/Round.lean`
  describe the switching lemma as a conjecture. It is proved (`CoreSem.switchingSem`, line 134) and
  consumed (`Library/L034`). Do not repeat the "conjecture" wording.
- **Helper boilerplate.** "Helper module, proofs only, no statement may use it" appears in
  `Approx`, `Counting`, `ParitySmol`, `Depth3`, `SatFive`, `Majority`, `Smolensky*`; it is a
  bookkeeping convention (helpers are not recorded lemmas), not a claim that the content is unused —
  `Approx` underpins `L007`/`L008`/`L032`, `Counting` underpins `L002`.
- **The minimum complex is definition-only.** Its docstring describes `M(f)`, the reduced complex
  and the escape window as objects of study; no theorem in the repository uses `IsFacet`,
  `IsOneAboveFacet`, `IsReducedFacet` or `escapeWindow`. Only `Strict` is consumed.
- **Parity ladder.** `L020`, `L025`, `L031` are three lower bounds for the same function in the same
  model (`2(n-1)`, `3(n-1)`, `4(n-1)`), and `L026` is a matching `4(n-1)` construction. Read them as
  a monotone ladder, not as competing claims. I checked the statements; I did not compare them with
  the published literature (no web search by instruction).
- **`L003`'s constant is existential** (`∃ c`), so "56" in the docstring is a witness, not part of
  the statement; likewise `L018`'s "Chow's theorem" is used only through an injection lemma.
- **`L027`'s constant is literally `100`** (`100 * (n + s n + 3) ^ 4`), not an unspecified `O(·)`.
- **`AndCountCircuit` caveat confirmed by a row.** The docstring's 4-cycle remark matches `L112`
  (edge function of the 4-cycle has size exactly 3, cover number 2).
- **`Strict` vs `HasCircuitSize` are genuinely different** (constants cost 2 gates in the strict
  model, 0–1 in the main one); `PendantBit.lean`'s docstring says so explicitly, and
  `MinimumComplex`'s caveats repeat it.
- **The `decide +kernel` idiom** in `ExactMaj3` is deliberate: the checker rejects `native_decide`,
  so kernel reduction over bitmask tables is the accepted form of exhaustive verification.

---

## 6. Reuse guide

- Need *any* circuit semantics: `Defs/CircuitLowerBounds.lean` only; the offset-friendly helpers are
  `wiresFrom` (`Helpers/Shannon.lean`) and `gateVal`/`circuitFun` (`Helpers/Support.lean`,
  `Defs/MetaComplexityMinimal.lean`).
- Need an upper bound with a *tight* constant: `Shannon.shannon` (`5·2^k − 4`, arbitrary offset),
  `EdgeUpper.edge_upper` (`|E| + |T| − 1`), `OrChain.or_size`, `PathSizeUpper.path_size`,
  `ExactMaj3.maj3_size`.
- Need a lower bound for a *small* function: `TableSearch.lower_of_search` + `decide +kernel`.
- Need a lower bound for a *family*: `Support.dep_lower` (dependence), `Elim.gate_elim`
  (restriction), `ForestBound.forest_bound` (forest edge functions), `SignRank.signrank_ip` /
  `Discriminator` / `Staircase` (threshold), `Approx.approx` (AC0[`p`]).
- Need counting: `Helpers/Count` (descriptors) or `Helpers/Counting` (codes + surjection);
  `ThrCount` for thresholds.
- Need a reduction: `Helpers/MachineOwn*`, `MachinePrint*` (poly-time construction of the cover
  circuit), `Defs/CoverPromise` (CNF → vertex cover), `Defs/MetaComplexityCoverCircuit` (cover →
  circuit).
- Need a model of monotone AND/OR computation: `Monotone2` (≤ 2 inputs, constants allowed) is the
  default; `IsAO2` (exactly two, no constants) is for the proof-internal normal forms; `Strict` for
  small-graph exhaustive work; `AndCountCircuit` when OR is meant to be free.

---

## 7. Key declarations

| Declaration | Path | What it gives |
|---|---|---|
| `Circuit`, `Circuit.eval`, `Circuit.size`, `Circuit.depth` | `lean/PEqualNP/Defs/CircuitLowerBounds.lean` | root model: foldl semantics, missing wire = `false`, size = gate count |
| `SIZE`, `PPoly`, `SizeDepth`, `AC0`, `AC0Mod`, `ACC0`, `TC0` | same | nonuniform classes, fan-in-2 or size/depth bounds |
| `THRTHR`, `ThrCircuit`, `encodeThr`, `DecidableWithin` | same | depth-two thresholds as data, codes, input-dependent time |
| `FanInTwo`, `HasCircuitSize`, `MCSP`, `PartialMCSP`, `Large`, `UsefulAgainst` | `lean/PEqualNP/Defs/MetaComplexity.lean` | the meta-complexity vocabulary |
| `IsMinimalCircuit`, `NearMinimal`, `LgpYes`, `LgpNo` | `lean/PEqualNP/Defs/MetaComplexityMinimal.lean` | last-gate promise, both sides |
| `encodeLgp`, `LgpInP`, `Monotone2`, `MonoLgpInP` | `lean/PEqualNP/Defs/MetaComplexityLgp.lean`, `…LgpMono.lean` | LGP and monotone LGP |
| `coverCircuitB`, `QueryLocal`, `SparsePartialMCSP`, `HasTypedRank` | `…MetaComplexityCoverCircuit.lean`, `…Local.lean`, `…Sparse.lean`, `…TypedRank.lean` | cover circuit; locality; row-list MCSP; typed rank |
| `NCCData`, `IsOrTree`, `IsMinCover`, `Valid`, `IsNestedCoverCircuit`, `graphFun` | `lean/PEqualNP/Defs/NestedCoverCircuit.lean` | nested cover circuits as role-labelled circuits |
| `pairInput`, `cones`, `InCone`, `Owns`, `HasStarProfile`, `EveryEdgeOwned` | `lean/PEqualNP/Defs/EdgeOwnership.lean` | edge ownership and star profile |
| `IsAO2`, `BelowF`, `TopForm`, `andPairs`, `lam`, `Ustar`, `wmax` | `lean/PEqualNP/Defs/TopForm.lean` | top-form normal form and its residue sets |
| `Strict`, `cc`, `gateSet`, `IsFacet`, `IsPadded`, `escapeWindow` | `lean/PEqualNP/Defs/MinimumComplex.lean` | strict model, minimum complex, escape window |
| `Represents`, `repSize`, `repSize2`, `litSize`, `generalSize` | `lean/PEqualNP/Defs/Represents.lean` | bipartite representation costs in `ℕ∞` |
| `AndCountCircuit`, `sideTrue`, `eval`, `Computes`, `starCircuit` | `lean/PEqualNP/Defs/AndCountCircuit.lean` | AND-count circuits, OR free, star circuit |
| `Helpers.shannon` | `lean/PEqualNP/MetaComplexity/Helpers/Shannon.lean` | `5 · 2^k − 4` gates at any wire offset |
| `Helpers.exists_hard`, `Helpers.counting` | `…/CircuitLowerBounds/Helpers/Count.lean`, `…/MetaComplexity/Helpers/Counting.lean` | the two descriptor countings (`L005`, `L002`) |
| `Helpers.lupanovTwoLevel` | `lean/PEqualNP/MetaComplexity/Helpers/LupanovTwoLevel.lean` | `2^2^k (5·2^k) + 4·2^(n−k)` for every split |
| `Helpers.hierarchy` | `lean/PEqualNP/MetaComplexity/Helpers/Hierarchy.lean` | size hierarchy via subcube padding |
| `Helpers.approx`, `Helpers.parity_not_AC0` | `…/CircuitLowerBounds/Helpers/{Approx,ParityAssembly}.lean` | low-degree approximation; parity ∉ AC0 |
| `Core.switchingSem`, `Chain.stmt034_of_switching` | `…/CircuitLowerBounds/Helpers/Switching/{CoreSem,Chain}.lean` | switching lemma (counting form) and Håstad assembly |
| `Helpers.signrank_ip`, `Helpers.lindsey`, `Helpers.threshold_ip_bound` | `…/Helpers/{SignRank,Lindsey,Staircase}.lean` | Forster, rectangle and staircase bounds for inner product |
| `Helpers.threshold_small_weights`, `Helpers.exists_not_thrthr` | `…/Helpers/{WeightBound,ThrCount}.lean` | small weights; no poly-size depth-two thresholds |
| `Helpers.parity_lower4`, `Helpers.xorChain` | `lean/PEqualNP/MetaComplexity/Helpers/{Parity4,XorChain}.lean` | parity size exactly `4(n−1)` |
| `Helpers.dep_lower`, `Helpers.gate_elim`, `Helpers.forest_bound` | `lean/PEqualNP/MetaComplexity/Helpers/{Support,Elim,ForestBound}.lean` | dependence; gate elimination; forest bound |
| `TableSearch.lower_of_search`, `ExactMaj3.maj3_size` | `lean/PEqualNP/MetaComplexity/Helpers/{TableSearch,ExactMaj3}.lean` | reflection to bitmask tables; maj₃ = 4 |
