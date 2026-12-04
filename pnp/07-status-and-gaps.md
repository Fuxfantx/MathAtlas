# P vs NP repository — status, gaps, and how not to overclaim

The repository is a fleet of checked **lemmas**, not a checked proof of P vs NP. This page records
the distinction between what is proved, what is conditional, and what is a plan, as seen at
commit `f323a947b`.

## 1. The three file kinds again

- `L_<route>_<id>.lean` — one checked lemma. It may be a leaf, a structural lemma, or a
  definition-pinning restatement.
- `R_<route>_<id>_<k>.lean` — a **cut**: one theorem `T1 → … → Tk → S`. It is checked, but it only
  reduces `S` to the children; the children may still be open. A checked `R_` file is not a
  checked route.
- `V_<route>_<id>__k<k>.lean` — a value/certificate step; checked by reflection/certificate.

A route is closed only at the desk/PR level, by all its leaves and cuts being accepted and merged.
The repository's `main` can contain a cut whose children are still open.

## 2. Known plans / conditional / dead items

These are the ones found while building this atlas; the list is not exhaustive.

| Item | Status |
|---|---|
| `CircuitLowerBounds/Helpers/Switching` + `Library/L034` | **closed**: `CoreSem.switchingSem` → `Chain.stmt034_of_switching` → `L034`; some headers still say “CONJECTURE” and are stale. The approximation route (`L007`) is a separate checked parity/AC0 proof. |
| `Gct/L016` | dead; `L020` is a corrected restatement. |
| `Gct/L027` | conditional cubic assembly: it takes a smooth restriction hypothesis that no `L` file states on its own. |
| `Gct/L056`/`L074` | unconditional in Lean; they state “for every `R`, eventually `R·m² ≤ n`”, stronger than the docstring's Landsberg–Manivel–Ressayre bound but possibly a known consequence of the quoted `Ω(m³)` bound. Audit the chain before citing. |
| `MetaComplexity` helper files marked “CONJECTURE until checked” | helpers only; check whether an `L` file discharges them. |
| `ProofComplexity` `Stmt… : Prop` interfaces | often discharged by assembly theorems (`PhpFinal` by `L017`, `LinKWire`, `LiftRankPlan`, `Hierarchy/Wall`, `DegSizeArith.final_of_assembly`); do not report them as conditional without checking the `L` file. |
| `ProofComplexity/L062`/`L070` | definition-pinning restatements of Res(⊕), not new mathematics. |
| 42-input projective-plane 21-AND step (`L-meta-2379`) | open at this commit; the 19/20 cases are the hard remainder. |

## 3. What is *not* in the GCT route

Despite the directory name, the GCT route has **no representation-theoretic occurrence or
multiplicity obstruction**: no `Subrepresentation`, highest weights, plethysm, or multiplicity
API under `Gct/`. It is an analytic/algebraic route:

- Hessian rank / Mignon–Ressayre-type conditions,
- adjugate annihilator conditions,
- dimension bounds for linear spaces through zeros (subspace method),
- Bézout/root counting for polar systems,
- border-determinantal lower bounds (`L024`, `L056`, `L064`, `L074`).

Only `Gct/L006` is a genuine orbit-closure statement; the Mulmuley–Sohoni programme proper is
reduced to a single membership lemma. This is the largest gap between the programme and the
formalization. Do not cite the repository as formalizing occurrence obstructions.

**The strongest claim needs external review.** `Gct/L056` and `L074` state, unconditionally in
Lean, that the border determinantal complexity of the permanent is not `O(m²)`:
`∀ R, ∃ m₀, ∀ m ≥ m₀, R·m² ≤ n`. That is stronger than the `m²/2` bound the docstring attributes
to Landsberg–Manivel–Ressayre, but it is not necessarily new: OAI's catalog elsewhere quotes an
`Ω(m³)` border lower bound, so `L056` may be a weaker known consequence rather than a new result.
The chain to audit is `L057 → L024 (via L034, L038–L041, L030) → L023 → L056 → L074`, plus
`L070`/`L072` (`2m² + 11 ≤ 3n + 10m`). Nothing marks it conditional and there is no unfinished
proof beneath it, so either it is a correct (possibly known) bound or one of
`L034`/`L040`/`L041`/`L024` mis-encodes its object. Treat it as a **research claim to verify**,
not as an established literature theorem from this repo alone.

