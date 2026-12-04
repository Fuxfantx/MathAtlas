# P vs NP repository — case studies

Twenty-one representative proofs, chosen to show a *technique* rather than to summarize a route. Each
case gives the statement, the mathematical idea, the Lean engineering, and what is reusable.
Paths are relative to `pequalnp-proofs/lean/PEqualNP/`.

## Case 1. Exact circuit size of the graph edge function

**Statements.** For a graph `G` on `n` vertices, let
`f_G(x) = OR_{uv∈E(G)} (x_u ∧ x_v)`. With fan-in-two AND/OR/NOT gates and every gate counted:

- forests: every circuit has size at least `|E| + τ(G) − 1` (`MetaComplexity/L104`), where `τ`
  is the vertex cover number;
- paths: exactly `n + ⌊n/2⌋ − 2` (`L102`);
- cycles (`n ≥ 5`): exactly `n + ⌈n/2⌉ − 1` (`L106`);
- long-thread graphs plus isolated vertices: a linear lower bound
  `|A| + |E| + τ(G) − 1` (`L204`);
- upper bound: for every vertex cover `T`, a circuit of size `|E| + |T| − 1` (`L105`), and a
  monotone one of the same size (`L154`);
- on girth ≥ 9 with hubs far apart, NOT gates never save a gate (`L113`).

**Idea.** Induct on the graph by **gate elimination**. Every graph in the class has a *good leaf*
(a leaf whose neighbour has at most one further neighbour, or two leaves at one vertex) or a
*run* (six vertices in a path whose inner four have degree 2). Fixing the input at a good leaf
deletes enough gates to pay for that edge and its share of the vertex cover; a run is handled by
a "deep step" on its four inner vertices. The numerical 7 enters only in the graph lemma that
finds a run, not in the circuit lemmas. The class is closed under deleting vertices, which the
induction needs.

**Lean engineering.** `SimpleGraph` with `edgeFinset`, `neighborSet`, `degree`, `Walk.IsCycle`;
`HasCircuitSize` from `Defs/MetaComplexity`. The forest proof (`Helpers/ForestBound`) is a strong
induction on `m = |E|` in `claimQ`: `forest_good_leaf` supplies either a good leaf `l--p` or a
run; `restrict_false` deletes `lp` after fixing `l=false`; `restrict_true` deletes the edges at
`p` and inserts `p` into the free-OR set `A`; `cov_insert`/`cov_swap` update the vertex-cover
lower bound; `ncard_del1`/`ncard_del2` handle the edge count; `omega` closes the arithmetic. The
no-edge case uses `Support.dep_lower_set`. `L154` builds the explicit cover circuit and proves it
is NOT-free. `L113` first transforms an arbitrary circuit into a monotone one of no larger size
on the girth/hub class.

**Why it matters.** This is a rare *exact* circuit-size result for an infinite family, with an
unrestricted basis (NOT allowed), proved by a structural graph induction rather than a
restriction/randomization argument. The note `notes/note-1-edge-function-exact-size.md` is the
readable account and explicitly says the result is linear and does not bear on superlinear lower
bounds.

## Case 2. Cover/star circuit upper bound

**Statement** (`Outside/L_meta_8545`):

```
∀ n (G : SimpleGraph (Fin n)),
  ∃ C, Monotone2 C ∧ circuitFun n C = graphFun G ∅ ∧
       HasStarProfile n G C ∧
       C.size ≤ G.edgeFinset.card + G.vertexCoverNum.toNat − 1
```

**Idea.** Given a vertex cover `T`, compute
`OR_{t∈T} (x_t ∧ OR_{u∈N(t), u not already handled} x_u)`. Each cover vertex contributes one
AND gate; the OR chains and the final OR add the remaining gates. The resulting monotone circuit
has a **star profile**: the edges owned by the gate centered at `t` all share `t`.

**Lean engineering.** The proof builds an explicit `List Gate` from the cover and owner lists,
with an invariant over the processed owners: the last wire is the OR over the owner gadgets. It
proves `Monotone2`, the function equality (`funext x` plus the invariant), `HasStarProfile`
(using the owner invariant), and the size bound by `omega` from
`sumN_le`/`edgeFinset.card`. The graph is a `SimpleGraph (Fin n)`; the cover is a `Finset`.

**Reuse.** This is the canonical *upper-bound* circuit for graph functions. It is the model for
the star-profile lower-bound arguments: the upper bound shows the star profile is attainable at
`|E| + τ − 1`; a matching lower bound shows no circuit with fewer AND gates can have it.

## Case 3. Every edge is owned by an AND gate

**Statement** (`Outside/L_meta_1599`):

```
∀ n (G : SimpleGraph (Fin n)) (C : Circuit),
  AndOrOnly C → circuitFun n C = graphFun G ∅ →
  EveryEdgeOwned n G C
```

**Idea.** For an edge `uv`, the input `1_uv` (true exactly at `u,v`) makes the circuit true.
Follow a proof path from the output backwards; take a *minimal* AND gate on that path that is
true at `1_uv` (no AND gate in its strict cone is true). That gate **owns** `uv`. Thus every
edge is owned.

**Lean engineering.** `pairInput`, `gateVal`, `InCone`, `Owns`, `EveryEdgeOwned` from
`Defs/EdgeOwnership`. The proof is by contradiction: if an edge is not owned, every AND gate on
its proof path has a true AND below it, giving an infinite descent or a contradiction with
minimality. The `AndOrOnly` hypothesis is `Monotone2`-lite; constants/copies are handled by the
`gateAt`/`getD` semantics.

**Reuse.** Combined with `HasStarProfile` and a perfect matching, this yields the matching lower
bound `ν ≤ nAnd`. It is the bridge from “circuit computes the edge function” to “AND gates cover
edges”.

