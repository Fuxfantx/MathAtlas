# Outside proofs — quantitative index

The `Outside/` tree is the fleet's raw output: 17,306 files, 20.34M lines, 1.20 GB at commit
`f323a947b`. This note is a *navigation index*, not a summary of all 13,808 theorem statements.
Use it to choose a file to read; use `theorem-catalog.json` for the exact statement.

## 1. File families

| Family | Files | Lines | Size | Median lines | Role |
|---|---:|---:|---:|---:|---|
| `L_meta_*` | 12,643 | 19,135,539 | 1.10 GB | 568 | posted meta/circuit lemmas; many finite checks |
| `R_meta_*` | 3,723 | 445,168 | 32.5 MB | 41 | cuts/reductions `T1→…→Tk→S` |
| `V_meta_*` | 354 | 315,818 | 48.1 MB | 554 | value steps / concrete certificates |
| `L_lib_*` | 358 | 191,451 | 8.7 MB | 336 | library route lemmas (P/NP/oracles/hierarchy) |
| `L_pcx_*` | 126 | 163,523 | 8.1 MB | — | proof-complexity route |
| `L_gct_*` | 65 | 32,398 | 2.2 MB | — | GCT route |
| `L_clb_*` | 37 | 57,883 | 2.8 MB | — | circuit-lower-bound route |
| all | 17,306 | 20,341,780 | 1.20 GB | 188 | |

The median `L_meta` file is 568 lines; the median `R_meta` cut is 41. There are 6,520 files under
50 lines and 826 at 5,000 lines or more.

## 2. Statement keywords (Outside only)

Counts are files whose recorded statement contains the keyword (from `theorem-catalog.json`),
so they overlap:

| Keyword | Files | Typical meaning |
|---|---:|---|
| `Circuit` | 10,094 | circuit object/statement |
| `size` | 6,862 | size bound |
| `Gate` | 3,529 | gate list / gate semantics |
| `Monotone2` | 2,956 | monotone fan-in-two circuit |
| `circuitFun` | 700 | function computed by a circuit |
| `Cover` | 632 | cover/cover promise/cover circuit |
| `SimpleGraph` | 461 | graph statement |
| `star` | 140 | star profile / star cover |
| `ncard` | 140 | finite cardinality |
| `ProofComplexity` | 127 | proof-complexity object |
| `Clause` | 117 | resolution/CNF clause |
| `graphFun` | 109 | graph edge function |
| `AndCountCircuit` | 54 | normalized AND-count circuit |
| `PHP` | 46 | pigeonhole principle |
| `Polynomial` | 45 | polynomial calculus / polynomial object |
| `VertexCover` | 37 | vertex cover |
| `Search` | 35 | search/query route |
| `Formula` | 32 | CNF formula |
| `ReadTwo` | 18 | read-2 proof tree |
| `Rank` | 17 | rank-based argument |
| `Lrat` | 17 | LRAT/CNF certificate |
| `Gct` | 10 | GCT object |
| `Width` | 4 | resolution width |
| `BranchingProgram` | 2 | branching program |

At the *file feature* level (inventory, not statement text), 1,233 files mention
`EdgeOwnership`, 2,082 mention `TopForm`, 241 mention `ReadTwo`, 136 mention
`AndCountCircuit`, and 39 mention `Lrat`.

## 3. Proof-shape distribution

Exact last-non-comment-step counts from a full-text scan:

| Last step | Files |
|---|---:|
| `decide +kernel` | 3,015 (1,240 are a bare `· decide +kernel`) |
| `solve (...)` | 421 |
| `omega`/named lemma/reduction | remainder |

(`lean-inventory.json` is a raw substring count and reports 11,018 files; the full-text scan below
excludes comments and strings and gives 11,005. Use the curated numbers here.)

`decide +kernel` occurs 619,074 times in 11,005 files: 77.1% of `L_` files, 94.4% of `V_`, but
only 12.7% of `R_`. `omega` appears in 65.0% of `L_`, 44.4% of `R_`, 60.2% of `V_`. Options:
6,597 files set `maxRecDepth` (310,365 occurrences); 6,507 set `maxHeartbeats` (291,334);
`native_decide` appears in zero files.
This is a **reflection-heavy** corpus: most short steps are finite computations; the long proofs
are the structural/reduction work. Two regimes: 3,128 files with a `decide` tail and at most 128
lines are the “finite check” population; 4,135 files over 2,048 lines are the “long reduction”
population.

## 4. What to read for a given technique

| Need | Start with |
|---|---|
| finite circuit lower bound / exact search | `L_meta_16463`, `L_meta_17473`, `L_meta_5274` |
| gate deletion / normalization | `L_meta_17881`, `L_meta_8545` |
| star profile / cover circuit | `L_meta_8545`, `L_meta_1599`, `L_meta_17473` |
| projective-plane / 42-input | `L_meta_17473`, `L_meta_17475`, `L_meta_17567`, `L_meta_18099` |
| fooling set / AND patterns | `L_meta_5274` |
| monotone conversion / exact size | `L_meta_16463`, `L_meta_113`, `L_meta_115` |
| reductions/cuts | any `R_meta_*` (median 41 lines) |
| value certificate | any `V_meta_*` |
| library route | `L_lib_*` |
| proof complexity | `L_pcx_*` |
| GCT | `L_gct_*` |
| AC0/threshold/circuit | `L_clb_*` |

**Catalogue truncation.** The `theorem-catalog.json` statements are capped at 1,600 characters
(the maximum observed is exactly 1,600), so a long statement may be cut. Always read the `.lean`
source for the full statement, especially for `have`-laden reduction types.

## 5. Largest files (navigate, don't read linearly)

The largest files are 9,000–11,400 lines: `L_meta_8973`, `L_meta_701`, `L_meta_10422`,
`L_meta_10938`, `L_meta_10992`, `L_meta_10736`, `L_meta_540`, `L_meta_514`, `L_meta_10586`,
`L_meta_4369`, `L_meta_3091`, `L_meta_3760`, `L_meta_26225`, `L_meta_18487`, `L_meta_10526`.
They are usually large finite tables/search certificates; inspect the theorem statement and the
first/last 50 lines before committing to a full read.

## 6. What this index does and does not show

- It shows **where the mass is**: 12,643 `L_meta` files and 3,723 cuts; most proof lines are in
  finite checks/gate eliminations, not in the readable in-house modules.
- It does not show **mathematical dependency**: a file can be checked while its children are
  open. Read the statement and imports; `R_` files are cuts, not closures.
- The keyword counts are syntactic; a statement can mention `Circuit` without a lower bound.
- Use `theorem-catalog.json` for exact statements and `lean-inventory.json` for per-file features.
