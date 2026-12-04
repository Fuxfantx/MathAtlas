# Sources and pins

## Repositories

| Repo | URL | Commit studied | Commit date |
|---|---|---|---|
| `lsernau/grh-lean` | https://github.com/lsernau/grh-lean | `72fead102f663d5c7a407964a13dc0cf9d977207` | 2026-11-25 |
| `openai/math` | https://github.com/openai/math | `3344da59991ed94f9ba711217b29c1d760badfa6` | 2026-11-24 |
| `open-goat/pequalnp-proofs` | https://github.com/open-goat/pequalnp-proofs | `f323a947b8230bdb62d1f5561cd5b7c98eafe642` | 2026-11-27 |

- GRH project directory: `grh-compact/`.
- OpenAI Lean library: `lean/`; umbrella import `lean/OAI.lean`; catalog
  `lean/formalization.yaml`; scope notes `lean/docs/NNN.md`; comparator statements
  `lean/ComparatorChallenges/`.
- P vs NP fleet: upstream `open-goat/pequalnp-proofs`; Lean root `lean/PEqualNP/`; one-file
  proofs in `lean/PEqualNP/Outside/`; checker `tools/check-lean.mjs`.

## Construction workspace

The source repositories were shallow-cloned into a temporary workspace during construction; that
workspace is not part of the published atlas. The durable outputs are the JSON indexes under
`pnp/` and the Markdown notes in this repository.

- `grh-lean/` — shallow clone of the GRH development.
- `oai-math/` — partial clone (`--filter=blob:none --sparse`) with `lean/docs`,
  `lean/ComparatorChallenges`, and catalog files checked out. Source files were fetched on demand
  with `git show HEAD:<path>` or by adding a sparse path.

## Derived data

| File | What it is |
|---|---|
| `pnp/lean-inventory.json` | per-file size/lines/imports/feature counts for 18,610 P vs NP Lean files |
| `pnp/theorem-catalog.json` | per-file docstrings + 13,808 Outside theorem statements |
| `pnp/inhouse-docstrings.md` | 897 in-house module docstrings |
| `pnp/outside-docstrings.md` | 76 unique Outside docstrings |

## Citation convention in this atlas

- GRH file references are relative to `grh-compact/`, e.g. `src/New/Main.lean`.
- OpenAI file references are relative to `lean/`, e.g. `OAI/Analysis/...` or `docs/003.md`.
- P vs NP file references are relative to `pequalnp-proofs/lean/PEqualNP/`, e.g.
  `Outside/L_meta_5274.lean` or `MetaComplexity/L104.lean`; repo-root references use
  `tools/...` or `notes/...`.
- Quotes from repository prose are in quotation marks; all other text is our summary.