## Case 4. Fooling-set lower bound for a 26-input graph

**Statement** (`Outside/L_meta_5274`): for the 26-input Singer graph (13 points + 13 lines,
lines of size 4), every `IsAO2` circuit that is true on all incidence pairs and false on all
“quadrangles” has at least **8 AND gates** and **18 OR gates**.

**Idea.** There are 130 quadrangles (`Fin 10 × Fin 13`). For each quadrangle `Q`, evaluate the
circuit on its falsifying input `quadInput Q` and record, for every AND gate, one selected input
that makes the gate true (`pickOf`). This gives a map
`Φ : Fin 10 × Fin 13 → ({j // gate j is AND} → Bool)`. If two quadrangles `Q1,Q2` had the same
pattern, choose a point `p ∈ Q1 \ Q2` and a line `l ∈ Q2` missing `p`; the OR input
`zOr (quadInput Q1) (quadInput Q2)` contains the incidence `p,l`, so the circuit is true on it.
But with the same AND-gate pattern, the selected evaluation of the OR equals the OR of the two
false evaluations, contradiction. Hence `Φ` is injective, so `130 ≤ 2^nAnd`; if `nAnd ≤ 7`,
`2^7 = 128 < 130`, contradiction.

**Lean engineering.** `Circuit`, `IsAO2`, `pickOf`, `evSel`, `zOr`, `quadInput`, `Qof`,
`Qof_inj`; `Fintype.card_le_of_injective`; `omega`/`Nat.pow_le_pow_right` for the final count.
The proof is a finite combinatorial argument, not a `decide +kernel` enumeration.

The OR bound is a separate **sensitivity** argument: fix a rejecting input `z0` with 19 false
coordinates, show every false coordinate is sensitive at the output, and count OR gates
(`sens`, `S0 ⊆ sens C z0 S0 C.output`).

**Reuse.** This is the cleanest template for **protocol-partition/fooling-set** lower bounds:
construct many false inputs, show any two can be ORed to a true input, inject their AND-gate
patterns, and count. It does not require a perfect matching or star profile. The `sens` operator
is reusable for OR-gate/sensitivity bounds.

## Case 5. Projective plane of order 4: 19 ≤ size under size ≤ 20

**Statements.** `Outside/L_meta_17473` and `L_meta_17475` prove, for the 42-input incidence
function of PG(2,4), that a normalized `AndCountCircuit` computing it has size at least 19
(`Plane`), and combine it with `nAnd ≤ 18` to get a contradiction. The 21-AND-gate case is the
open step `L-meta-2379` at this commit (no file on `main`).

**Idea.** Normalize a `Monotone2` circuit to an `AndCountCircuit` (`Convert`), then to a
canonical form (`normalizeSingleton`: empty output variables, singleton gates false, disjoint
sides). The `Plane` theorem is a **finite model-checking modulo symmetry** argument:

- `AdjEquiv e` is an automorphism of the incidence graph.
- `SingleOrbit`: every vertex is `e 0` for some automorphism `e`.
- `PairOrbit`: every nonincident point-line pair is `(e 0, e 22)` for some automorphism.
- `TwoOrbit`: the two-point strip of every line is an orbit of the active line.
- `AllFive`: every five-point active configuration reduces to the `Six` configuration.
- `Stage`, `floor_one`, `floor_two`, `floor_three` prove lower bounds on the active graph by
  induction/transport (`lower_transport`); `Stage.from_certified_orbits` (line 4426) is the
  lifter that combines `single`, `pair`, `five` with `normalize_exact`/`plane_unique`/`base_h1`.
- The base cases (`root_cards`, `root_neigh`, `Plane`) are `decide +kernel`.

The conclusion also gives support inequalities: each vertex appears in at most `size − 16` gates,
and each nonincident point-line pair in at most `size − 14` gates. `L_meta_17567` adds a
structural witness: a non-output gate reads both endpoints of six plane edges before any output
gate sees them (`Floor.floor_certificate` + `Origins.residual_path_witness`).

**Lean engineering.** `AndCountCircuit`, `Convert`, `ActiveNorm.normalizeSingleton`, `AdjEquiv`,
`Finset.image`, `Lower`/`activeGraph`, `decide +kernel` with chunked `maxRecDepth 20000`
(and `10000` in the edge chunks) plus `maxHeartbeats 0`. The final `bound` is `by_contra` + `omega`. `L_meta_17473` and `L_meta_17475`
are the same 4,850-line template. A raw diff shows 55 changed lines, but after normalizing the
`17473`/`17475` namespace rename only the final 11–14 vs 15–18 threshold line differs: it is one
template, instantiated twice.

**Reuse.** This is the template for the 21-AND-gate problem: (i) convert/normalize, (ii) reduce
the finite search by graph automorphisms, (iii) kernel-check base cases, (iv) transport lower
bounds, (v) combine with the support inequalities. The missing 19/20 cases are the hard part;
the 21 case needs a stronger finite/structural argument.

## Case 6. Deleting an unread gate

**Statement** (`Outside/L_meta_17881`): if an `IsAO2` circuit has a gate that is not read by any
output path (a “dead” gate), one can delete it and shift later wire indices; the resulting circuit
is still `IsAO2`, computes the same function on the tested inputs, has size one less, and
`nAnd` drops by at most one.

**Idea.** Pick the largest unused gate `k`; no later gate reads it. Delete gate `k` and shift
every wire index above `n+k` down by one (`delDead`/`shiftW`). The evaluation on the selected
inputs is preserved because the deleted gate was unread; the `nAnd` count drops by at most one.

