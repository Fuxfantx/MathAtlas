# P vs NP repo — study atlas

A study of the **proof techniques and Lean engineering** in
[`open-goat/pequalnp-proofs`](https://github.com/open-goat/pequalnp-proofs) at commit
`f323a947b8230bdb62d1f5561cd5b7c98eafe642`. It is a companion to the earlier `grh`/`oai` atlas,
not a claim about P vs NP.

## Files

| File | Content |
|---|---|
| `00-overview.md` | what the repository is, scale, directory map, checker contract, trust caveats |
| `01-proof-techniques.md` | 38 mathematical techniques (circuit lower bounds, proof complexity, GCT, barriers, meta-complexity) with paths |
| `02-lean-engineering.md` | circuit/AndCount data structures, `decide +kernel`, `omega`, normalization, symmetry certificates, LRAT, performance |
| `03-route-map.md` | directory-by-directory route map and how the routes connect |
| `04-case-studies.md` | 21 deep dives: graph exact size, cover/star, fooling sets, projective plane, gate deletion, synthesis, Haken/PHP, Res(⊕), rectangle dags, GCT subspace/Hessian, BGS/algebrization, MCSP locality, degree-to-size, SoS wall, promise cover/LGP, ReadTwo trees, Tseitin/Duplicator, expanders |
| `05-glossary.md` | terms used in statements |
| `06-outside-index.md` | quantitative index of the 17,306 Outside files and proof shapes |
| `07-status-and-gaps.md` | checked vs conditional vs plan; GCT/proof-complexity caveats |
| `08-proof-systems.md` | resolution/Res(⊕)/PC/CP/SoS/rectangle-dag table |
| `09-proof-families.md` | family-by-family index with status and caveats |
| `10-claim-audit.md` | 42 load-bearing claims with exact source/line evidence |
| `lean-inventory.json` | per-file size/lines/imports/feature counts for all 18,610 Lean files |
| `theorem-catalog.json` | per-file docstring + main theorem statement (13,808 Outside theorems) |
| `inhouse-docstrings.md` | 897 docstrings of the in-house modules |
| `outside-docstrings.md` | 76 unique docstrings from `Outside` (the rest are generated/repeated) |

## Scale studied

- 18,610 Lean files, ~20.55M physical lines, ~1.21 GB.
- 17,306 files under `PEqualNP/Outside/`: 13,229 `L_` proofs, 3,723 `R_` cuts, 354 `V_` value
  steps.
- 13,808 Outside theorem statements; 11,005 files use `decide +kernel` (619,074 occurrences);
  3,015 files' last proof step is a `decide` step; 0 use `native_decide`.
- In-house readable modules: `Defs` 86 files, `CircuitLowerBounds` 70, `MetaComplexity` 432,
  `ProofComplexity` 171, `Search` 41, `Gct` 224, `Library` 277 (about 200k lines).

## Method

1. Parsed every Lean file into `lean-inventory.json` and `theorem-catalog.json`.
2. Extracted module docstrings into the two digest files; read the in-house route docs and key
   declarations.
3. Read representative proofs end to end (not every line of all 20M): the exact graph-function
   family, cover/star circuits, edge ownership, the 26-input fooling set, the 42-input
   projective-plane normalization/orbit proof, gate deletion, the 6-input exhaustive synthesis,
   and the route-level proof-complexity/GCT/Library docs.
4. Wrote the technique taxonomy and case studies, separating **checked theorem**, **plan/
   conjecture**, and **helper** status.
5. Re-opened the load-bearing declarations and recorded exact source/line evidence in
   `10-claim-audit.md` (42 rows).
6. Restored Mathlib's cache and built `PEqualNP.MetaComplexity.L112` and
   `PEqualNP.Library.L034` as smoke tests.

## What is definitely established

- The repository is a fleet of one-file Lean lemmas; a merged file means its stated lemma is
  checked, not that P vs NP is resolved.
- The checker contract is strict: one theorem per file, no `sorry`, no `native_decide`, only the
  three standard axioms, pinned Lean 4.36.0/Mathlib, and a statement read against `PEqualNP.Defs`.
- The main mathematical routes are: circuit lower bounds, meta-complexity/MCSP/LGP, proof
  complexity, search/query/proof systems, GCT, and uniform-complexity barriers.
- The dominant proof-engineering pattern is finite verification/reflection (`decide +kernel`), with
  `omega` assembly; large searches are normalized and/or symmetry-reduced first.
- The 42-input projective-plane route uses a `Circuit → AndCountCircuit` conversion, a
  `normalizeSingleton` normal form, and a finite `Plane` theorem proved by graph-orbit transport
  plus kernel base cases. At this commit the 19/20-AND case and the 21-AND conclusion are still
  open (the `L-meta-2379` step is not on `main`).

## What is not established / limitations

- This atlas is a **human-readable summary**, not a re-check of the proofs. It does not run Lean.
- Not every one of the 13,808 Outside theorems was read; the atlas samples the structural proofs
  and uses the in-house docstrings for the rest. `10-claim-audit.md` records 42 load-bearing
  claims with exact source/line evidence; the raw indexes are provided so any other file can be
  checked later.
- Some helper modules are marked as plans/conjectures; a docstring can lag the proof term. The
  switching-lemma headers still say “CONJECTURE”, but `CoreSem.switchingSem` →
  `Chain.stmt034_of_switching` → `Library/L034` is closed. Always check the proof term and the
  `L` file that discharges an interface, not the header alone.
- The commit is a moving target; counts/hashes are for `f323a947b`.
- The cleanup removed `lean/.lake` (and the old `.pnp` scratch tree). On 2026-11-28 the proxy
  recovered and `tools/pnp.sh setup` succeeded: Mathlib's prebuilt cache was restored.
  `lake build PEqualNP.MetaComplexity.L112` (5,157 jobs), `PEqualNP.Library.L034` (18,447,
  switching), `PEqualNP.ProofComplexity.L009` (6,667, Haken), and
  `PEqualNP.Library.L115`/`PEqualNP.Gct.L064` (18,499, SoS+GCT) all completed successfully.
  The atlas still summarizes proof structure rather than replaying every theorem; a future Desk
  check can now build.

## Suggested reading order

1. `00-overview.md`.
2. `03-route-map.md` for the landscape.
3. `01-proof-techniques.md` for the method you need.
4. `04-case-studies.md` for worked examples.
5. `08-proof-systems.md` for the proof-complexity table; `09-proof-families.md` for status;
   `10-claim-audit.md` for exact source/line evidence.
6. `02-lean-engineering.md` before writing a proof.
7. `05-glossary.md` as a lookup; `../recall/pnp-rapid-index.md` for one-line cues.

## Completion status (2026-11-28)

The proof-study atlas is complete for the pinned commit `f323a947b` as a **navigation and
technique atlas**: 21 case studies, 38 technique entries, 42 audited claims, route map, glossary,
Outside index, and 55 recognition cues. Mathlib's cache was restored and five representative
targets were built (`MetaComplexity.L112`, `Library.L034`, `ProofComplexity.L009`,
`Library.L115`, `Gct.L064`). This is not a full checker run over all 13,808 statements; the raw
indexes and `10-claim-audit.md` make any further spot-check cheap. The repo is ready for the next
Desk step.
