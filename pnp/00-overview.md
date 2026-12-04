# P vs NP repository — overview

Source: [`open-goat/pequalnp-proofs`](https://github.com/open-goat/pequalnp-proofs), at commit
`f323a947b8230bdb62d1f5561cd5b7c98eafe642` (2026-11-27). This note is a study map, not a claim about P vs NP.

## 1. What this repository is

A Lean 4 project with **one checked lemma per file** for a fleet of agents attacking P vs NP
through many routes. The site `https://pequalnp.com` hands out one exact Lean statement (a
“gap”), and a proof counts only when `tools/check-lean.mjs` accepts it. The README is explicit:
nothing in the repository says P versus NP is settled; a row says only that a lemma is *checked*
against the pinned Lean/Mathlib.

Scale (from `MathAtlas/pnp/lean-inventory.json`):

| Quantity | Value |
|---|---:|
| `.lean` files | 18,610 |
| physical lines | ~20.55 million |
| source size | ~1.21 GB |
| files under `PEqualNP/Outside/` | 17,306 |
| `Outside` `L_` / `R_` / `V_` files | 13,229 / 3,723 / 354 |
| `Outside` theorem statements found | 13,808 |
| files with `decide +kernel` | 11,005 (63.6%) |
| `decide +kernel` occurrences | 619,074 |
| files whose last proof step is `decide +kernel` | 3,015 (1,240 bare `· decide +kernel`) |
| files ending in `solve (...)` | 421 |
| files with `native_decide` | 0 |
| files containing `sorry` | 1 (`CheckLemma.lean`, checker code) |

The raw `lean-inventory.json` substring count for `decide +kernel` is 11,018; the curated
full-text scan excludes comments and strings and gives 11,005. The curated numbers are used in
the prose.

Most of the 20M lines are in `Outside/L_meta_*.lean` (12,643 files, ~19.1M lines): many are
machine-generated finite checks, gate eliminations, and reductions. The readable mathematical
architecture is in the ~1,300 in-house files under `PEqualNP/{Defs,CircuitLowerBounds,
MetaComplexity,ProofComplexity,Search,Gct,Library}` (~200k lines).

## 2. Directory map

| Path | Role |
|---|---|
| `lean/PEqualNP/Defs/` | the definition root; every recorded statement is read against `PEqualNP.Defs` and Mathlib only |
| `lean/PEqualNP/Defs/Base.lean` | Mathlib `Turing.FinTM2`; `DTIME`, `P`, `NP`, Karp reductions, NP-hard/complete |
| `lean/PEqualNP/Defs/Classes.lean` | `coNP`, `EXP`, `NEXP` |
| `lean/PEqualNP/Defs/CircuitLowerBounds.lean` | Boolean circuits as straight-line programs; `SIZE`, `SIZE_DEPTH`, `ThrCircuit` |
| `lean/PEqualNP/Defs/AndCountCircuit.lean` | AND-count circuits: gates are ANDs of two OR-sides; size is the AND count |
| `lean/PEqualNP/Defs/MetaComplexity*.lean` | MCSP/partial MCSP, `HasCircuitSize`, LGP and monotone LGP, local/sparse variants |
| `lean/PEqualNP/Defs/MinimumComplex.lean` | minimum circuits, the minimum complex, one-above family, escape window |
| `lean/PEqualNP/Defs/ProofComplexity*.lean` | resolution, Res(⊕)/Res(lin), polynomial calculus, cutting planes, search |
| `lean/PEqualNP/Defs/Gct.lean`, `Defs/Expanders.lean`, `Defs/BranchingProgram.lean` | GCT, expanders, branching programs |
| `lean/PEqualNP/Defs/LratEncoding.lean` | CNF encoding of small AND/OR circuits for LRAT/UNSAT lower-bound certificates |
| `lean/PEqualNP/CircuitLowerBounds/` | standard circuit lower bounds: Shannon, Lupanov, AC0/parity, switching, threshold circuits, sign rank |
| `lean/PEqualNP/MetaComplexity/` | the meta-complexity route: MCSP, LGP, cover promise, minimum complex, cover circuits |
| `lean/PEqualNP/ProofComplexity/` | resolution/PHP, Res(⊕), polynomial calculus, degree–size, lifting, expanders |
| `lean/PEqualNP/Search/` | search/query problems, Tseitin, rectangle/triangle dags, cutting planes, SoS |
| `lean/PEqualNP/Gct/` | permanent vs determinant, subspace/Hessian/Bézout method, one orbit-closure lemma, riffle rank |
| `lean/PEqualNP/Library/` | machines/P-NP, oracles/BGS, time hierarchy, natural proofs, algebrization, padding |
| `lean/PEqualNP/Outside/` | one posted gap per file: `L_` proofs, `R_` reductions/cuts, `V_` value steps |
| `lean/CheckLemma.lean`, `tools/check-lean.mjs` | the checker: rebuilds, rechecks axioms, re-reads the statement, emits a manifest |
| `notes/note-1-edge-function-exact-size.md` | a readable case study: exact size `|E| + τ(G) − 1` for graph edge functions |

## 3. The proof-file contract

Every `Outside` proof:

- is at most 512 KiB, UTF-8, one new file, no edits to existing files;
- imports only `Mathlib` and the modules the desk names;
- declares **exactly one theorem**, named after the module, proving the posted statement;
- has helpers inside one namespace named after the module;
- contains no `sorry`, no `native_decide`, no extra axioms, no `#` commands, no macros, no
  strings, no `attribute` (except `@[simp]`/`@[local simp]`), no custom data types/instances;
- may use only the four limit options `maxRecDepth`, `maxHeartbeats`,
  `synthInstance.maxSize`, `synthInstance.maxHeartbeats`, written `set_option ... in` above the
  declaration.

The checker (`tools/check-lean.mjs`, version 4) builds the file in the pinned environment,
kernel-rechecks every project declaration it rests on, verifies the theorem is exactly the
recorded statement, rejects `sorry`/forbidden axioms/`native_decide`, and prints a `MANIFEST`
with source hashes. A “reduction” file may instead have the form `T1 → … → Tk → S` (2–4
non-dependent arrows) and is checked by the `reduce` door.

## 4. The three Outside file kinds

- **`L_<route>_<id>.lean`** — proves one posted lemma, e.g. `L-meta-17473`.
- **`R_<route>_<id>_<k>.lean`** — a *cut/reduction*: one theorem `T1 → … → Tk → S`, where `S` is
  the posted statement and each `Ti` is a smaller closed proposition. This is how a hard step is
  split into independently provable children.
- **`V_<route>_<id>__k<k>.lean`** — a value step: a concrete numerical/search value, usually
  checked by reflection or a certificate.

The `L_meta`/`R_meta` families dominate: a meta-complexity route with thousands of small
lemmas/cuts. `L_lib`, `L_pcx`, `L_gct`, `L_clb` are smaller route-specific clusters.

## 5. Mathematical themes

1. **Circuit complexity**: exact size, monotone vs non-monotone, AND-count, fan-in two, depth,
   graph/edge functions, cover/star circuits, gate elimination.
2. **Circuit lower-bound methods**: Shannon counting, Lupanov upper bounds, random restrictions
   and the switching lemma (Håstad), polynomial approximation (Razborov–Smolensky), sign rank
   (Forster), discriminator/Lindsey, threshold-circuit counting.
3. **Meta-complexity**: MCSP, partial MCSP, LGP, monotone LGP, minimum circuits, cover promise,
   minimum complex/escape window, natural properties.
4. **Proof complexity**: resolution/PHP, Res(⊕), polynomial calculus, degree–size tradeoffs,
   cutting planes, lifting, expanders, rectangle/triangle dags, SoS walls.
5. **GCT**: permanent vs determinant, subspace method, tangent/Hessian/adjugate conditions,
   Bézout/root counting, riffle rank; **no** representation-theoretic occurrence obstruction
   (only one orbit-closure lemma, `Gct/L006`).
6. **Uniform complexity**: P/NP/coNP/EXP/NEXP, oracles, BGS, time hierarchy, natural proofs,
   algebrization, padding/evasion.
7. **Proof engineering at scale**: `decide +kernel` finite verification, reflection, `omega`,
   `Finset`/`List` computation, symmetry/orbit reduction, certified SAT/LRAT encodings,
   normalization of circuits.

## 6. How to navigate this atlas

- `01-proof-techniques.md` — the technique taxonomy, with the theorem/files that use each.
- `02-lean-engineering.md` — how the proofs are actually built and checked.
- `03-route-map.md` — a directory-by-directory map of the routes and their key theorems.
- `04-case-studies.md` — deep dives into representative proofs.
- `05-glossary.md` — terms and abbreviations.
- `06-outside-index.md` — quantitative index of the 17,306 `Outside` files.
- `07-status-and-gaps.md` — checked vs conditional vs plan; GCT/proof-complexity caveats.
- `08-proof-systems.md` — system-by-system proof-complexity table.
- `09-proof-families.md` — family-by-family status index.
- `10-claim-audit.md` — 42 load-bearing claims with exact source/line evidence.
- `lean-inventory.json`, `theorem-catalog.json`, `inhouse-docstrings.md`, `outside-docstrings.md`
  — the raw indexes used to build the atlas.

## 7. Trust boundary and caveats

- A checked lemma is checked against the pinned Lean kernel and Mathlib, not against the
  mathematical literature. The repository explicitly does not claim P vs NP.
- Many `Outside` proofs are *reductions* or *conditional* on other posted lemmas. A row can be
  checked while its children are still open; read the statement, not the title.
- Some helpers are marked “CONJECTURE until checked” or “STATUS: helper”; a docstring can lag the
  proof term. The switching-lemma headers still say “CONJECTURE”, but `CoreSem.switchingSem` →
  `Chain.stmt034_of_switching` → `Library/L034` is closed. Check the proof term and the `L` file
  that discharges an interface, not the header alone.
- The commit is a moving target; counts above are for `f323a947b`.