**Lean engineering.** `delDead`, `shiftW`, `shiftGate`, `packOp`/`packStep` (a bit-packed
evaluation of a list of gates), `packed_eq` (packed evaluation equals the fold), `andCount_delete`
(count of ANDs in `eraseIdx` drops by at most one). The proof is a mix of `List` induction and
`omega`; `by_contra`/`Finset.max'` finds the largest unused gate.

**Reuse.** This is a general **gate-elimination/normalization** lemma: dead gates can be removed
without increasing the AND count. It supports minimal-counterexample arguments and the
“one new file per gap” normalization pipeline.

## Case 7. Certified exhaustive synthesis for a 6-input function

**Statement** (`Outside/L_meta_16463`): for the specific 6-input Boolean function with truth-table
mask `4008372960 * 2^32 + 4007717536`, every circuit of size `s` can be replaced by a monotone
circuit of size at most `s` computing the same function.

**Idea.** Encode each wire’s truth table as a 30-bit `BitVec` (two 30-bit halves: the function and
its negation). `ops x y` lists `x∧y`, `x∨y`, `x∧¬y`, `y∧¬x`; `sep`/`cuts` compress a set of
available functions into a 30-bit “difference” mask. `build`/`live` define an exhaustive search
for a circuit of `k` gates; `compress`, `live_card`, `live_separates`, `first_live` prove the
search is complete/pruned correctly. The final `search_complete` and `decide +kernel` check the
specific mask.

**Lean engineering.** `BitVec 60`, `Finset`, `List` permutations, `Finset.card` lemmas,
`decide +kernel` for the finite case; a large `optimized`/`dispatch` search with proof-carrying
pruning. The generic mechanism is `MetaComplexity/Helpers/TableSearch`: a truth table is a `Nat`
bitmask (`tabs` mirrors `Circuit.wires`), `reach` is a DFS over tables reachable by `k` gates,
`reach_sound` says a real circuit of `≤ k` gates makes the search succeed, and `lower_of_search`
turns `reach … = false` into `¬ HasCircuitSize n f k`. The six-input file is one large
instantiation of that pattern.

**Reuse.** This is the template for **certified exhaustive circuit synthesis**: bit-parallel
truth tables, a completeness theorem for the search, and a kernel-checked final instance. It is
the opposite end of the spectrum from the structural gate-elimination proofs.

## Case 8. Haken/Beame–Pitassi pigeonhole resolution lower bound

**Statements.** `ProofComplexity/L009` gives an exponential lower bound for resolution
refutations of PHP; `L008` is the width–size tradeoff; `L011` is the wide-clause lemma.

**Idea.** A resolution refutation of `PHP(n+1,n)` must have a wide clause. Fix a partial matching
`ρ` of pigeons to holes. A **critical assignment** is an equivalence `e : Fin (n+1) ≃ Option
(Fin n)`: all but one pigeon are seated. `Imp ρ S C` says every critical assignment extending
`ρ` and seating all pigeons of `S` satisfies `C`; a “medium” clause has a least implying set of
intermediate size. The surviving clauses are those avoiding `ρ` and still wide on the free
pigeons/holes. A free pair in the monotone image of a constant fraction of survivors is added to
`ρ`; each step multiplies the number of survivors by at most `73/81`. After `(n+1)/3` steps a
survivor still exists by the wide-clause lemma, so the refutation has at least
`(81/73)^((n+1)/3)` clauses (hence `2^{εn}`).

**Lean engineering.** `Clause V` as a finite set of literals; `IsRefutation` as a list with an
index map; `Critical` has `asg`, `Ext`, `freeP`, `freeH`, `Imp`, `mono`, `exists_min_imp`,
`medium_or_small`, `exists_medium`; `WideClause.medium_wide` proves a medium clause is wide by
swapping a pigeon with free pigeons (`mem_mono_of_swap`); `Greedy` has `surv_card_le`,
`greedy_step`, `greedy`, `greedy_bound` and the real-exponential `real_bound`. The final arithmetic
uses `Finset` cardinality, `Fintype` sums and `nlinarith`.

**Reuse.** The critical-assignment/restriction method is reusable for any PHP-style resolution
lower bound; the `WideClause` lemma is the combinatorial heart.

## Case 9. Res(⊕) bit pigeonhole: rank of linear forms

**Statements.** `ProofComplexity/L020`–`L023` prove exponential lower bounds for Res(⊕)
refutations of bit PHP; `L032`/`L036`/`L037` give the row-linear/degree-to-size chain.

**Idea.** A Res(⊕) line is a disjunction of affine equations over `ZMod 2`. Define the rank of
the linear forms in a line. A refutation of bit PHP must have a line of rank at least `2^l/4`
(the “walk” from the empty clause to the axioms preserves local consistency and injectivity on a
closure set). Counting over the free bits (Erdős–Littlewood–Offord/Sperner) shows the walk can
always continue, so no short refutation exists.

**Lean engineering.** `LinClause`, `IsLinRefutation`, `Closure`, `Rank`, `RowLinear`, `IsRowLinear`;
`MvPolynomial` over `ZMod 2` for the polynomial-calculus link; `Finset` sums and binomial
estimates. The `Search/Helpers/Width/{LO,Walk}` files contain the ELTO/Sperner bound.

**Reuse.** The rank/closure walk is the standard Res(⊕) lower-bound technique; the Lean
definitions are reusable for other linear proof systems.

## Case 10. Rectangle/triangle dags

**Statements.** `Search/Helpers/RectConv` converts a Res(lin) refutation of width `w` into a
rectangle dag of size `length × poly((2|V|M+1)^w)`. `Search/Helpers/BW`/`BWTri` prove lower
bounds for rectangle/triangle dags via rank/counting. `Search/L002Refutation` is a **separate**
result: Tseitin formulas on split grids have no width-`k` resolution refutation (via Duplicator),
so width-`k` resolution saturation does not decide 3-SAT. Do not conflate the two.

