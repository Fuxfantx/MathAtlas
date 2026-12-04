# Audit — round 18

> Historical checkpoint from the 20-round build. The “Atlas Markdown files: 22” row below refers
> to that checkpoint; the published atlas has 50 Markdown files. The current link/JSON/stale-name
> check is `scripts/check_links.py` (or `make check`).

Purpose: check the atlas's factual anchors against the repositories, and record what was
verified vs. what remains a summary. This is evidence for the final readiness decision, not a
proof of the mathematics.

## 1. Pins and sources

| Repo | Commit |
|---|---|
| `lsernau/grh-lean` | `72fead102f663d5c7a407964a13dc0cf9d977207` |
| `openai/math` | `3344da59991ed94f9ba711217b29c1d760badfa6` |
| `open-goat/pequalnp-proofs` | `f323a947b8230bdb62d1f5561cd5b7c98eafe642` |

`formalization.yaml` at the OAI pin: 225 `main_results`, 186 `sources`, `review.status:
unchecked`, `automation: agent`, `scope: "Partial progress."`

## 2. Count checks (recomputed)

| Quantity | Value | Status |
|---|---:|---|
| GRH `.lean` files | 794 | confirmed |
| GRH physical lines | 112,827 | corrected (earlier 113,621 double-counted a final line per file) |
| OAI `.lean` files under `lean/OAI` | 188,622 | confirmed |
| OAI discipline directories | 30 | confirmed |
| OAI `require` lines | 35 | confirmed |
| OAI `lean_lib` targets | 28 | confirmed |
| `OAI.lean` imports | 928 | confirmed |
| Disciplines imported by `OAI.lean` | 24 / 30 | confirmed |
| `formalization.yaml` main results | 225 | confirmed |
| `docs/NNN.md` scope notes | 248 | confirmed |
| Comparator statements listed in docs | 464 | confirmed |
| Curated technique entries | 248 | confirmed (one per doc) |
| Flashcards | 275 | confirmed |
| Cross-repo technique cards | 49 | confirmed |
| Self-tests | 5 | confirmed |
| Atlas Markdown files | 22 | confirmed |

## 3. Path checks

- **All 225 `main_results` entries**: `file` and `comparator_config` exist in the git tree at
  `lean/`. No missing paths.
- **All 464 comparator statements listed in `docs`**: the target `.lean` file exists under
  `lean/ComparatorChallenges/`. No missing files.
- **All 248 `docs/NNN.md`**: present and parsed; every one has a `### NNN` entry in
  `oai/02-techniques.md`.
- **GRH key declarations**: `Data.short_forms`, `Data.enough_forms`,
  `Data.integral_forms_long`, `star_inequality`, `Data.heightPerRow_le`, `Data.remainder_eq`,
  `entireL_ne_zero_of_primeError_le`, `IsPolar.exists_window_sub_mul_le`, `New.grh`,
  `Data.seesaw` all found in `grh-compact/src`.
- **Internal Markdown links**: no broken links in `README.md`/`READY.md`; two apparent misses in
  `oai/00-overview.md` are illustrative links inside a fenced code block, not live links.

## 4. Spot-checks of technique entries

Checked against the corresponding `docs/NNN.md`/source scope:

| Entry | Check |
|---|---|
| 003 | `7/8` uniform zero-free, `11/12` alternate, Siegel-zero gap. Matches. |
| 066 | Lean only chart-retraction compactness, not bounded klt complements. Matches. |
| 102 | UGC reduction parameters, `F₂^s` translations. Matches. |
| 140 | `Ad²` memory, `Ω_A(d log(1/ε))` samples. Matches. |
| 172 | Tensor-field classification, cospherical, ≤5 points on a circle. Matches. |
| 205 | `S_n` tensor square for `n∉{2,4,9}`, staircase Saxl. Matches. |
| 227 | Poincaré gap for `β<1`, ratio cutoff `β<1/2`, critical `n^{2/3±ε}` window. Matches. |
| 260 | Conditional asymptotically-flat reduction, not general Bondi–Penrose. Matches. |
| 266 | Lean ≤5 MUBs, not the claimed 3. Matches. |
| 301 | Only ideal transport, not full trace-cone classification. Matches. |
| 331 | Reflexive midpoint convexity, no AUC renorming, diamond `√(1+k/12)`. Matches. |
| 379 | `VF⊊VBP⊊VP⊊VNP`, Hamiltonian/permanent bounds, FFT, `ω=9/4`. Matches. |

## 5. Corrections made this round

1. Fixed the comparator-link parser: `file` now comes from the URL path, not the link text.
   This removed 26 false "missing comparator" reports. All 464 now resolve.
2. Corrected the GRH physical-line count from 113,621 to 112,827 (the earlier count added one
   line per file).
3. Normalized the doc-181 entry heading to `### 181` so the coverage counter sees all 248.
4. Updated `README.md`, `CORE.md`, `READY.md`, and `progress.md` with the final coverage/status.

## 6. What this audit does *not* establish

- It does not re-prove any theorem or re-run Lean/Comparator.
- It checks paths, counts, declarations, and selected summaries, not the semantic correctness of
  all 248 entries.
