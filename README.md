# MathAtlas

[English](README.md) | [简体中文](README_zh.md)

[![License: MIT-0](https://img.shields.io/badge/License-MIT--0-blue.svg)](LICENSE)
[![Lean 4](https://img.shields.io/badge/Lean-4-8a2be2.svg)](https://lean-lang.org/)
[![Status: research atlas](https://img.shields.io/badge/status-research%20atlas-orange.svg)](#status-and-trust-model)

**A navigation and recall atlas for the mathematical technology in three large Lean 4
repositories.** It records what is there, what it is called, what it does, and where to find it,
so that a later task can start from a map instead of a cold read.

MathAtlas is a study artifact, not a proof checker, not a replacement for the source
repositories, and not an independent endorsement of any theorem stated in them.

## What is in the atlas

| Area | Source repository | What this atlas adds |
|---|---|---|
| **GRH-compact** | [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean) | The claimed GRH proof spine, a module-by-module map of `src/New`, a map of the supporting `src/Lib`, Lean idioms, and a reuse guide. |
| **OpenAI/math** | [`openai/math`](https://github.com/openai/math) | A 248-entry catalog of `lean/docs/NNN.md` scope notes, technique synthesis by discipline, the Lean library layout, and a reuse guide. |
| **P vs NP fleet** | [`open-goat/pequalnp-proofs`](https://github.com/open-goat/pequalnp-proofs) | A route map, a 38-technique taxonomy, 21 worked case studies, a glossary, an `Outside` index, proof-system and proof-family tables, a 42-claim audit, and raw per-file indexes. |
| **Cross-repo techniques** | all three | 55 technique cards with what/where/recall cues. |
| **Recall material** | all three | Flashcards, rapid indexes, and self-tests for retrieval practice. |

## Quick start

1. Read [`CORE.md`](CORE.md) — the one-page recall skeleton.
2. Read [`READY.md`](READY.md) — the readiness brief and the three artifacts in one paragraph each.
3. Pick a route:
   - **GRH:** [`grh/00-architecture.md`](grh/00-architecture.md) → [`grh/01-new-proof.md`](grh/01-new-proof.md) → [`grh/02-lib-map.md`](grh/02-lib-map.md).
   - **OpenAI/math:** [`oai/00-overview.md`](oai/00-overview.md) → [`oai/01-catalog.md`](oai/01-catalog.md) → [`oai/02-techniques.md`](oai/02-techniques.md).
   - **P vs NP:** [`pnp/00-overview.md`](pnp/00-overview.md) → [`pnp/03-route-map.md`](pnp/03-route-map.md) → [`pnp/01-proof-techniques.md`](pnp/01-proof-techniques.md).
4. Use [`techniques/index.md`](techniques/index.md) when you remember the technique name but not
   the repository, and [`recall/flashcards.md`](recall/flashcards.md) to test recall.

## Sources and pins

The atlas is pinned to specific commits so counts and line references remain reproducible.

| Repository | Commit studied | Commit date |
|---|---|---|
| `lsernau/grh-lean` | `72fead102f663d5c7a407964a13dc0cf9d977207` | 2026-11-25 |
| `openai/math` | `3344da59991ed94f9ba711217b29c1d760badfa6` | 2026-11-24 |
| `open-goat/pequalnp-proofs` | `f323a947b8230bdb62d1f5561cd5b7c98eafe642` | 2026-11-27 |

See [`sources.md`](sources.md) for the repository layout used by each citation and for the
citation conventions. Counts are recomputed from the pinned trees and recorded in
[`AUDIT.md`](AUDIT.md).

## Repository layout

```text
MathAtlas/
├── README.md                 this file (English)
├── README_zh.md              Chinese translation
├── LICENSE                   MIT No Attribution (MIT-0)
├── CITATION.cff              citation metadata
├── CHANGELOG.md              release notes
├── CONTRIBUTING.md           correction and contribution guide
├── CODE_OF_CONDUCT.md        community expectations
├── CORE.md                   dense recall skeleton
├── READY.md                  one-page readiness brief
├── AUDIT.md                  path/count/declaration audit
├── progress.md               study log for the 20-round build
├── fleet-playbook.md         field notes from the P vs NP Desk
├── sources.md                links, pins, citation conventions
├── grh/                      GRH-compact: architecture, proof map, library map
├── oai/                      OpenAI/math: overview, catalog, techniques, Lean map
├── pnp/                      P vs NP: overview, techniques, route map, case studies
├── techniques/               cross-repo technique cards
├── recall/                   flashcards, rapid indexes, self-tests
├── Makefile                  `make check`
├── scripts/check_links.py    local link/JSON/stale-name check
└── .github/                  CI, issue and pull-request templates
```

The two largest files are generated indexes:

- `pnp/lean-inventory.json` — per-file size, line, import, and feature counts for 18,610 Lean
  files.
- `pnp/theorem-catalog.json` — docstrings plus 13,808 `Outside` theorem statements.

They are intentionally committed so the atlas can be audited without cloning the source repos.

## Status and trust model

- **GRH-compact** claims a proof of GRH for all Dirichlet L-functions. Lean accepts the files at
  the pinned commit according to the project, but this atlas records *what the argument is*; it
  does not independently verify the theorem.
- **OpenAI/math** is heterogeneous. At the pin, `formalization.yaml` reports
  `review.status: unchecked`, `automation: agent`, and `scope: partial`; many entries formalize a
  supporting estimate rather than the headline result.
- **pequalnp-proofs** is a fleet of one-file Lean lemmas. A merged file means its exact statement
  passed the checker; it does not mean a route is complete, and the repository explicitly does not
  claim P vs NP is settled.

The atlas is a **navigation and recognition tool**. It does not replay the source proofs, and it
does not replace the checker in the source repository. Where a claim matters, follow the cited
file and line, then check the source at the pinned commit.

### Labels used in this atlas

| Label | Meaning |
|---|---|
| **Checked in source** | The source repository's checker accepted a file with that exact theorem at the pinned commit. This is a statement about the file, not a completed route or an independent verification. |
| **Source claim** | The source project or its documentation asserts it; MathAtlas reports it without independently confirming the mathematics. |
| **Atlas summary** | A navigation aid written for this atlas, derived from reading the cited files. It can be incomplete or wrong; the source wins. |
| **Open / planned** | Not checked at the pinned commit, or explicitly marked as a plan, conjecture, or suggested route. |

## Documentation conventions

- All documents are UTF-8 with LF line endings and no BOM.
- Do not paste output from a console code page as document text; when a Unicode character matters,
  write the character correctly or refer to its code point.
- Do not leave unresolved markers, empty sections, or unexplained angle-bracket text.
- Keep wording defensive: distinguish “the source claims”, “Lean checked this file”, “this atlas
  summarizes”, and “still open”. Do not present a plan, conjecture, or docstring as a checked
  theorem.
- Run the local checks with `python3 scripts/check_links.py` or `make check`.

## Citation

If you use MathAtlas in academic or technical work, cite it via [`CITATION.cff`](CITATION.cff).
For the underlying repositories, cite the original projects and the commits listed above.

## Contributing

Corrections, broken-link reports, and additional technique cards are welcome. Please read
[`CONTRIBUTING.md`](CONTRIBUTING.md) first. The core rule is simple: every new factual claim must
carry a repository, file path, and (where possible) a line or declaration anchor.

## License

MathAtlas is released under the **MIT No Attribution (MIT-0)** license. See [`LICENSE`](LICENSE).
You may use, modify, and redistribute the atlas without attribution; attribution is appreciated
but not required.

The source repositories keep their own licenses and citation requirements. This license covers
the atlas text and the derived indexes as descriptions of those repositories; it does not relicense
the upstream Lean sources, quotations, or third-party material. When in doubt, follow the upstream
repository's license and the citation conventions in [`sources.md`](sources.md).