**Idea.** Split the variables into two players’ halves. A line of a Res(lin) refutation is cut
into pieces on which the first player’s partial sums are fixed: `aval`/`bval` are the two players’
partial sums, `lineVec` is the value vector, and `piece` is the set of points with a fixed value
vector; `piece_rect` proves a piece is a rectangle. A derived line is covered by `rectChain`
pieces of its premises. `RectConv.resLinQ_to_rectDag` assembles a rectangle dag of size
`|π| · poly((2|V|M+1)^w)`. On the Beame–Whitmeyer side, `BW/Core` uses `covLE` covers,
`core`/`bad_bound`, a `run`/`Inv` construction and `node_bound`/`total` to prove
`adag_lower'`; `BW/Count` supplies `eqd_rank`/`rank_bound` and the `4·rank²` edge-list bound.

**Lean engineering.** `Point`, `Rectangle`, `Triangle`, `Cover`, `Rank`, `Finset` cardinality;
`RectConv` uses `Finset`/`Finsupp` sums and a `poly` bound; `BW` uses a rank function and a
counting lemma. The core files are `RectConv`, `BW/Count`, `BW/Core`, `BWTri/Core`,
`BWTri/Bridge`, `BW/Bridge`.

**Reuse.** This is the bridge from algebraic proof complexity to communication/rectangle lower
bounds; useful whenever a Res(lin) refutation can be simulated by a rectangle dag.

## Case 11. GCT: subspace method for the permanent

**Statements.** `Gct/L035` (subspace reduction), `L044` (ceiling), `L050` (cone reduction),
`L061` (Fermat), `L062`, `L064` (assembly: `3n ≥ 2m² − 10m + 11`).

**Idea.** If `perm_m` has a determinantal expression of size `n`, then at a zero `y` of the
permanent, the affine space `y + L` on which the determinant’s linear part vanishes lies in the
zero set of `perm_m`, with `dim L ≥ m² − n` (rank–nullity). Conversely, a uniform bound on the
dimension of any linear space through a zero inside `{perm=0}` gives a lower bound on `n`. At the
special zero `J − mE_11`, the space splits into a `4(m−1)`-dimensional part plus a space of
`(m−1)×(m−1)` matrices killing the second and third power sums; the Fermat lemma bounds the
latter by `(m−1)²/3`.

**The smooth-form chain (`L024`).** A separate, more analytic route is:

1. `L057`: for every `R` there are arbitrarily large `m` and an affine substitution turning
   `perm_m` into a smooth form `G` of degree `r` in `d` variables with `(r−1)(d−1) ≥ R m²`; the
   form is a linear section of a block sum of `r × r` subpermanents (`Rung/BlockPerm`).
2. `L034`: a smooth complex form of degree `r` in `h+2` variables has `(r−1)^(h+1)` simple polar
   points (a chart plus `h` polar directions; H4 `L047`, chart `L048`, assembly `L049`).
3. `L040`: the determinant side of those polar points satisfies a weighted count
   `S.card * p^(h+1) * q^(2n) * (p+q) ≤ 2^h * q^(h+2) * (p+q)^(2n)`, built from weighted Bézout.
4. `L038` is elementary Bézout `|S| ≤ ∏(D_i+1)`; `L039` is weighted Bézout
   `|S| * ∏ w_j ≤ ∏ D_i`.
5. `L041`: the arithmetic of the weighted count gives `(r−1)(h+1) ≤ 11n`; hence `L024`:
   `(r−1)(d−1) ≤ 11n`.
6. `L056`/`L074` combine `L057`, `L024` and `L023` (closure under affine substitutions) to get
   the border bound `∀R, eventually R·m² ≤ n`.

**Lean engineering.** `MvPolynomial (Fin k) ℂ`, `Module.finrank`, `Submodule`, `pderiv`,
Hessians, `Matrix.adjugate`, tangent spaces; `L018` uses the inverse function theorem for a
smooth hypersurface. `L040`/`L041` use weighted Bézout and explicit arithmetic; `L034` uses the
H4/chart construction. The assembly `Helpers/MainAssembly` combines the dimension bounds with
`omega`/`nlinarith`.

**Reuse.** The subspace method is a general GCT lower-bound technique; `L035`/`L044`/`L050` are
reusable for any homogeneous polynomial and determinantal expression. The border version
`L056`/`L074` is unconditional in Lean and stronger than the docstring's
Landsberg–Manivel–Ressayre attribution, but may be a known consequence of the quoted `Ω(m³)`
border bound; audit `L057 → L024 → L023 → L056 → L074` before citing.

## Case 12. Oracle separation and natural-proof vacuity

**Oracle separation** (`Library/L072`, `Helpers/BGSSeparation`): enumerate oracle machines with
polynomial time bounds; diagonalize to build `B` with a language in `NP^B \ P^B`; pad to get `A`
with `P^A = NP^A`. Lean: oracle machines as data, `Accepts M A t x`, locality of queries
(`runFrom_congr`), a recursive oracle construction on lengths.

**Natural proofs** (`Library/Helpers/NaturalVacuous`, `L093`): the natural-proofs hypothesis asks
for a large family of truth tables fooling every small circuit, where circuits may use one MOD 2
gate of unbounded fan-in. There are only `2^n` seeds and the tables are vectors over `F_2`; some
nonempty set of positions has the same parity on every table, so one MOD 2 gate accepts all or
none of them, and exactly half of all strings. Hence no such family exists in this model. This is
a **definitional artifact** of the gate set, not a formalization of Razborov–Rudich; the real
barrier content is the fan-in-two conditional `L086`/`L087`.