`Gct/L016` is dead (`L016Refutation` proves its negation via the `1×1` case); `L020` is the
corrected version. The ruling `Gct/README.md`/`Library/README.md` cited by `Defs` are absent from
the tree.

## 4. What is *not* in the proof-complexity route

- No random restrictions/switching lemma in `ProofComplexity/` (the switching lemma is in
  `CircuitLowerBounds`, and is closed there); the expander existence proof is a union bound over
  8 permutations (`ExpanderAssembly`).
- `L020` (rank route) and `L036` (size route) both concern bit pigeonhole but are not composed
  into a rank→size theorem; `L042` composes degree→size instead.
- The plain PHP bound (`L017`) never uses a Res(⊕) Haken argument: it goes expanders (`L043`) →
  no low-degree PC (`L046`) → re-typing (`L047`) → degree-to-size (`L042`).
- The bit-PHP picture is three separate results: (a) rank ≥ `2^l/4` (`BitPHP.bphp_rank`),
  (b) a Θ(n³) axiom-counting baseline (`bphp_size`), (c) `exp(2^l/(32768 l²))` size (`L036` via
  `L031`–`L035`). Rank and size are never composed in scope.
- **Semantic weakening is the fault line.** `Search/L004Refutation` proves there is *no*
  superpolynomial Res(lin)/ℤ lower bound on bit pigeonhole under semantic weakening (polynomial
  dag refutations exist), and `L051` proves Res(k,⊕) with full semantic weakening refutes any
  width-`k` formula in ≤ `2m+1` lines. A lower bound must say which weakening relation it uses.
- The `Search/` helpers are consumed by `Library/L090`, `L102`–`L112`, `L116`, so they are not
  unreferenced.
- The base resolution system has no weakening rule; weakening is semantic in Res(⊕)/Res(lin), and
  syntactic simulations pay a factor (`LinBridge`).
- **Docstrings lag the proofs.** `LiftRankPlan` says “Nothing here is a recorded lemma”,
  `LiftQuadDefs` says “conjecture until the checker accepts it”, `Hierarchy/Draft` says “NOTHING
  here is a result of the fleet” — yet `L065`, `L072`, `L074`, `sosWall_root` are proved from
  those interfaces. `DegSizePlan` says “Nothing here is proved except two glue facts”, but
  `DegSizeSim`/`Gain`/`Rank`/`Arith`/`Assembly` prove the plan statements and
  `degree_to_size`. Likewise `Switching/Plan`/`Core`/`Round` still say “CONJECTURE” although
  `CoreSem.switchingSem` is proved and `Library/L034` consumes it; `Approx`, `Counting` and
  `ParitySmol` carry “helper, no statement may use it” boilerplate while being load-bearing for
  `L005`/`L007`/`L008`/`L032`. Trust the proof term over the label.
- **Missing ruling files.** Seven `Defs/` modules cite `ProofComplexity/README.md` or
  `Search/README.md`; neither exists in the tree (only `lean/PEqualNP/Outside/README.md`).
- **Unrefereed sources.** The main bit-PHP/degree-to-size chains rest on arXiv:2609.23015 and
  arXiv:2610.00837. The kernel checks statements against the repo's definitions, not the papers.

## 5. Checker versus mathematics

The checker verifies:

1. the file builds in the pinned Lean/Mathlib;
2. no `sorry`, no forbidden axiom, no `native_decide`;
3. the theorem statement is exactly the recorded statement, read against `PEqualNP.Defs` and
   Mathlib only;
4. the project declarations it rests on are kernel-rechecked;
5. a `MANIFEST` of source hashes.

It does **not** verify:

- that the paper attribution in a docstring is correct;
- that a route's headline is true (only its leaves);
- that a `Stmt…` interface is discharged (check the `L` file);
- that a “for every graph” statement matches the intended graph class (read the hypotheses);
- that the statement's implication direction is the useful one (a one-way `→` can be vacuous for
  a constant-false circuit; an `↔` is stronger).

## 6. Practical reading rule

When a file says “checked”, ask:

1. Is it `L_`, `R_`, or `V_`? (`R_` is a cut, `V_` is a certificate.)
2. Does the statement match the paper's claim, or a smaller lemma?
3. Does it import only `Defs`/helpers, or is it a top-level route statement?
4. Is there an `L` file that discharges its `Stmt…` hypotheses?
5. Is the final theorem `↔` or only `→`? Is the circuit model the intended one (`Monotone2`,
   `FanInTwo`, strict, `AndCount`)?