- The GRH repository remains a **claimed** proof; Lean acceptance is evidence about the formal
  artifact, not peer review.
- OAI remains `review.status: unchecked`; the atlas preserves that caveat.

## 7. Verdict

The atlas is internally consistent, covers all 248 documented OAI results, has verified anchors
for the GRH proof spine, and has no broken live links. It is ready to support the real task, with
the caveats above.

## 8. Round-20 completion checklist

| Check | Result |
|---|---|
| All Markdown files decode as UTF-8 | 25 / 25 |
| `docs/NNN.md` coverage | 248 / 248 |
| Catalog table rows | 248 unique |
| OAI main-result paths/configs | 225 / 225 found |
| Comparator statements from docs | 464 / 464 found |
| Flashcards | 275 |
| Cross-repo technique cards | 49 at round 20; 55 after the P vs NP addition |
| Rapid-index terms | 130 |
| Self-tests | 5 |
| GRH key declarations present | 10 / 10 |
| Broken live links (README/READY) | 0 |
| Unresolved open markers | none observed in the audited files |

**Assessment.** Within the scope of a recognition-and-recall study of the pinned trees, the
documented material is complete for the studied commits. This is not a verification of the
underlying mathematics; the caveats in §6 remain in force for any mathematical use.

## 9. P vs NP proof-study audit (2026-11-28)

**Pin.** `open-goat/pequalnp-proofs` at `f323a947b` (2026-11-27).

**Counts (full-text scan of the tree).**

| Quantity | Value | Status |
|---|---:|---|
| Lean files | 18,610 | confirmed |
| Physical lines | ~20.55M | confirmed |
| `Outside` files | 17,306 | confirmed |
| `L_` / `R_` / `V_` | 13,229 / 3,723 / 354 | confirmed |
| `Outside` theorem statements | 13,808 | confirmed |
| files with exactly one top-level theorem | 17,290 / 17,306 | confirmed (14 legacy, 2 bundles) |
| `decide +kernel` occurrences | 619,074 in 11,005 files | confirmed |
| last proof step `decide +kernel` | 3,015 | confirmed |
| `native_decide` | 0 | confirmed |
| `sorry` | 1 file (`CheckLemma.lean`, checker code) | confirmed |

**Spot checks.**

- Switching lemma: `CoreSem.switchingSem` (`Switching/CoreSem.lean:134`) →
  `Chain.stmt034_of_switching` (`Switching/Chain.lean:12`) → `Library/L034`; headers in
  `Plan`/`Core`/`Round` still say “CONJECTURE” and are stale. Verified by reading the three
  declarations.
- `Gct/L016` is dead; `L020` is a corrected restatement. `Gct/L056`/`L074` are unconditional in
  Lean and stronger than the docstring's Landsberg–Manivel–Ressayre attribution; flagged for
  external review.
- No representation-theoretic occurrence/multiplicity API under `Gct/`; the route is
  Hessian/adjugate/subspace/Bézout. This corrects an earlier atlas draft.
- `Gct`/`Library` have no `sorry`/`axiom`/`native_decide`; one `axiom` exists in
  `Defs/ProofComplexityLinK.lean`, out of that scope.
- `L_meta_8545` proves the cover circuit `Monotone2`, `graphFun`, `HasStarProfile`, size
  `≤ |E| + τ − 1`; `L_meta_5274` proves `8 ≤ nAnd` and `18 ≤ nOr` on the 26-input Singer graph.
- `L_meta_17473`/`17475` are the same template (49 of 4,850 lines differ), ranges 11–14 and 15–18;
  `Plane` gives `19 ≤ size` for normalized circuits of size ≤ 20. The `L-meta-2379` 21-AND step is
  not on `main`.

**Path/encoding checks.** All 14 `pnp/*.md` decode as UTF-8 with no replacement characters; the
new Markdown links resolve; the P vs NP source row and commit are in `sources.md`. A 42-row
claim/source table is in `pnp/10-claim-audit.md`.

**Completion checklist.**

| Check | Result |
|---|---|
| Atlas Markdown files under `pnp/` | 14 |
| Case studies | 21 |
| Technique taxonomy entries | 38 |
| Source-audited claims | 42 |
| Route map / glossary / Outside index | present |
| Recognition cues | 55 |
| Mathlib cache restored | yes |
| Representative Lean targets built | 5 (`L112`, `L034`, `L009`, `L115`, `Gct/L064`) |
| Repo worktree clean | yes |
| Broken pnp links / UTF-8 replacement chars | 0 / 0 |

**Limits.** Counts come from a Python full-text scan and the generated JSON indexes; not every one
of the 13,808 statements was read. The atlas records techniques and status, not a re-proof of the
mathematics. The cleanup removed `lean/.lake`, but on 2026-11-28 the proxy recovered,
`tools/pnp.sh setup` restored Mathlib's cache, and `lake build PEqualNP.MetaComplexity.L112`,
`PEqualNP.Library.L034`, `PEqualNP.ProofComplexity.L009`, and
`PEqualNP.Library.L115`/`PEqualNP.Gct.L064` completed successfully. A fresh checker run per
theorem is still not part of this audit.