**Reuse.** The oracle construction is a template for relativization/barrier results; the natural
proofs note is a compact example of a counting/linear-algebra barrier. Both are useful for
recognizing *why* a route cannot settle P vs NP.

## Case 13. Locality obstruction for parity → partial MCSP

**Statements.** For `2a < b`, no `q`-local map with `q^b ≤ n^a` reduces parity on `n` bits to
partial MCSP at large `n` while (i) output length is at most `n^c + c` and (ii) the all-false
input's image has a consistent circuit of at most `q (log n + 1)^c` gates (`MetaComplexity/L033`).
The chain has both directions: `L050` gives an explicit fixed-format `q`-local construction, and
`L051` shows the core hypotheses are satisfiable; `L035` is the assembly of the chain, and `L045`
refutes the locality-2 “private witness” form.

**Idea.** `QueryLocal n q w` means every output bit of `w` depends on at most `q` input bits. Send
all odd-parity inputs into partial MCSP. The all-false input maps to an instance of the fixed
format (unary bound `s`, `false`, a partial truth table). It is a nonmember, and the parity
structure forces `2^((n−3q)/(4q)) ≤ 8q(s+1) · (# circuits with s gates on log M inputs)`
(`L030`/`L036`). If `q` is small (the `q^b ≤ n^a` regime with `2a < b`), the right side grows too
slowly to cover the left, contradiction. The construction `L050`/`L051` shows the obstruction is
quantitative, not a missing definition.

**The coding lemma behind it.** `L027`: a set of cube points with no two neighbours, each
nonmember excluded by a subcube fixing at most `k` coordinates, has at most
`2k · 2^(m − m/(2k))` points. `L028` is the parity corollary: parity is not a small union of
width-`k` CNFs.

**Lean engineering.** `QueryLocal`, `PartialMCSP`, `encodePartial`, `HasCircuitSize`;
`L029` (`LocalFormat`) shows a local map of odd inputs lands in the instance format once
`2q(log M+2) < n`; `L030`/`L036` (`LocalCore`/`LocalCoreWf`) prove the core inequality;
`L033` (`LocalClose`) is the asymptotic no-go; `L050` (`LocalWitness.fixed_format`) is the
explicit construction; `L051` shows the hypotheses are satisfiable; `L045`
(`LocalPrivate2.not_private_two`) refutes locality 2. The proof is a mix of `Finset` counting,
`Nat.log` arithmetic, and `by_contra`.

**Reuse.** This is the template for a **local-reduction counting obstruction**: define the local
map, force the image of a convenient input into a canonical format, count the possible images, and
compare exponents. It is also a warning: a “private witness” strengthening can be false while the
quantitative theorem is true.

## Case 14. Oracle separation: BGS enumeration, diagonal, and padding

**Statements.** `Library/L058` enumerates the oracle polynomial-time languages: there are
`g : ℕ → Language Bool → Language Bool` and polynomial bounds `q` such that every `L ∈ P^A` is
`g i A`, and `g i A` depends on the oracle only through a finite set `Q` of strings with
`Q.card ≤ (q i).eval |x|`. `L059` diagonalizes: some oracle `B` puts the length test
`{x | ∃ w ∈ B, |w| = |x|}` outside `P^B`. `L060` puts the same test inside `NP^B` (the witness is
the string `w` of the same length). `L062` concludes `∃ B, P^B ≠ NP^B`. In the other direction,
`L061`/`L072` build a padded oracle `A` with `P^A = NP^A`; `L077` is the algebrizing analogue
`NP^E ⊆ P^A` for a multilinear extension `E`.

**Idea.** This is the classic Baker–Gill–Solovay pair. The enumeration half is not a universal
machine: it codes a machine, a polynomial bound, and a finite oracle-lookup table into a countable
family, and proves locality (`runFrom_congr`: two oracles agreeing on the queried strings give
the same run). The diagonal half defines `B` by recursion on length so that the length test
disagrees with every enumerated `P^B` decider. The padding half defines `A` so that every
`NP^A` verifier is simulated by a `P^A` decider with a padded witness index; no universal machine
is needed because the code `(i,j,k)` carries the verifier, witness bound, and padding exponent.

**Lean engineering.** `Defs/Base`/`Defs/Oracle` provide `OracleP`/`OracleNP`; `OracleClock`
provides `Accepts`, `runFrom`, `queries`, and `runFrom_congr`; `BGSDiagonal` constructs `B` by
length recursion; `BGSSeparation` assembles `L058`+`L059`+`L060`; `L072` is the padded-oracle
construction; `L077` uses `FieldCodes`, `AlgExtension`, `extOracle`, and
`IsMultiquadraticExtension`. The proofs are mostly `Finset`/`Polynomial` arithmetic plus
well-founded recursion on lengths.

**Reuse.** The enumeration+locality+diagonal pattern is reusable for any relativization result;
the padding pattern is reusable for separation/collapse constructions. The algebrization file is
a technical extension, not a claim that P vs NP is resolved.

## Case 15. GCT Hessian/adjugate at singular points

**Statements.** `Gct/L018`: a polynomial vanishing on a smooth hypersurface `{p=0}` near `x` has
zero derivative along the tangent space at `x` (inverse function theorem). `L020`: for `n ≥ 2`
and a singular `M`, the adjugate of `M` kills the radical of the Hessian of the determinant at
`M` (`adj(M) E = 0 = E adj(M)`). `L019`: if `M` is singular with nonzero adjugate,
`adj(M) A0 = 0 = A0 adj(M)`, and `A0 ≠ 0`, then any space `D` with `D A0 = 0 = A0 D` and
`D M ∈ adj(M) · Mat` has `dim D + 3 ≤ 2n`. `L021`: if `perm_m = det A` and `2n ≤ m² + 1`, then at
every zero of `perm_m` with full-rank Hessian, the adjugate of `A(y)` kills the constant part
`A0` on both sides. `L061` (Fermat): a complex linear space on which both
`∑ x_i²` and `∑ x_i³` vanish has `3 dim W ≤ M`. `L062`: at
`Sigma_m = all ones except 1−m at (0,0)`, `dim L ≤ 4n + F`; `L064` assembles the
`3n ≥ 2m² − 10m + 11` bound.

**Idea.** This is the **singular-point/Hessian** method, distinct from the subspace dimension
method. At a singular zero of the permanent, the determinant's Hessian has a kernel; the
adjugate conditions constrain the constant part of the affine matrix. A transvection argument
reduces `M` to a diagonal matrix, where the determinant's second derivatives are explicit, giving
`L020`. The homogenized determinant `det(s A0 + L(z)) = s^(n−m) perm(z)` has a Hessian at
`(1,y)` with kernel `(1, −c y)`; the rank bound forces a kernel vector of `Q J`, a multiple of
`(1+c)A0 − cA(y)`, and `L020` finishes (`L021`). The Fermat/Kneser lemma bounds the remaining
block dimension (`L061`), and `L062` turns it into the `4n + F` bound at `Sigma_m`.

**Lean engineering.** `MvPolynomial (Fin k) ℂ`, `Matrix.adjugate`, `pderiv`, Hessians,
`Submodule.finrank`; `Helpers/Tangent` (inverse function theorem), `Helpers/DetHessian`,
`PermHessian`, `HessKernel`, `DimCount`, `FermatFromKneser`, `SigmaReduction`,
`MainAssembly`. `L018` uses Mathlib's inverse function theorem; `L020` uses transvections;
`L061` reduces to Kneser for codes over `ℂ` (`L065`/`L066`).

**Reuse.** The tangent/adjugate/Hessian package is reusable for any determinantal lower bound
based on singular points; `L061` is a reusable Fermat/Kneser dimension bound. This route is
analytic/algebraic, not representation-theoretic.

## Case 16. Degree-to-size simulation for Res(⊕)

**Statements.** `DegSizeAssembly.degree_to_size`: let `F` be a CNF of width at most `w`, `π` a
Res(⊕) refutation, and suppose there is **no** polynomial-calculus refutation of `cnfSystem F`
of degree `D`; if `32w ≤ D` and `32 ≤ D`, then
`exp(D² / (1024·|V|)) ≤ |π|`. `assembly` is the more general criterion
`1 ≤ |π| · (1 − eta(|V|,K))^t` under `K + max(2t+2, t+w) ≤ D`. The chain leading there is
`DegSizeSim.simulation_refutation`, `DegSizeGain.gain`/`greedy`/`common`,
`DegSizeRank.monoRank_used`/`rankRetention_used`, `DegSizeArith.final_of_assembly`.

**Idea.** A short Res(⊕) refutation is simulated by a low-degree polynomial-calculus refutation.
At each simulation step, affine approximators replace a line by a polynomial; `absorb` lets a
member of the degree-closed space be multiplied by any polynomial inside the degree cap.
`gain` says one more affine factor removes half of the rank-one degree lower bound; `greedy`
iterates this to bring the error rank below `h_K·(1−η)^t`; `common` supplies the common
multiplier. `rank_retention` is the linear-algebra engine for the three-term property
`K(a+b) ⊓ (K a ⊔ K b) ≤ K a`; `EchelonNF` supplies the degree-refining monomial normal form used
by the H2 link. The final arithmetic is `final_of_assembly`/`degree_to_size`.

**Lean engineering.** `MvPolynomial` over `ZMod 2`; degree-closed subspaces `C`; `errRank`;
`DegSizeSim` (simulation), `DegSizeGain` (`gain`, `greedy`, `common`), `DegSizeRank`
(`monoRank_used`, `rankRetention_used`), `DegSizeArith` (`complete_deg`, `final_of_assembly`),
`DegSizeAssembly` (`assembly`, `degree_to_size`), `RankRetention` (`threeTerm_finrank`,
`rank_retention`, `rank_retention_closure`), `EchelonNF` (`MonoLt`, `IsStd`, `nf`,
`nf_unique`).

**Caveat.** `DegSizePlan`'s header says “Nothing here is proved except two glue facts”; that is
stale — the plan statements are proved in `DegSizeSim`/`Gain`/`Rank`/`Arith`/`Assembly`. The
chain follows the unrefereed arXiv:2610.00837, re-derived for the repo's rules.

**Reuse.** The `absorb`/`gain`/`greedy`/`common`/rank-retention pattern is the template for
turning a degree lower bound into a size lower bound in any linear proof system.

## Case 17. Sum-of-Squares wall for parity systems

**Statement.** `Library/L115` (from `HierarchyDraft.sosWall_root`): for a set `F` of linear
equations over `ZMod 2`, if `F` has no XOR/Gaussian refutation in which every line has at most
`d` variables, then the real polynomial system `xorSystem F` has no Sum-of-Squares refutation of
half-degree `D` whenever `2D ≤ d`.

**Idea.** A Gaussian refutation of width `d` is the “dual” object to a low-degree
pseudoexpectation. `Wall.sosWallDual_of` builds a pseudoexpectation `pE` of degree `2D` on the
parity system; `Wall.sosWall_of` turns it into the absence of an SoS refutation. The
positive-semidefinite ingredient is a **signed block kernel**: a real kernel `K` with `K i i = 1`,
symmetric, and multiplicative on nonzero entries; `Kernel.kernel_sum_eq_sum_sq` writes its
quadratic form as a sum of squares, so `Kernel.kernelPSD` holds. `pE_mul_self_nonneg` gives
`pE(p²) ≥ 0`, which is exactly what an SoS refutation would contradict.

**Lean engineering.** `Defs/Search`/`Search/Helpers/Hierarchy/Draft` define `XorRefutable`,
`SoSRefutable`, `IsPseudoExpectation`, `SoSWall`, `SoSWallDual`, `xorSystem`;
`Kernel.kernel_sum_eq_sum_sq`/`kernelPSD` prove the block-kernel PSD fact; `Wall.pE_mul_self_nonneg`,
`isPseudoExpectation_pE`, `sosWallDual_of`, `sosWall_of` assemble the wall; `Root.sosWall_root` is
the recorded theorem consumed by `L115`.

**Caveat.** `Hierarchy/Draft` says “NOTHING here is a result of the fleet” and `Wall.lean` says
“Nothing here is a result … until the checker accepts it”; these headers are stale — `L115` is
the checked row. The theorem is known (Grigoriev 2001; Schoenebeck 2008).

**Reuse.** This is the template for a **pseudoexpectation/SoS wall**: define the algebraic proof
system, build a degree-`2D` pseudoexpectation from a PSD kernel, and show a refutation would
violate `pE(p²) ≥ 0`. It is the algebraic analogue of the rectangle/rank lower bounds.

## Case 18. Promise vertex cover and the SAT-to-LGP reduction

**Statements.** `MetaComplexity/L103`: for every CNF `φ`, `cvcCover φ` is a vertex cover of
`cvcGraph φ`; every vertex cover `S` satisfies `|cvcCover φ| ≤ |S| + 1`; and `cvcCover φ` is a
minimum cover **iff** `φ` is unsatisfiable. `L114`: if there is a polynomial-time reduction `r`
from the complement of SAT to the last-gate promise (mapping `x ∉ SAT` to `LgpYes` and `x ∈ SAT`
to `LgpNo`), and `LgpInP`, then `SAT ∈ P`.

**Idea.** Start from `φ' = {C ∨ y : C ∈ φ} ∪ {¬y}` with a fresh `y`, then apply the textbook
CNF→vertex-cover reduction: an edge between the two literals of every variable that occurs, a
clique on the occurrences of every clause, and an edge from each occurrence to its literal. The
cover `cvcCover φ` is the one read off the assignment “everything true.” If `φ` is satisfiable,
one can remove the `y`-vertex; if `φ` is unsatisfiable, `y` is forced. Hence the cover is always
within one of minimum, and it is minimum exactly when `φ` is unsatisfiable — a promise gap of
one. `L114` composes this with the last-gate promise: a reduction from `SATᶜ` to `LGP` plus a
polynomial-time LGP test would put SAT in P.

**Lean engineering.** `Defs/CoverPromise` defines `Vertex`, `cvcGraph`, `cvcCover`,
`IsVertexCover`; `Helpers/CoverPromise` proves `cvc_cover`, `cvc_within_one`,
`cvc_minimum_iff`; `L103` packages the triple. `L114` uses `encodeLgp`, `LgpYes`/`LgpNo`,
`LgpInP`, `Search.SAT`, and the `Library/L007`/`L008` closure/simulation lemmas to build the
polynomial-time decider.

**Reuse.** This is the template for a **promise-gap reduction**: make a graph whose cover is
always within one of minimum, with the minimum exactly at the unsatisfiable side. `L114` is the
conditional hardness transfer, not an unconditional theorem; the reduction hypothesis must be
discharged.

## Case 19. ReadTwo proof trees for incidence lower bounds

**Statements/definitions.** `Defs/ReadTwo` is a dedicated language for read-twice AND/OR circuits
on an incidence relation. A **skeleton** is `Sk.lf v` (a leaf at variable `v`) or
`Sk.nd j s t` (an AND gate `j` with two subtrees). `ptv C n top s` validates a skeleton hanging
from wire `top`: a leaf needs an OR path from input `v` to `top`; a node needs `isAnd C j`, an OR
path from `n+j` to `top`, and valid subtrees at the first two inputs. `ptl` lists the leaves as
`(leaf gate, leaf variable)`; the “leaf gate” is the **wire** the leaf hangs from, not a gate
index. `tree2 n C pw lw p l s` is a valid output skeleton with at least one AND, every leaf equal
to point `p` or line `l`, each read once or twice. `Has2` says every incidence has a read-2 tree.
Leaf types `Ty` (`P`, `x`, `W`, `y`) classify private/non-tight point/line leaves; `xTight`/
`xBig` say a leaf's shadow lies on the line; `Sk.subst` is the graft used by T1; `fpl` is the
incidence function.

**Idea.** A read-2 tree localizes an AND gate that is forced by an incidence `(p,l)`. If every
incidence has such a tree, one can count/graft the trees to force many AND gates, or classify the
possible leaf types and derive a contradiction from a too-small circuit. `L_meta_17766` uses
`ReadTwo.fpl` on the 26-input order-3 projective plane; `L_meta_17415` uses `ReadTwo.isAnd` and
`EdgeOwnership` on the 14-input Fano plane. The templates `tDIRECT`, `tS1`, `tS2`, `tB1`, `tB2`,
`tC1`–`tC3`, `tWPWx`, `tWxyP`, ... cover the structural cases; `ALLTEMPLATES` lists them.

**Lean engineering.** `Sk` is an inductive type; `ptv`/`ptl` are structural recursions;
`tree2`/`Has2` are `Prop`s over `Fin N`/`Fin M`; `Ty`, `hasTy`, `xTight`/`xBig`, `Sk.subst`,
`ALLTEMPLATES`, `fpl`. The proofs are finite `Finset`/`List` manipulations with `decide` for the
small template checks.

**Caveats (from the file).** `ptv`/`ptl` follow the **first two** reads of an AND gate, so every
statement using `tree2`/`Has2` carries `IsAO2`. `hasTy` is not total: an `xBig` leaf (or its
transpose) has no type. `Exs`/`Epp` include incidences with **no** read-2 tree vacuously; their
statements carry `Has2`. The five B2 classes do not cover every case on their face; a partition
claim needs proof.

**Reuse.** This is the template for incidence-graph lower bounds where every edge must be
“owned” by an AND gate: build a read-2 tree, classify its leaves, graft, and count.

## Case 20. Tseitin formulas, split grids, and the Duplicator width bound

**Statements.** `Search/L002Refutation`: for every fixed `k`, width-`k` resolution does not decide
3-SAT. The proof picks `s = k+1`, a split grid of degree at most 3, and a Tseitin formula on it.
`SplitGrid.splitGrid_exists` gives, for every `s`, a degree-≤3 graph such that deleting any `s`
edges leaves a component with more than half the vertices. `Tseitin.tseitin_unsat` says the
Tseitin formula (charge 1 at `v0`, 0 elsewhere) is unsatisfiable; `tseitin_width` says its clauses
have at most 3 literals when degrees are ≤3. `Duplicator.duplicator_no_narrow_refutation` says a
Duplicator strategy in the existential `(k+1)`-pebble game rules out a resolution refutation of
width at most `k`; `Tseitin.tseitin_duplicator` builds that strategy from the big-component
property.

**Idea.** A Tseitin formula encodes “odd degree at `v0`, even elsewhere” on the edge variables.
Summing the parity constraints counts every true edge twice, so the formula is unsatisfiable. On
a split grid, deleting few edges leaves a large component; this is exactly the expansion needed
for Duplicator to answer every `(k+1)`-pebble move. Hence no narrow resolution refutation exists,
and since `k` is arbitrary, no fixed width decides 3-SAT.

**Lean engineering.** `EdgeGraph m n` has vertices `Fin m`, edges `Fin n`, and a loopless `ends`
function; `tseitinClause`/`tseitin` build the CNF; `tcount`/`sum_tcount` count true incident
edges; `tseitin_unsat` sums over vertices. `SplitGrid` defines `a(i,j)`/`b(i,j)`, row/column/link
edges, `deg_le`, `line`, `bigComp`; `splitGrid_exists` chooses `M = 3s+2`. `Duplicator` defines
`Falsifies` and proves `duplicator_not_falsified`/`duplicator_no_narrow_refutation`;
`tseitinH`/`tseitin_duplicator` supply the strategy.

**Caveat.** This is a **width** lower bound, not a size lower bound; it refutes fixed-width
resolution saturation, not all resolution. It is separate from the rectangle-dag size bound in
Case 10.

**Reuse.** The template is: encode a parity/expansion problem, show unsatisfiability by double
counting, build a Duplicator strategy from the graph's big-component property, and conclude a
width lower bound.

## Case 21. Boundary expanders by counting 8 permutations

**Statement.** `ProofComplexity/L043`: there are `b, s₀, n₀` such that for every `n ≥ n₀` there is
a bipartite graph `G` with `n+1` pigeons and `n` holes, left and right degree at most `b`, and
`IsBdryExpander G (n / s₀) 2`.

**Idea.** Take `b = 8` random permutations of `Fin (n+1)`, drop the extra point, and join pigeon
`i` to hole `j` when some permutation sends `i` to `j`. A left set `T` of at most `n/s₀` pigeons is
**bad** if it has fewer than `2|T|` unique neighbours. `permGraph_trap`: if `T` is bad, all 8
images of `T` lie in one set `Y` of exactly `5|T|` points (count edges by holes:
`|unique| ≥ 2|N| − 8|T|`, so `|N| < 5|T|`). `permCount` bounds the number of permutations
sending `T` into `Y` by `Y.card.descFactorial T.card · (card α − T.card)!`; `arith` shows the
union bound over all bad `T` is below the total number of choices. Hence some choice is good.

**Lean engineering.** `ExpanderGraph.permGraph`; `ExpanderDet.permGraph_leftDegLe`,
`permGraph_rightDegLe`, `permGraph_trap`; `ExpanderPerm.permCount`; `ExpanderArith.arith`
(with `s₀ = 100000`, `n₀ = 0`, binomial bound `C(N,r) ≤ (3N/r)^r`); `ExpanderAssembly.expander_of_parts`;
`L043` is the recorded row.

**Caveat.** This is a union bound over **8 permutations**, not a random-restriction argument.
`s₀ = 100000` is explicit; the statement is asymptotic in `n`.

**Reuse.** This is the standard expander-existence gadget for graph pigeonhole and Res(⊕)/Res(k,⊕)
lower bounds; `permGraph_trap`/`permCount` are reusable counting lemmas.

## Cross-case lessons

1. **Choose the right certificate**: a star profile, a fooling set, a rank/closure walk, a
   subspace dimension bound, or a finite orbit table. The certificate determines the proof.
2. **Normalize before counting**: `AndCountCircuit`, `TopForm.IsAO2`, `ReadTwo` trees, and
   `AdjEquiv` orbits all reduce the search space.
3. **Finite checks are kernel checks**: `decide +kernel` with explicit limits; `native_decide` is
   forbidden.
4. **Arithmetic is explicit**: `omega`/`nlinarith` close the assembly; constants are chosen for
   the proof, not for asymptotics.
5. **A checked lemma is not a route**: many files are reductions/cuts; always read the statement
   and the dependencies.
