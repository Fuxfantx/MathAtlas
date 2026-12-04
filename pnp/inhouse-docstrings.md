### CheckLemma.lean
## The kind `reduce`: the runner side of the decomposition door. A reduction file holds one theorem `M : T1 → ... → Tk → S`, 2 ≤ k ≤ 4, non-dependent arrows, `S` the recorded statement. The `Ti` are the children: new steps the desk will post. `reduceShape` decides everything the kind adds to `check`; the kernel check of `M` against `T1 → ... → Tk → S` is the same one `check` runs.

### PEqualNP/Defs.lean
# The definitions root This file only gathers the modules of the definitions root, the one part of this project a recorded statement may speak of (`lean/README.md`). The base definitions (machines, time bounds, P, NP, reductions) are in `Defs/Base.lean`; each program's own are in its module under `Defs/`. A program's module may import `PEqualNP.Defs.Base` and the pinned library, never this file, which imports them all.

### PEqualNP/CircuitLowerBounds/Helpers/AndChain.lean
Helpers for L-clb-003: evaluating a circuit gate by gate, and the chain of fan-in two AND gates that computes the conjunction of all inputs.

### PEqualNP/CircuitLowerBounds/Helpers/Approx.lean
Helper module, proofs only: the approximation of constant-depth circuits by low-degree polynomials over a prime field (Razborov 1987, Smolensky 1987). A circuit over AND, OR, NOT and MOD `p` gates, with `s` gates and depth `d` on `n` inputs, agrees with a polynomial over `ZMod p` of total degree at most `((p - 1) * l) ^ d` on all points of the cube but at most `s * 2 ^ n / 2 ^ l`. The random choice of subsets in the usual proof is a count over all choices here. The interface is `Helpers.approx`, the last theorem.

### PEqualNP/CircuitLowerBounds/Helpers/Count.lean
Helpers for L-clb-005 (Shannon's counting argument). A fan-in two circuit with at most `s` gates behaves, on inputs of length `n`, like one of finitely many descriptors, so if there are fewer descriptors than Boolean functions on `n` bits, some function has no such circuit.

### PEqualNP/CircuitLowerBounds/Helpers/Depth3.lean
# Every language has depth 3 circuits of exponential size Helpers for `L031`: at length `n`, a layer of NOT gates on the inputs, one AND gate per accepted string, and an OR gate on top.

### PEqualNP/CircuitLowerBounds/Helpers/Discriminator.lean
Helpers for L-clb-019: the discriminator method for inner product modulo two. A depth-two circuit whose top gate is a weighted threshold of total weight `C` and whose bottom gates each have small correlation with the inner product sign matrix cannot compute inner product modulo two. The bottom gates considered here are comparisons `t ≤ a x + b y`; when `a` takes at most `V` values such a gate splits into at most `V` rectangles, and Lindsey's lemma bounds the correlation of each rectangle.

### PEqualNP/CircuitLowerBounds/Helpers/EncodeLength.lean
# Short descriptions of depth-two threshold circuits A language with depth-two threshold circuits with `s n` bottom gates has, at every length `n`, such a circuit given as data (`ThrCircuit`) whose binary code has length at most `100 * (n + s n + 3) ^ 4`. Route: replace the weights of every gate by small integer weights (`threshold_small_weights`), clamp every threshold to the range of the weighted sum, and count the bits of the code.

### PEqualNP/CircuitLowerBounds/Helpers/EncodeThr.lean
Helpers for L-clb-017: every encoder used by `encodeThr` can be decoded uniquely from the front of a string, so `encodeThr` is injective.

### PEqualNP/CircuitLowerBounds/Helpers/Lindsey.lean
Helpers for L-clb-016 (Lindsey's lemma): the sign matrix of inner product modulo two on `n + n` bits has orthogonal rows, so its sum over any rectangle `A × B` is at most `sqrt (|A| |B| 2 ^ n)` in absolute value.

### PEqualNP/CircuitLowerBounds/Helpers/Majority.lean
# One MAJORITY gate decides MAJORITY Helper module (proofs only, no statement may use it). The circuit with the single gate MAJORITY reading wires `0` to `n - 1` has size 1 and depth 1 and decides, at length `n`, whether at least half of the input symbols are true.

### PEqualNP/CircuitLowerBounds/Helpers/ParityAssembly.lean
Helper module, proofs only: the assembly of L-clb-007 (parity is not in AC0) from the approximation of circuits by polynomials over `ZMod 3` (`Helpers.approx`), the degree bound for parity and the binomial tail (`ParitySmol.smolensky`, `ParitySmol.tailUsable`). For a size polynomial `q` and a depth `d`, take `l` with `4 * q(n) < 2 ^ l` at the length `n = 16 * ((2 * l) ^ d + 1) ^ 2`. A circuit of size `q(n)` and depth `d` for parity on `n` inputs agrees with a polynomial of degree `(2 * l) ^ d` outside fewer than a quarter of the points, while such a polynomial agrees with parity on at most thr

### PEqualNP/CircuitLowerBounds/Helpers/ParitySmol.lean
# Smolensky's degree bound for parity over `ZMod 3`, and the binomial tail A block of the proof that parity is not in AC0 by the polynomial method (L-clb-007). STATUS: helper statements and proofs; nothing here is a result until the checker accepts a lemma that rests on it. Conventions. A point of the cube is `x : Fin n → Bool`; it is read in `ZMod 3` as the 0/1 vector `embed x`. Parity is `OddWeight x`: the number of true coordinates is odd.

### PEqualNP/CircuitLowerBounds/Helpers/SatFive.lean
# The SAT slice at length `4 k + 2`: witness strings Helper module (proofs only, no statement may use it). The string of length `4 k + 2` is read as `k` blocks of four bits and a last pair. The standard string of `α` (a list of `k` bits) is `[1, α_0, 0, 1] ... [1, α_(k-1), 0, 1] [0, 0]`: one clause of the literals `x0` with polarities `α`. The bits at positions `4 r + 1` are the `α_r`. Every witness here is in SAT, and the string with one bit flipped is not: * (A), `r = 0`: the formula `(x0) (x0) (x0 ∨ ... ∨ x0)` against `(¬ x0) (x0) (...)`. * (A), `r ≥ 1`: block `r - 1` and block `r` form the

### PEqualNP/CircuitLowerBounds/Helpers/SatFiveMain.lean
# The SAT slice at length `4 k + 2` needs `5 k + 1` gates Helper module (proofs only, no statement may use it). The positions `4 r + 1` (`r < k`) are fixed in increasing order, each saving two gates (`PermInputs.fix_many`); the conditions are the witness strings of `SatFive`. The other `3 k + 2` positions all matter afterwards.

### PEqualNP/CircuitLowerBounds/Helpers/SatSlice.lean
# Every input bit of the SAT slice at length `6 * q` matters Helper module (proofs only, no statement may use it). The base point is the encoding of the formula with `q` copies of the unit clause `¬ x0`: the block `[1,0, 0,1, 0,0]` written `q` times. It is satisfiable. Flipping the sign bit (offset 1) of one block gives a formula with both `x0` and `¬ x0` as unit clauses (`q ≥ 2`), which is unsatisfiable. Flipping any other bit gives a string that the well-formedness acceptor `wfD` of the SAT verifier rejects, so it encodes no formula. Then a circuit for the slice depends on all inputs and has

### PEqualNP/CircuitLowerBounds/Helpers/Shannon.lean
Helpers for L-clb-005: for every polynomial size bound the descriptor count falls below the number of functions at some length, and a language that is hard at every such length.

### PEqualNP/CircuitLowerBounds/Helpers/ShannonBound.lean
Helpers for L-clb-004: every Boolean function on `n` inputs has a fan-in two circuit with at most `(n + 2) * 2 ^ n` gates. The circuit is the Shannon expansion of `PEqualNP.MetaComplexity.Helpers.shannon`, which has at most `5 * 2 ^ n - 4` gates; that count is at most `(n + 2) * 2 ^ n` at every `n` (with equality at `n = 1` and `n = 2`).

### PEqualNP/CircuitLowerBounds/Helpers/SignRank.lean
Helpers for L-clb-023 (Forster's sign-rank bound for inner product modulo two, in the form needed for a threshold of threshold gates whose bottom gates take few values on one side). The proof avoids determinants and matrix ranks. A real matrix with the sign pattern of the inner product matrix has its columns in a subspace `W` of functions on the rows. For a set `T` of rows we show `|T| ≤ (dim W|_T) ^ 2` by strong induction on `T`. Positive row weights `w` with "leverage" `sup_p w x * p x ^ 2 / ∑_{z ∈ T} w z * p z ^ 2` equal to `(dim / |T|) * θ x`, where `w x = θ x ^ (-m)`, are found by the Kna

### PEqualNP/CircuitLowerBounds/Helpers/Smolensky0.lean
# The approximation statement of Razborov and Smolensky Helper module (proofs only, no statement may use it). The one hypothesis the degree lower bound takes from the approximation method, as a named proposition: a circuit of size `s` and depth `d` over AND, OR, NOT and MOD `p` agrees, outside a `s / 2 ^ l` fraction of the inputs, with a polynomial over the field with `p` elements of degree at most `((p - 1) * l) ^ d`.

### PEqualNP/CircuitLowerBounds/Helpers/Smolensky1.lean
# Smolensky's counting step Helper module (proofs only, no statement may use it). If a polynomial `G` of total degree at most `D` over a field agrees, on a set `A` of 0/1 points, with `x ↦ ∏ i, (if x i then ω else 1)` for some `ω` other than `0` and `1`, then `A` has at most `∑ i ≤ n / 2 + D, C(n, i)` points. The reason: on `A` every function is then the restriction of a polynomial of degree at most `n / 2 + D`, and such restrictions are spanned by the multilinear monomials of that degree.

### PEqualNP/CircuitLowerBounds/Helpers/Smolensky2.lean
# The numbers behind the Razborov and Smolensky bound Helper module (proofs only, no statement may use it). An upper bound on the central binomial coefficient, the resulting bound on the number of subsets of size at most `n / 2 + D` at an odd `n`, and the choice of the parameters: for a polynomial size bound and a fixed depth there are an input length and an error parameter at which the two bounds contradict each other.

### PEqualNP/CircuitLowerBounds/Helpers/Smolensky3.lean
# MOD q is not in AC0[p], from the approximation statement Helper module (proofs only, no statement may use it). The assembly of the Razborov and Smolensky bound: padding the input with `j` true bits turns a circuit for "the count is divisible by `q`" into the indicator of every residue; the approximating polynomials of the residues combine, over a field with a `q`-th root of unity `ω`, into one low-degree polynomial that agrees with `ω ^ count` on most inputs; the counting step and the numbers finish.

### PEqualNP/CircuitLowerBounds/Helpers/SmolenskyAvg.lean
# Parity is hard on average for AC0[p], p an odd prime Helper module (proofs only, no statement may use it). A circuit of polynomial size and constant depth over AND, OR, NOT and MOD `p` gates, `p` an odd prime, agrees with parity on at most a `1 / 2 + 1 / (2 * K)` fraction of the inputs of every large length. The approximating polynomial `F` of the circuit gives `1 - 2 * F`, which equals `(-1) ^ count` wherever the circuit agrees with both `F` and parity; Smolensky's counting step bounds that set by the binomial sum up to `n / 2 + D`, which is half the cube plus `D + 1` central binomial coeff

### PEqualNP/CircuitLowerBounds/Helpers/Staircase.lean
Helpers for L-clb-020: one linear threshold gate whose inputs are split in two halves has small correlation with inner product modulo two. The accepting region of the gate is a "staircase" (the accepted columns of the rows are nested), and a staircase with at most `2 ^ k` rows splits into `k + 1` families of rectangles, each of which is controlled by Lindsey's lemma.

### PEqualNP/CircuitLowerBounds/Helpers/ThrCount.lean
Helpers for L-clb-018: a counting lower bound for depth-two threshold circuits. A threshold function is determined by its Chow parameters (the number of true points, and for each coordinate the number of true points where that coordinate is true), so there are at most `(2 ^ m + 1) ^ (m + 1)` threshold functions on `m` bits. A depth-two threshold circuit with at most `K` bottom gates computes a composition of `K` threshold functions on the inputs with one threshold function on `K` bits, so few functions have such a circuit. For a polynomial `K` the count falls below the number of Boolean functi

### PEqualNP/CircuitLowerBounds/Helpers/ThresholdParity.lean
Helpers for L-clb-014: parity as a threshold of thresholds.

### PEqualNP/CircuitLowerBounds/Helpers/ThresholdTop.lean
Helper for L-clb-021: the staircase bound for one threshold gate of any weights, fed to the discriminator lemma, bounds the total top weight of a depth-two threshold circuit for inner product from below.

### PEqualNP/CircuitLowerBounds/Helpers/ThrThrClosure.lean
Helper for L-clb-029: depth-two threshold circuits are closed under complement with the same number of bottom gates. Keep the bottom gates, negate the top weights, and replace the top threshold `t0` by `1 - t0`: for an integer `S`, `¬ t0 ≤ S` is the same as `1 - t0 ≤ -S`.

### PEqualNP/CircuitLowerBounds/Helpers/ThrThrIP.lean
# Inner product against depth-two threshold circuits, given a top weight normalization `ip_thrthr_gate_bound_of` takes a bound `B s` on the total weight needed by a threshold gate on `s` inputs, and turns the top weight bound of `ThresholdTop.lean` into a bound on the number of bottom gates of a depth-two threshold circuit family for inner product.

### PEqualNP/CircuitLowerBounds/Helpers/ThrThrIPBound.lean
The gate lower bound for inner product as a threshold of thresholds: the top-weight bound (`ThrThrIP`) with the small-weights normal form of the top gate (`WeightBound`).

### PEqualNP/CircuitLowerBounds/Helpers/ThrThrXor.lean
Helper for L-clb-030: the symmetric difference of two languages with depth-two threshold circuits has depth-two threshold circuits with polynomially many bottom gates. The route (Hansen and Podolskii, exact threshold circuits; Chen and Williams): * a threshold gate on `n` inputs is, after its weights are made small (`WeightBound`), a sum of at most `1 + ((n + 2) ^ 2 + 1) * (n * n)` exact threshold gates `[linear form = value]` with pairwise disjoint supports (`gate_esum`). With `D i` the form whose weights and threshold are the originals divided by `2 ^ i` and rounded down, `D i - 2 * D (i + 1

### PEqualNP/CircuitLowerBounds/Helpers/WeightBound.lean
# Small integer weights for linear threshold functions Every linear threshold function on `s` Boolean inputs is realized by integer weights whose absolute values sum to at most `(s + 2) ^ (s + 2)` (Muroga, Toda, Takasu 1961, with a cruder bound than theirs). Route: the strict separation conditions form a feasible system `R z ≥ 1` in the `s + 1` unknowns (weights and threshold), with all coefficients in `{0, 1, -1}`. Starting from any rational solution we slide along directions orthogonal to the constraints that are already tight, each time making one more linearly independent constraint tight 

### PEqualNP/CircuitLowerBounds/Helpers/Switching/Basic.lean
# The parts of the plan for L-lib-034 that need neither interface The base case, parity under a restriction, the arithmetic, the iteration from `Round`, and the assembly. Nothing here is checked until L-lib-034 is.

### PEqualNP/CircuitLowerBounds/Helpers/Switching/Bridge.lean
# From gate lists to a graded family of Boolean functions STATUS: a helper. Nothing here is a recorded lemma; it is checked only when a lemma that rests on it is. A circuit of our model (a list of AND, OR and NOT gates reading wire indices) on `n` inputs is described by a list of pairs (grade, function): two entries per wire (the wire's function and its negation) and the two constants. Grade `0` entries are constants and literals; an entry of grade `k ≥ 1` is the AND or the OR of a list of entries of smaller grade, as long as the fan-in bound. The list is closed under negation (de Morgan), the

### PEqualNP/CircuitLowerBounds/Helpers/Switching/Chain.lean
# Hastad's bound for parity, with the switching lemma as the one hypothesis left

### PEqualNP/CircuitLowerBounds/Helpers/Switching/Core.lean
# Switching lemma: the core, in one place Entry module. Definitions are in `CoreBasic.lean`, the encoding in `CoreEncode.lean`, the count in `CoreCount.lean` and the translation to the plan's semantic statement in `CoreSem.lean`. The results other modules consume: * `Core.card_bad`: `card (bad F l t) ≤ card (R n (l - t)) * (4 w)^t` for `t ≥ 1`; * `Core.card_bad_ratio`: `card (bad F l t) * (n - l)^t ≤ card (R n l) * (8 w l)^t`; * `Core.card_R`: `card (R n l) = choose n l * 2^(n - l)`; * `Core.cert_of_cdt`: canonical depth at most `t` gives certificates of size `t`; * `Core.switchingSem : Plan.S

### PEqualNP/CircuitLowerBounds/Helpers/Switching/CoreBasic.lean
# Switching lemma: definitions and basic facts DNFs over the variables `Fin n` as ordered lists of terms, restrictions, the canonical decision tree depth, and the count of restrictions with a given number of stars. Our own formalization of standard notions (Hastad's switching lemma in the counting form due to Razborov).

### PEqualNP/CircuitLowerBounds/Helpers/Switching/CoreCount.lean
# Switching lemma: the count The number of restrictions with `l` stars, the counting form of the switching lemma (`card_bad`), its ratio form (`card_bad_ratio`), and the semantic fact behind it: small canonical depth gives small certificates (`cert_of_cdt`).

### PEqualNP/CircuitLowerBounds/Helpers/Switching/CoreEncode.lean
# Switching lemma: the encoding Proof plan (Razborov's encoding of Hastad's switching lemma, in our own words). Let `ρ` have canonical depth at least `s ≥ 1`. The first live term `T` has starred variables `V`, all of which the canonical tree queries. * If `s ≤ |V|`, fix the first `s` variables of `V` to the values `T` requires. * Otherwise some answer `π` on `V` leaves depth at least `s - |V|`; encode `ρ π` recursively (fixing `s - |V|` further variables) and then overwrite `V` by the values `T` requires. The result `θ` has `s` fewer stars. Beside it we write, for each of the `s` variables, it

### PEqualNP/CircuitLowerBounds/Helpers/Switching/CoreSem.lean
# Switching lemma: from ordered DNFs to the semantic statement of the plan A function all of whose true points have a certificate of at most `w` variables is the value of a DNF of width at most `w` on `Fin (card V)`; small canonical depth of that DNF under a restriction gives certificates for both values of the restricted function. With the ratio form of the counting lemma this is `Plan.SwitchingSem`.

### PEqualNP/CircuitLowerBounds/Helpers/Switching/Plan.lean
# Parity needs large bounded-depth circuits: the plan (L-lib-034) STATUS: statements only. Every `def ... : Prop` below is a CONJECTURE until a module proves `theorem ... : <Name>` and the checker accepts the lemma that rests on it. The theorem is known (Hastad 1986, by the switching lemma); this is its formalization on our circuit model. Everything here is SEMANTIC: a gate is its Boolean function, a DNF of width `w` is a function all of whose true points have a certificate of size at most `w`, and a restriction turns a function on the variables `V` into a function on the subtype of its stars.

### PEqualNP/CircuitLowerBounds/Helpers/Switching/Round.lean
# One round of the switching argument (L-lib-034) `SwitchingSem → Round`: a union bound over the gates of level two. Conjecture until the checker accepts the lemma that rests on it.

### PEqualNP/CircuitLowerBounds/Helpers/Switching/Wire.lean
# The bridge statement of the plan, from `Switching.Bridge.layered` The graded list of entries of the bridge becomes the levelled family of gate functions of the plan: the functions of the entries of grade between `1` and `d`, at level one more than their least grade. Nothing here is checked until L-lib-034 is.

### PEqualNP/Defs/AffinePlane.lean
# The affine plane over a finite field, as a set system For a finite field `F` with `q = Fintype.card F` elements, the affine plane `F × F` has `q ^ 2` points and `q ^ 2 + q` lines: * the non-vertical line of slope `a` and intercept `b`, the points `(x, a * x + b)` (`q ^ 2` lines, one per pair `(a, b)`); * the vertical line at `c`, the points `(c, y)` (`q` lines, one per `c`). The points at infinity (the projective completion) are left out. Each line has `q` points and two distinct lines share at most one point. This module encodes the lines as a family `Fin (q ^ 2 + q) → Finset (Fin (q ^ 2))`

### PEqualNP/Defs/Algebraic.lean
# Extension oracles, for the algebrization barrier Needed to state the algebrization barrier (Aaronson and Wigderson, ACM Trans. Comput. Theory 1(1), 2009) on this project's oracle machines (`Defs/Oracle.lean`). * Every finite field is isomorphic to `GaloisField p k` for a prime `p`, so an extension of an oracle is given over these fields: `AlgExtension` assigns a polynomial in `m` variables over `GaloisField p k` to every prime `p`, every `k` and every arity `m`. * `IsMultiquadraticExtension A E`: every polynomial of `E` has degree at most 2 in each variable, and on the Boolean cube it equals

### PEqualNP/Defs/AndCountCircuit.lean
# AND-count circuits on a vertex set The monotone circuits of the AND-count family (cover-bound rows), with OR free. An AND-count circuit on the vertex set `Fin n` is a list of `size` gates, each the AND of two SIDES. A side is a pair `(B, F)`: a finite set `B` of vertices (its bare variables) and a finite set `F` of gates (it reads gate `j` as an OR summand). The output is the OR of a set of vertices and a set of gates. Value at a set `U` of true variables: a side is true iff `B` meets `U` or some gate of `F` is true; a gate is true iff both its sides are; the circuit is true iff some output 

### PEqualNP/Defs/Base.lean
# The definitions this project stands on The ruling behind this file is `Library/README.md`. In short: * Machines, their step function, running time and "computes `f` within a time bound" are Mathlib's: `Turing.FinTM2` (a multi-stack machine with finitely many stacks, labels and internal states), `Turing.TM2OutputsInTime`, `Turing.TM2ComputableInTime` and `Turing.TM2ComputableInPolyTime`. * Mathlib stops there. It has no decision problems, no P, no NP and no reductions, and its notions are data (`Type`), not propositions. Everything below is the thin layer of propositions on top. Inputs are bi

### PEqualNP/Defs/BicliqueBlockCost.lean
# Biclique-block cost of a graph A BLOCK of a simple graph `G` on `Fin n` is a pair `(A, B)` of disjoint nonempty vertex sets with every vertex of `A` adjacent to every vertex of `B`. As a circuit it is `(OR of the inputs of A) AND (OR of the inputs of B)`, with `|A| + |B| - 1` gates, and it is true exactly on the inputs that switch on some `a ∈ A` and some `b ∈ B`. The BICLIQUE-BLOCK COST `bc G` is the least value, over finite families of blocks whose pairs together cover every edge of `G`, of the sum of the block costs plus the number of blocks minus one (the OR gates that join the blocks). 

### PEqualNP/Defs/BinaryCircuit.lean
# Circuits over all two-input gates, for the meta-complexity program A binary circuit is a list of gates; each gate is a Boolean function of two arguments together with the indices of the two wires it reads. Evaluation follows the root `Circuit` exactly: wires `0` to `n - 1` are the inputs, gate number `j` (from `0`) produces wire `n + j`, a wire that does not exist (yet) reads `false`, and the value of the circuit is the value of its output wire (`false` if there is none). Size is the number of gates; inputs are not counted. Every gate counts, also a gate that negates or copies one wire or ig

### PEqualNP/Defs/BlindGate.lean
# Blind and visible gates of a circuit on 2-light inputs A semantic label on the gates of a root circuit (`PEqualNP.CircuitLowerBounds.Circuit`) on `n` inputs. An input `x : Fin n → Bool` is 2-LIGHT when at most two of its bits are true. A gate is BLIND when, on every 2-light input, its value equals the value of one of the wires it reads, or its value is the same on all 2-light inputs (constant there). Otherwise it is VISIBLE. The blind count of a circuit is its number of blind gates. The notion was stated for circuits of AND and OR gates of fan-in two, `g = op(a, b)`: blind when `g` equals `a

### PEqualNP/Defs/BorrowedCoverCircuit.lean
# Borrowed cover circuits of a graph function The setting is that of `PEqualNP.Defs.NestedCoverCircuit`: inputs `Fin n`, wire `i < n` is `x_i`, gate number `j` is wire `n + j`, a graph `K` on `Fin n` and a set `A` of inputs give the graph function `F_(K,A)`. A nested cover circuit is a circuit together with data (`NCCData`) labelling every gate with its role; this module adds one local departure from it. The object (section 2 of the borrowed cover note of the last-gate route). A BORROWING in nested data is a quintuple `(s, t, q, r, m)` of distinct vertices (the note calls `m` "n"; here `n` is 

### PEqualNP/Defs/BranchingProgram.lean
# Deterministic branching programs A branching program on input bits is a list of states. State `0` is the start. Each state reads one input bit and names two successors, one for the bit `false` and one for the bit `true`; a successor is either another state or one of the two sinks, "output `false`" and "output `true`". The size of a program is its number of states; the sinks are not counted. Programs are required to be FORWARD: every successor state has a larger index than the state that names it, and exists. A path then visits at most `size` states, so evaluation with `size` steps of fuel is

### PEqualNP/Defs/CarriedProduct.lean
# Live gates, the carrier of an edge and the carried product of an AND gate The setting is the one of `PEqualNP.Defs.EdgeOwnership`: a circuit of the root model (`PEqualNP.Defs.CircuitLowerBounds`) on the inputs `Fin n`; wire `i < n` is the input `x_i`, gate number `j` is wire `n + j`, a gate reads the wires named in its input list, and a wire that does not exist yet when a gate is evaluated reads `false`. The value of the circuit is the value of the wire `C.output` (a WIRE index, not a gate index). The inputs are the vertices of a graph `G` on `Fin n`; the circuit is meant to compute the edge

### PEqualNP/Defs/CircuitLowerBounds.lean
# Boolean circuits and nonuniform classes The ruling behind this file is `CircuitLowerBounds/README.md`. The pinned Mathlib has no Boolean circuits, so they are defined here, as straight-line programs. A circuit on an input string `x` has wires numbered from `0`. Wires `0` to `x.length - 1` carry the input bits. Each gate, in order, adds one wire: its operation applied to the values of the wires it names. A gate can only see wires that exist when it is evaluated (inputs and earlier gates), so a circuit is acyclic by construction. A wire index that does not exist yet reads `false`. The value of

### PEqualNP/Defs/CircuitMoves.lean
# Two moves on circuits: LIFT and JUNK DROP, on top of gate erasure The setting is the circuit model of `PEqualNP.Defs.CircuitLowerBounds`: on `n` inputs, wire `i < n` is the input `x_i` and gate number `j` (from `0`) is wire `n + j`; a read of a wire that does not exist yet gives `false`. The objects (item D3 of the meta-2 desk hand-over and the flattening note of the last-gate route). * ERASING gate `m` with redirect `p`: gate `m` (wire `n + m`) is removed; in every LATER gate, and in the output index, a read of wire `n + m` becomes a read of `p`, and a read of a wire above `n + m` goes down

### PEqualNP/Defs/Classes.lean
# Further uniform classes: coNP, EXP, NEXP On top of `Defs/Base.lean` (machines, time bounds, `DTIME`, `P`, `NP`), in the same namespace. Nothing here is in the pinned Mathlib. * `coNP`: the complements of the NP languages. * `EXP`: the languages decided within `2 ^ (n ^ k) + k` steps for some `k`. * `NEXP`, by verifiers, as `NP` is: a polynomial-time decidable relation with witnesses of length at most `2 ^ (n ^ k) + k` for some `k`. The verifier is polynomial in the length of the pair, so exponential in the length of the input. Every bound `2 ^ p(n)` with `p` a polynomial is below `2 ^ (n ^ k

### PEqualNP/Defs/CleanedNonEdge.lean
# Dirty gates and cleaned non-edges of an AND/OR circuit on a graph The setting. A circuit of the root model (`PEqualNP.Defs.CircuitLowerBounds`) on the inputs `Fin n`: wire `i < n` is the input `x_i`, gate number `j` is wire `n + j`, and a gate reads the wires named in its input list (a wire that does not exist yet reads `false`). The inputs are the vertices of a graph `G` on `Fin n`; `f_G = graphFun G ∅` (nested cover module) is the edge function of `G`: true exactly when both ends of some edge are true. The circuit is meant to compute `f_G` or to stay below it. The object (a notion of the f

### PEqualNP/Defs/CoLevel.lean
# Co-level of a multiset of p-units Fix a field `K`, a number `m` of variables `y_0, .., y_(m-1)` (the polynomial ring `MvPolynomial (Fin m) K`) and a number `p` of rows. A linear form is `l(y) = c_0 y_0 + .. + c_(m-1) y_(m-1)`, given by its coefficient vector `c : Fin m → K`. Linear forms here are HOMOGENEOUS: no constant term. So every factor `1 + l(y)` has constant term `1`, and every p-unit has constant term `1`. A p-unit is `U = (1 + l_0(y)) * .. * (1 + l_(p-1)(y))`, given by its `p × m` coefficient matrix `c : Fin p → Fin m → K` (row `r` is the form `l_r`). Two different matrices may giv

### PEqualNP/Defs/Core.lean
# Cores, maximal cores and lift fixed points of a monotone circuit on a graph The setting is the one of `PEqualNP.Defs.TopForm`: a circuit `C` of the root model on the inputs `Fin n` (wire `i < n` is the input `x_i`, gate number `j` is wire `n + j`), the inputs the vertices of a graph `G`, and `F = graphFun G ∅` the edge function of `G`. The intended `G` is an incidence graph (points, then lines; an edge is an incidence), and `C` an AND/OR circuit of fan-in two (`IsAO2`), but nothing here assumes either: a statement wanting them says so. These are new notions, not printed ones. Where the prose

### PEqualNP/Defs/CoverPromise.lean
# Definitions of the promise vertex cover reduction The objects of the reduction from CNF satisfiability to promise vertex cover, stated over the CNF formulas of `Defs/Search.lean`. * The textbook graph of a CNF formula: two literal vertices for every variable that occurs, joined by an edge; a vertex for every occurrence of a literal in a clause, with a clique on the occurrences of each clause; and each occurrence joined to its literal. * A vertex cover: a finite set of vertices meeting every edge. * The reduction: append a fresh positive literal `y` to every clause and add the unit clause `¬y

### PEqualNP/Defs/CrossAnd.lean
# Cross AND gates and the cross-AND profile of an edge function A circuit of the root model on the inputs `Fin n`, a marked side `M : Finset (Fin n)` of the inputs (for an incidence structure, the line inputs). The SUPPORT of a wire is the set of inputs it can be reached from (`PEqualNP.SyntacticMultilinear.support`; a read of a wire at or past the gate's own wire reads `false` and has empty support, `operandSupport`). * `IsCrossAnd n M C j`: gate `j` is an AND gate reading exactly two wires `a, b`, and the supports of `a` and `b` (as read by gate `j`) EITHER both meet `M` OR both meet the com

### PEqualNP/Defs/DeMorganFormula.lean
# De Morgan formulas and leaf size A de Morgan formula on `n` inputs is a binary tree whose inner nodes are AND or OR and whose leaves are literals: an input or the negation of an input. Negations sit only at the leaves and cost nothing; there are no constants, so every formula has at least one leaf. The leaf size is the number of leaves, counting every occurrence of a literal. This is the usual formula size measure over the de Morgan basis. It differs from the circuit size of `Defs/MetaComplexity.lean` in two ways: nothing is shared (a subformula used twice is written twice), and negations ar

### PEqualNP/Defs/EdgeOwnership.lean
# Edge ownership and the star profile of an AND/OR circuit on a graph The setting. A circuit of the root model (`PEqualNP.Defs.CircuitLowerBounds`) on the inputs `Fin n`: wire `i < n` is the input `x_i`, gate number `j` is wire `n + j`, and a gate reads the wires named in its input list (a wire that does not exist yet reads `false`). The inputs are the vertices of a graph `G` on `Fin n`; the circuit is meant to compute the edge function of `G` (true exactly when both ends of some edge are true), `graphFun G ∅` of the nested cover module. The object (a notion of the fleet, founders' point 0i). 

### PEqualNP/Defs/Expanders.lean
# Bipartite graphs, boundary expansion, and pigeonhole formulas on a graph Needed by the proof complexity chain to L-pcx-017 (Res(+) lower bounds for the pigeonhole formula through polynomial calculus degree on an expander). The pinned Mathlib has no bipartite expanders. * A bipartite graph with left vertices `Fin m` (pigeons) and right vertices `Fin N` (holes) is the neighbourhood of each left vertex, `BipGraph m N := Fin m → Finset (Fin N)`. * The unique neighbours of a left set `T`: the right vertices with exactly one neighbour in `T`. `G` is an `(s, δ)` boundary expander when every left se

### PEqualNP/Defs/FactorSubst.lean
# Factor substitution: rewriting the reads of an AND gate, the live size, the OR closure The setting is the one of `PEqualNP.Defs.EdgeOwnership` and `PEqualNP.Defs.TopForm`: a circuit of the root model (`PEqualNP.Defs.CircuitLowerBounds`) on the inputs `Fin n`; wire `i < n` is the input `x_i`, gate number `j` is wire `n + j`, a gate reads the wires named in its input list, and a wire that does not exist yet when a gate is evaluated reads `false`. Later statements apply these definitions by these names and in this argument order. THE OPERATION (FACTOR SUBSTITUTION). For an AND gate `c = a AND b

### PEqualNP/Defs/Gct.lean
# Definitions for geometric complexity theory The ruling behind this file is `Gct/README.md`. GCT studies the permanent versus the determinant as polynomials. Mathlib has the determinant and the permanent of a matrix (`Matrix.det`, `Matrix.permanent`) and the matrix of variables (`Matrix.mvPolynomialX`), and nothing about determinantal expressions or orbit closures. This file adds the thin layer: * `detPoly R n`, `permPoly R n`: the determinant and permanent of the `n × n` matrix of variables, polynomials in `n²` variables. * `HasDetExpression p n`: `p` is the determinant of an `n × n` matrix 

### PEqualNP/Defs/GenericRejection.lean
# Generic maximal false inputs and the generic rejection rate `rho` of a circuit A plane (projective or not) is given as data, with the conventions of `Defs/PencilGate.lean`: `n` points `Fin n` and `m` lines, a family `S : Fin m → Finset (Fin n)`; point `p` is ON line `l` iff `p ∈ S l`. The INCIDENCE FUNCTION has `n + m` variables, POINTS FIRST (as in `Defs/LowMerge.lean`): point `p` is input `p`, line `l` is input `n + l`. An input is a pair `(X, Y)` of a point set and a line set, encoded as the list `incidenceInput X Y` of `n + m` bits; `F(X, Y)` is true iff some point of `X` lies on some li

### PEqualNP/Defs/HeptadCover.lean
# Quadrangles, supports and the heptad cover number of an incidence structure An incidence structure is given as data, with the conventions of `Defs/PencilGate.lean`: `n` points `Fin n` and `m` lines, a family `S : Fin m → Finset (Fin n)` of point sets; point `p` is ON line `l` iff `p ∈ S l`. The VARIABLES are the `n` points and the `m` lines, as the sum type `Fin n ⊕ Fin m` (points are `Sum.inl p`, lines are `Sum.inr l`). A set of variables is a `Finset (Fin n ⊕ Fin m)`; a set of point-line pairs is a `Finset (Fin n × Fin m)`. * `IsQuadrangle S Q`: `Q` is a set of four points, no three on a c

### PEqualNP/Defs/InvisibleWire.lean
# Invisible wires of a circuit A semantic label on the wires of a root circuit (`PEqualNP.CircuitLowerBounds.Circuit`) on `n` inputs. An input `x : Fin n → Bool` is LIGHT when at most one of its bits is true (weight 0 or 1). A wire is INVISIBLE when its value is `false` on every light input. The invisible count of a circuit is its number of invisible gate wires. Examples: the AND of two distinct inputs; any wire below `(x1 OR x3) AND (x2 OR x6)` on the light inputs. Non-examples: any input wire (true at its own single input); any OR of a nonempty set of inputs (true at a single input of the se

### PEqualNP/Defs/LineDegree.lean
# Line-degree of an AND/OR circuit over a set of marked inputs A syntactic label on the wires of a root circuit (`PEqualNP.CircuitLowerBounds.Circuit`), for circuits whose inputs split in two sides: the marked inputs (the lines, in the papers on the edge function of a bipartite graph with sides points and lines) and the unmarked ones (the points). On `n` inputs, wire by wire, in the same order as `Circuit.wires` and `Circuit.depths`: * a marked input wire has degree `1`, an unmarked input wire degree `0`; * an AND gate has the SUM of the degrees of all the wires it reads, with repetitions (so 

### PEqualNP/Defs/LiteralPartition.lean
# Literal-rectangle partition number of a Boolean function Let `f` be a Boolean function on `n` inputs. A pair is an input `x` with `f x = true` together with an input `y` with `f y = false`. A literal rectangle is a set of pairs of the form `A × B` (with `A` inside the inputs where `f` is true and `B` inside the inputs where `f` is false) together with a literal: a position `i` and a bit `b` such that every `x` in `A` has `x i = b` and every `y` in `B` has `y i` different from `b`. The literal-rectangle partition number of `f` is the least `k` such that the set of all pairs is the disjoint un

### PEqualNP/Defs/LowMerge.lean
# Low wires, alive sets and low merges at a line The setting is the root circuit model of `PEqualNP.Defs.CircuitLowerBounds`, on the edge function of a bipartite graph with sides points and lines. There are `P` points and `L` lines, and `P + L` inputs, POINTS FIRST: point `p` is input `p` (the variable `x_p`), line `w` is input `P + w` (the variable `y_w`). The incidence is `inc : Fin P → Fin L → Bool` (`inc p w = true`: point `p` lies on line `w`); a Bool so that every notion below is decidable. Wires are numbered as in `Circuit.wires`: wire `i < P + L` is an input, gate number `j` (from `0`)

### PEqualNP/Defs/LratEncoding.lean
# Root definitions for the CNF encoding of small AND/OR circuits (definitions only) The formula `enc2 n s g rows` says: there is a circuit of AND and OR gates of fan-in two with `s` gate slots (padding allowed) on `n` inputs, in a normal form, whose output equals `g r` on every row `r` of `rows` (input `i` is bit `i` of `r`). A library lemma shows that a circuit with at most `s` gates computing `f` makes `enc2 n s (rowFun n f) rows` satisfiable, so an unsatisfiability certificate gives a size lower bound. The library's definitions of the same names are proved equal to these by `rfl`. `enc2Cube

### PEqualNP/Defs/MergeCost.lean
# The merge cost of one NOT gate For one function `f : (Fin n → Bool) → Bool` on the root circuit model (`PEqualNP.CircuitLowerBounds.Circuit`, every gate counted, inputs not counted). * An UP-SET of inputs is a monotone predicate `U : (Fin n → Bool) → Bool` (`false < true`). * `A(f, U)`: the least number of gates of a NOT-free circuit (AND and OR, each reading at most two wires) with a wire equal to `f` on every input IN `U`. `B(f, U)`: the same, OFF `U`. Both are `jointSize` of `Defs/SharingOrder.lean` with one output and the domain `U` or its complement. * `H(U)`: the least number of gates 

### PEqualNP/Defs/MetaComplexity.lean
# Definitions of the meta-complexity program The ruling behind this file is `MetaComplexity/README.md`. Boolean circuits, their size, `SIZE s` and P/poly are those of the circuit lower bounds program (`PEqualNP.Defs.CircuitLowerBounds`): straight-line programs, size the number of gates. This module adds the thin layer the meta-complexity program needs on top of them: * "the function `f` on `n` inputs has a circuit of size at most `s`", for circuits of AND, OR and NOT gates of fan-in at most two, exactly the circuits `SIZE` counts; * truth tables, and the minimum circuit size problem `MCSP` as 

### PEqualNP/Defs/MetaComplexityCoverCircuit.lean
# The cover circuit, for the meta-complexity program An explicit circuit for the function "some owner `t` is true together with one of the inputs on its list": for each owner one block of gates (a chain of ORs over its list, then one AND with the owner), and one more OR per block after the first, joining the blocks. With owners the members of a vertex cover and each edge listed at one of its ends in the cover, this is a circuit for the edge function of the graph with (number of edges) + (number of owners) - 1 gates when every owner list is nonempty. It has no NOT gate. Owners with an empty lis

### PEqualNP/Defs/MetaComplexityLgp.lean
# The last-gate problem as a promise problem in P, for the meta-complexity program An instance of the last-gate problem is a pair `(n, C)`: a number of inputs and a circuit (`PEqualNP.Defs.MetaComplexityMinimal`). This module writes an instance as a binary string (`encodeLgp`: `n` in unary, then the gates, then the output index) and states that the problem is in P as a promise problem (`LgpInP`): some polynomial-time test separates the two sides `LgpYes` and `LgpNo`; on every other instance its answer is free. The number of inputs is in unary on purpose: a large `n` with a small circuit is not

### PEqualNP/Defs/MetaComplexityLgpMono.lean
# The monotone last-gate problem, for the meta-complexity program The same problem as in `PEqualNP.Defs.MetaComplexityMinimal` and `PEqualNP.Defs.MetaComplexityLgp` with NOT gates forbidden on both sides: circuits use AND and OR gates of fan-in at most two, and minimality is among such circuits only. Instances are written as strings by the same `encodeLgp`.

### PEqualNP/Defs/MetaComplexityLocal.lean
# Local maps, for the meta-complexity program One definition: a map on `n`-bit inputs every output position of which is fixed by few input positions. It is the only notion of a local reduction the program's statements use; it speaks of no machine. The ruling behind it is in `MetaComplexity/README.md`.

### PEqualNP/Defs/MetaComplexityMinimal.lean
# Minimal circuits and the last-gate problem, for the meta-complexity program Circuits, their size and `FanInTwo` are those of `PEqualNP.Defs.CircuitLowerBounds` and `PEqualNP.Defs.MetaComplexity`. This module adds: the function a circuit computes on `n` inputs, minimal circuits, near-minimal circuits (at most one gate above the minimum), and the two sides of the last-gate problem: given a near-minimal circuit, is it minimal. Nothing here speaks of machines or of an encoding of circuits as strings.

### PEqualNP/Defs/MetaComplexitySparse.lean
# Sparse partial MCSP, for the meta-complexity program Partial MCSP with the partial truth table given as a list of rows, not as a table of length `2 ^ n`. A row is a point of `{0,1}^m` and the value the function must take there. Circuits and their size are those of `PEqualNP.Defs.MetaComplexity` (`HasCircuitSize`). Nothing here speaks of machines.

### PEqualNP/Defs/MetaComplexityTypedRank.lean
# Typed rank of a Boolean function Let `f` be a Boolean function on `n` inputs. A pair is an input `x` with `f x = true` together with an input `y` with `f y = false`. A typing gives every pair a position at which the two inputs differ. A literal is a position `i` with a bit `b`; the pair `(x, y)` has the literal `(i, b)` when its position is `i` and `x i = b` (so `y i` is the other bit). For each literal take the 0/1 matrix of the pairs having it. The typed rank of `f` is the least, over all typings, of the sum over the `2 * n` literals of the ranks of these matrices over the rationals. It is

### PEqualNP/Defs/MinimumComplex.lean
# The minimum complex of a Boolean function Circuits are the root circuits of `PEqualNP.Defs.CircuitLowerBounds` (straight-line programs, wires `0` to `n - 1` are the inputs, gate number `j` produces wire `n + j`), restricted to the STRICT model of this concept: every gate is an AND or an OR reading exactly two distinct earlier wires, or a NOT reading exactly one earlier wire. Every gate counts, inputs are free. A circuit computes `f` when it is strict, its output is one of its wires, and its value is `f`. A minimum circuit of `f` determines the SET of functions its gates compute (its gate set

### PEqualNP/Defs/NestedCoverCircuit.lean
# Nested cover circuits of a graph function The setting. The inputs are `Fin n`; wire `i < n` is the input `x_i`, and gate number `j` of a circuit is wire `n + j` (the circuit model of `PEqualNP.Defs.CircuitLowerBounds`). A simple graph `K` on `Fin n` and a set `A` of inputs give the graph function `F_(K,A) = (OR of x_a, a in A) OR (OR over edges uv of K of (x_u AND x_v))`. The object (definition 1.1 of the nested cover note of the last-gate route). DATA: a minimum vertex cover `T`; for every edge an OWNER, one of its ends, in `T` (`N_t` = the other ends of the edges owned by `t`); a partial m

### PEqualNP/Defs/NewLowMerge.lean
# Classes before a wire and new low merges at a line The setting is that of `PEqualNP.Defs.LowMerge`: the root circuit model on the edge function of a bipartite graph, `P` points then `L` lines (point `p` is input `p`, line `w` is input `P + w`), incidence `inc : Fin P → Fin L → Bool`, wires numbered as in `Circuit.wires`. Fix a line `w` and a wire index `g`. Take the points as vertices and, for every wire `j < g` that is LOW for `w`, its ALIVE SET at `w` as a hyperedge. The CLASSES BEFORE `g` at `w` are the connected components of this hypergraph (a point in no such alive set is alone). The w

### PEqualNP/Defs/NotBracket.lean
# NOT brackets of a family of monotone outputs, and the bracket cost A family of `m` monotone Boolean functions on `n` inputs, `f : Fin m → ((Fin n → Bool) → Bool)` (for a Boolean sum, output `i` is the OR of the inputs in set `i`), has a NOT bracket `(G, h)` when: * `h : (Fin n → Bool) → Bool` is ONE monotone function of the `n` inputs, shared by all outputs; * `G : Fin m → ((Fin (n + 1) → Bool) → Bool)` gives `m` functions of `(x, z)`, each monotone in all `n + 1` arguments, with the extra input `z` LAST (position `n`, written `Fin.snoc x z`); * `G i (x, NOT h x) = f i x` for every output `i

### PEqualNP/Defs/NotPremium.lean
# The NOT premium of a family of Boolean functions Built on the root circuits of `Defs/CircuitLowerBounds` (`Gate`, `Circuit`, `Circuit.eval`), with the encoding the one-NOT rows use: a list of gates `gates`, one output wire `out w` per member `w` of the family, every gate an AND, OR or NOT reading at most two wires, every gate counted, and "at most one NOT gate" as a map `Fin 1 → Fin gates.length` hitting every NOT position. For a family `F = (F 0, .., F (m - 1))` of functions on `n` inputs: * the PLAIN size is the least number of gates of a NOT-free list (AND and OR, at most two wires each) 

### PEqualNP/Defs/Oracle.lean
# Oracle machines, P^A and NP^A Needed to state the relativization barrier (Baker, Gill and Solovay, SIAM J. Comput. 4(4), 1975) and the algebrization barrier on this project's machines. The pinned Mathlib has no oracle machines: the statements of `Turing.TM2` are fixed and none of them consults an oracle. * An oracle machine is a `Turing.FinTM2` together with a query stack `kq`, a map `queryBit` reading each symbol of that stack as a bit, and three labels `ask`, `yes`, `no`. * Relative to an oracle `A : Language Bool`, a step at label `ask` does not run the statement of `ask`: it empties the 

### PEqualNP/Defs/PairShadow.lean
# The pair shadow of a gate, and shadow-free AND/OR circuits on a graph The setting. A circuit of the root model (`PEqualNP.Defs.CircuitLowerBounds`) on the inputs `Fin n`: wire `i < n` is the input `x_i`, gate number `j` is wire `n + j`, and a gate reads the wires named in its input list (a wire that does not exist yet reads `false`). The inputs are the vertices of a graph `G` on `Fin n`; the circuit is meant to compute the edge function of `G` (true exactly when both ends of some edge are true), `graphFun G ∅` of the nested cover module. The object (a notion of the fleet, founders' point 0i)

### PEqualNP/Defs/Pebble.lean
# Pebble games on gate graphs The black pebble game and the matching game (called the determination game in `routes/evasion/OBJECTS.md`, sections 1 and 2) on gate graphs. This module records no result; it holds only the definitions a statement needs. * `GateGraph n`: a directed acyclic graph on the vertices `Fin n` in which every vertex is a source or has exactly two predecessors, both of smaller index and distinct from each other. * `GateGraph.gate`, `GateGraph.Edge`, `GateGraph.Desc`: the gate of a vertex (the vertex and its two predecessors), the predecessor relation and its reflexive trans

### PEqualNP/Defs/PebbleThreeWay.lean
# The three-way game on gate graphs The three-way game (`routes/evasion/OBJECTS.md` DEF 3.1; `routes/evasion/DESK-GAPS.md` part 2, block P2.0) on the gate graphs of `PEqualNP.Defs.Pebble`. This module records no result; it holds only the definition a statement needs. A gate is the three-element set `{v, p v, q v}` of a non-source `v` (`GateGraph.gate`). From a kept set `R`, a three-way move places at most one vertex `u` not in `R`: `u` is a source (placed freely), or some gate (of a non-source head) contains `u` and has its other two members in `R`. So a value is recovered from a gate in any d

### PEqualNP/Defs/Peelable.lean
# Peelable graphs A finite simple graph on `Fin n` is PEELABLE if every induced subgraph with at least one edge has a GOOD LEAF or a RUN of six. Both local shapes are the ones the last-gate line of the meta-complexity work peels in its induction (a leaf step and a deep step), so a peelable graph is one on which that induction never gets stuck. * `delVerts G X`: the graph `G` with every edge that has an end in `X` deleted. The vertex type is kept (`Fin n`), so the vertices of `X` stay as isolated vertices. This is the induced subgraph on the complement of `X`, padded with isolated vertices. * `

### PEqualNP/Defs/PencilGate.lean
# Line set, specific gates and pencil gates of a circuit on a plane A plane (projective or not) is given as data: `n` points `Fin n` and `m` lines, a family `S : Fin m → Finset (Fin n)` of point sets. A circuit is a root circuit (`PEqualNP.CircuitLowerBounds.Circuit`) on `n` inputs, input `i` being the point `i`; the notion is meant for lists of AND and OR gates (`IsMonotoneCircuit`), but is defined for any circuit. A gate is named by its WIRE index `w`, as in the netlists on file: wires `0 .. n - 1` are the inputs (the points), and gate number `j` of the list is wire `n + j`. * The LINE SET o

### PEqualNP/Defs/PendantBit.lean
# The pendant bit of a Boolean function at an input For a Boolean function `f` on `n` inputs and an input `v`, the PENDANT FUNCTION `pendF n f v` is the function on `n + 1` inputs `f(x) OR (x_v AND y)`, where `y` is the fresh LAST input (`Fin.last n`) and the old inputs are read through `Fin.castSucc`. The PENDANT BIT is the integer `pendantBit n f v = size(f) + 2 - size(pendF n f v)`, where `size` is the least number of gates of a circuit computing the function, in the model of `PEqualNP.MetaComplexity.HasCircuitSize`: AND, OR and NOT gates reading at most two wires, every gate counted (NOT g

### PEqualNP/Defs/PointTypes.lean
# One-point negatives, semantic frames, point types and their number `t` A new notion, defined on a SEMANTIC frame (the views are functions, not gates). Every definition here is a definition, not a result: none was printed, and each is to be read by a second reader for saying what its sentence says (MINDSET 0i (e)). Conventions (those of `Defs/GenericRejection.lean`). A plane is data `S : Fin m → Finset (Fin n)`, `n` points and `m` lines, point `p` ON line `l` iff `p ∈ S l`. An input is a pair `(X, Y)` of a point set and a line set. A function of the incidence variables is an `IFun n m`, a map

### PEqualNP/Defs/ProofComplexity.lean
# Definitions of the proof complexity program The ruling behind this file is `ProofComplexity/README.md`. The pinned Mathlib has no propositional proof system with a notion of proof length, so the thin layer is here: * literals, clauses, sets of clauses (CNF formulas) and satisfaction by an assignment; * the resolution rule, resolution derivations and refutations, with length and width read off the list of clauses; * the pigeonhole formulas `PHP m n`. Variables are the elements of an arbitrary type `V`. An assignment is a function `V → Bool`.

### PEqualNP/Defs/ProofComplexityBit.lean
# Definitions of the proof complexity program: the bit pigeonhole principle and linear rank * `BPHP m l`: the bit (binary) pigeonhole formula with `m` pigeons and `2 ^ l` holes, where each pigeon names its hole by `l` bits. * `linRank C`: the rank, over the field with two elements, of the set of linear forms that occur in the linear clause `C`. This is the rank of the linear system that is the negation of `C`, the width measure of Res(⊕) used by Efremenko, Garlik and Itsykson (STOC 2024).

### PEqualNP/Defs/ProofComplexityChain.lean
# Draft definitions for the chain from Res(⊕) to polynomial calculus on bit pigeonhole Draft, not part of the definitions root. These are the extra notions needed to state the links of the proof chain of arXiv:2609.23015 (unrefereed) on our own definitions: * `IsRowLinear m l k f`: the polynomial `f` in the bit variables is row-linear of degree at most `k`. * `bitDecoder m l`: the substitution that reads bit variables as sums of one-hot variables. * `BlockVar`, `blockProduct`, `blockSystem`: a base system extended by a family of blocks with fresh coefficient variables.

### PEqualNP/Defs/ProofComplexityGeneral.lean
# Definitions of the proof complexity program: a CNF formula as a polynomial system The standard translation of clauses to polynomials over the two-element field, used to state the general link between resolution over linear equations and polynomial calculus degree. The ruling is in `ProofComplexity/README.md`.

### PEqualNP/Defs/ProofComplexityLift.lean
# Definitions of the proof complexity program: lifting by the inner-product gadget A CNF formula `F` on variables `V` is lifted by replacing each variable by the inner product `y₀ y₁ + y₂ y₃` (mod 2) of a block of four fresh bits `(v, 0), …, (v, 3)`. The lifted formula is not fixed here as one clause set: `IsIPLiftOf F G` says only what every encoding of the lift satisfies, that an assignment falsifying a clause of `G` falsifies, through the gadget, a clause of `F`. The two measures at the end read a Res(⊕) line as it is written, equation by equation: the blocks cut by equations that stay insi

### PEqualNP/Defs/ProofComplexityLin.lean
# Definitions of the proof complexity program: resolution over linear equations The system Res(⊕) of Itsykson and Sokolov (MFCS 2014; Ann. Pure Appl. Logic 171(1), 2020): resolution whose lines are disjunctions of linear equations over the field with two elements. It is the weakest standard fragment of bounded-depth Frege with parity gates. The ruling is in `ProofComplexity/README.md`.

### PEqualNP/Defs/ProofComplexityLinK.lean
# Definitions of the proof complexity program: Res(k, ⊕) Resolution whose lines are disjunctions of conjunctions of at most `k` linear equations over the field with two elements: the system that extends Res(⊕) (the case `k = 1`) the way the `k`-DNF resolution Res(k) of Krajicek (Fund. Math. 170, 2001) extends resolution. Rules: cut on a term, and-introduction, and weakening. The weakening relation is a parameter of the derivation predicate, because the choice matters. With FULL semantic weakening (`LinKSemWeak`) the system is trivial once `k` reaches the clause width: the line whose terms say 

### PEqualNP/Defs/ProofComplexityMoment.lean
# Definitions of the proof complexity program: matching moments Families of values in the two-element field on partial matchings of pigeons to holes. They are the dual objects of degree-bounded polynomial calculus on the functional pigeonhole system: a consistent family is a linear functional that kills every static consequence. The ruling is in `ProofComplexity/README.md`.

### PEqualNP/Defs/ProofComplexityPC.lean
# Definitions of the proof complexity program: polynomial calculus over the two-element field * `PCDerivable F B p`: the polynomial `p` has a polynomial calculus derivation from the set `F` of polynomials over `ZMod 2` in which every line has total degree at most `B`. * `PCRefutable F B`: the constant `1` is derivable from `F` in degree `B`. * `bitPHPSystem m l`: the bit pigeonhole principle with `m` pigeons and `2 ^ l` holes as a system of polynomial equations over `ZMod 2`. * `funPHPSystem m N`: the functional pigeonhole principle with `m` pigeons and `N` holes on one-hot variables, as a sys

### PEqualNP/Defs/ProofComplexityResK.lean
# Definitions of the proof complexity program: k-DNF resolution Res(k) The system Res(k) of Krajicek (Fund. Math. 170, 2001), in the form of Segerlind, Buss and Impagliazzo (SIAM J. Comput. 33, 2004): lines are k-DNFs, that is, disjunctions of conjunctions of at most `k` literals. Rules: weakening (add terms), and-introduction, and-elimination, and cut of a conjunction against the negations of its literals. All rules are syntactic. It is here as a yardstick: Res(k, ⊕) of `Defs/ProofComplexityLinK.lean` is meant to contain it.

### PEqualNP/Defs/ProofComplexityRestrict.lean
# Definitions of the proof complexity program: restriction of a CNF by a partial assignment A partial assignment `ρ : V → Option Bool` sets the variables `v` with `ρ v = some b` and leaves the variables with `ρ v = none` free. Restricting a clause by `ρ`: if `ρ` makes some literal of the clause true, the clause is satisfied and disappears; otherwise the literals on set variables (all false under `ρ`) are removed and the literals on free variables remain. Variable names do not change: the restricted formula is a set of clauses on the same type `V` in which set variables no longer occur. Instanc

### PEqualNP/Defs/ReadK.lean
# READ-k monotone circuits Circuits are the root circuits (`PEqualNP.CircuitLowerBounds.Circuit`) on `n` inputs, wires `0 .. n - 1` the inputs, gate number `j` wire `n + j`. The notion is for AND/OR circuits (any fan-in); a gate of any other kind has no proof tree here. Words. * A PRIME IMPLICANT of the function a circuit computes on `n` inputs is a set `S` of inputs such that the input with exactly `S` true makes the output true, and no proper subset of `S` does. For a monotone function this is the usual minimal set of variables whose AND implies the function. * A PROOF TREE of `S` in `C`: st

### PEqualNP/Defs/ReadKJoin.lean
# JOIN: the lowest AND of a proof tree that holds both sides of an incidence A companion of `PEqualNP/Defs/ReadK.lean`, in the same namespace `PEqualNP.ReadK`, built only on that module: `andStep`, `insertNew`, `leafVectors` and the root circuits. Proof trees are counted, never built, by the same multiplicity recursion as `readVectors`. Sentence. For an incidence (p, l) (wire `p` a point input, wire `l` a line input) the AND gate on wire `g` is a JOIN of (p, l) in `C` when some proof tree of {p, l} in `C` (from the output: one input at every OR, all inputs at every AND, every leaf `p` or `l`) 

### PEqualNP/Defs/ReadTwo.lean
# Root definitions for the read-2 chain (A0 to A13) Section A of the read-2 assembly desk file of the full-basis route, built over the root names `Circuit`, `Circuit.wires`, `GateOp`, `circuitFun`, `NestedCover.gateAt`, `TopForm.IsAO2`, `ReadK.readsAtMost`, `ReadK.IsReadK`. Inputs are wires `0 .. n - 1`, gate `j` is wire `n + j`. Every definition here is a definition, not a result: none was printed, and each is to be read by a second reader for saying what its sentence says (MINDSET 0i (e)). Decidability. `gateOpDecEq` is a local instance (so `nOr`, `nAnd`, `isAnd`, `isOr` are computable); `op

### PEqualNP/Defs/Represents.lean
# Circuits that represent a bipartite graph, and the adjacency function A bipartite graph with `n` left and `m` right vertices is `A : Fin n → Fin m → Bool` (`A u v` is true when `u` and `v` are joined; every `A` is allowed). Circuits are root circuits (`PEqualNP.CircuitLowerBounds.Circuit`); every gate counts, inputs do not. * `oneEach u v`: the input on `n + m` wires with exactly the left vertex `u` (wire `u`) and the right vertex `v` (wire `n + v`) on. * `Represents A C`: at every `oneEach u v` the circuit `C` outputs `A u v`. Nothing is asked at any other input. * `RepSizeAtMost A s`, `rep

### PEqualNP/Defs/RiffleRank.lean
# Riffle rank, in the case of two blocks Riffle rank is a complexity measure for tensors introduced by B. Rossman (Riffle Rank, LAGOS 2025, Procedia Computer Science 273, Definition 3.1). Over a field `F`, a function `f : [n]^(2k) → F` in the variables `(a₁, b₁, ..., a_k, b_k)` is riffle-basic if it is a product `B(b₁, ..., b_k) * ∏ i, A_i(b₁, ..., b_(i-1), a_i)` of arbitrary `F`-valued factors, and the riffle rank of `f` is the least number of riffle-basic functions with sum `f`. This module states the case `k = 2` only, the one of Question C.1 of that paper: in the variables `(a, b, c, d) = 

### PEqualNP/Defs/Search.lean
# Definitions of the P = NP algorithm search: CNF formulas and SAT The ruling behind this file is `Search/README.md`. The pinned Mathlib has no CNF formulas and no satisfiability problem outside the internals of a tactic, so they are defined here, as plainly as possible. * A variable is a natural number. A literal is a variable and a polarity: `(i, true)` is the variable `i`, `(i, false)` its negation. * A clause is a list of literals (their disjunction); a CNF formula is a list of clauses (their conjunction). The empty clause is false; the empty formula is true. * An assignment gives every va

### PEqualNP/Defs/SearchCP.lean
# Definitions of the P = NP algorithm search: cutting planes and triangle dags Cutting planes over the integers (Cook, Coullard and Turan 1987) for CNFs on `V`. A line is an inequality `∑ a_v x_v ≥ c` with integer coefficients over 0/1 variables. Rules: an axiom (a clause read as the sum of its literals `≥ 1`, literal `x` or `1 - x`); the Boolean axioms `x_v ≥ 0` and `-x_v ≥ -1`; the sum of two earlier lines; an earlier line times a nonnegative integer; an earlier line divided by a positive integer `d` dividing all its coefficients, the constant rounded up. A refutation contains `0 ≥ 1`. Its s

### PEqualNP/Defs/SearchQ.lean
# Definitions of the P = NP algorithm search: resolution over rational linear equations Res(lin) over the integers, the system R(lin) of Raz and Tzameret (Ann. Pure Appl. Logic 155, 2008), in which the unsatisfiable runs of integer linear arithmetic solvers with branching live. A line is a disjunction of linear equations with integer coefficients over 0/1 variables. Integer and rational coefficients give the same system up to clearing denominators. Coefficients are unbounded; the size of a refutation counts their bits. Rules: an axiom (a clause of the formula, each literal `(v, b)` read as the

### PEqualNP/Defs/SearchQSyn.lean
# Definitions of the P = NP algorithm search: Res(lin) over the integers with syntactic rules The system R(lin) of Raz and Tzameret (Ann. Pure Appl. Logic 155, 2008) with only syntactic rules. The semantic one-line weakening of `IsResLinQDerivation` makes every tautology one step from any axiom, and over the integers some counting principles are short tautologies (the refutation of L-alg-004), so size lower bounds for pigeonhole-type formulas are false there. Here a line may only grow by adding equations, the equations `0 = c` with `c ≠ 0` may be dropped, and the Boolean axioms `x = 0 ∨ x = 1`

### PEqualNP/Defs/SearchQTree.lean
# Definitions of the P = NP algorithm search: tree-like Res(lin) over the integers A tree-like derivation of a line: every node is derived from its own children, never from a shared line, so a line used twice is derived twice. The rules are those of `IsResLinQDerivation` (axiom, resolution on the first equations, semantic weakening from one line). The size counts nodes, that is lines, so a lower bound on it is a lower bound on the number of lines of a tree-like refutation (and on its bit size).

### PEqualNP/Defs/SearchRUP.lean
# Definitions of the P = NP algorithm search: clause learning by unit propagation A model of the unsatisfiable runs of CDCL solvers that is independent of decisions, restarts and deletion: the solver learns a sequence of clauses, each of which is RUP (reverse unit propagation) with respect to the input and the clauses learned before it: assuming every literal of the clause false, unit propagation falsifies some known clause. Every learning scheme in use (any cut of the implication graph, first UIP, decision learning, clause minimization) learns RUP clauses (Beame, Kautz and Sabharwal 2004). A 

### PEqualNP/Defs/SearchSoS.lean
# Definitions of the P = NP algorithm search: sum of squares on parity systems A parity system is a set of equations `(S, b)`: the sum of the variables of `S` is `b` modulo two. Two ways to refute one: * by adding equations, every line on at most `d` variables (`XorRefutable`); * by a sum-of-squares refutation of its polynomial system in sign variables over the reals (`SoSRefutable`), where `true` is the sign `-1` and each variable satisfies `x * x = 1`. In `SoSRefutable P D` the number `D` is HALF the degree of the refutation.

### PEqualNP/Defs/SharedBlockCost.lean
# OR cost of a set family and the shared block cost of a graph A new notion, defined here. OR COST. Fix `n` inputs `Fin n`. An OR CIRCUIT is a root circuit (`PEqualNP.CircuitLowerBounds.Circuit`) on `n` inputs in which every gate is an OR gate reading EXACTLY two wires, each an earlier wire (an input or an earlier gate). No AND, no NOT, no constant. A wire `w` of `C` COMPUTES the OR of a vertex set `s` when it exists (`w < n + C.gates.length`) and, on every input `x : Fin n → Bool`, it is true exactly when some `i ∈ s` has `x i = true`. The OR COST of a finite family of sets is the fewest gate

### PEqualNP/Defs/SharedOr.lean
# True users of a gate and shared OR gates of an AND/OR list on a plane A new notion, defined here. The setting. A plane (projective or not) is data, as in `PEqualNP.Defs.PencilGate`: `n` points `Fin n` and `m` lines, a family `S : Fin m → Finset (Fin n)` of point sets. A list of gates is a root circuit `C` (`PEqualNP.CircuitLowerBounds.Circuit`) on `n` inputs, input `i` being the point `i`, with one OUTPUT WIRE per line given by a map `out : Fin m → ℕ` (the wire meant to compute the AND of the points of `S l`). The field `C.output` plays no part. A gate is named by its WIRE index `w`, as in t

### PEqualNP/Defs/SharingOrder.lean
# The sharing order of a family of outputs A family `F : Fin m → (Fin n → Bool) → Bool` of `m` Boolean functions on `n` inputs, and a domain `D : Set (Fin n → Bool)` of inputs on which circuits must be right. Circuits are root circuits (`PEqualNP.CircuitLowerBounds.Circuit`) of AND and OR gates (`IsMonotoneCircuit`), each gate reading at most two wires, with no NOT; every gate counts in the size. * The JOINT least size of a subfamily `I : Finset (Fin m)` is the least number of gates of one such circuit with, for each `i ∈ I`, a chosen wire (an input wire or a gate wire) that agrees with `F i` 

### PEqualNP/Defs/SingleLevel.lean
# Single-level circuits for the selector family `f_H`, for the meta-complexity program The graph. A graph on the vertices `Fin v` is a list of edges (ordered pairs). The order of the list indexes the selector inputs. `WF` says the list is a simple graph: no loop, no edge listed twice in either orientation. Covers. A vertex cover is a set of vertices meeting every edge; the cover number `vc` is the least size of a vertex cover. The excess `ex`: the largest value of `|F| - |V(F)|` over sub-lists `F` of the edge list, where `V(F)` is the set of vertices the edges of `F` touch (truncated subtracti

### PEqualNP/Defs/SplitCount.lean
# The split count of a line in an AND/OR circuit The setting. A circuit of the root model (`PEqualNP.Defs.CircuitLowerBounds`) on the inputs `Fin n` (the POINTS): wire `i < n` is the input `x_i`, gate number `g` is wire `n + g`, and a gate reads the wires named in its input list (a wire that does not exist yet reads `false`). A family of point sets `Ls : Fin m → Finset (Fin n)` (the LINES; for a plane, its lines; for a graph, its edges as two-element sets) comes with one output gate per line, `outs : Fin m → ℕ`, a GATE NUMBER (the output of line `j` is wire `n + outs j`). The object (a notion 

### PEqualNP/Defs/Subdivision.lean
# The 2k-fold subdivision of a graph on `Fin m` For a graph `H` on `Fin m` and a number `k`, the subdivision replaces every edge of `H` by a path of `2k + 1` edges through `2k` new vertices. It lives on `Fin (nS m k)`, `nS m k = m + 2k m^2`, numbered without enumerating edges: * the HUBS are the indices `0, .., m - 1` (the vertices of `H`, same index); * a SLOT is a pair `(u, v)` of vertices of `H`; it is LIVE iff `u < v` and `H.Adj u v`; the slot `(u, v)` owns the `2k` indices `m + 2k (u m + v) + i`, `i < 2k`; * the THREAD of a live slot is `u, m + 2k (u m + v), .., m + 2k (u m + v) + 2k - 1,

### PEqualNP/Defs/SyntacticMultilinear.lean
# The support of a wire, and syntactically multilinear AND/OR circuits The setting. A circuit of the root model (`PEqualNP.Defs.CircuitLowerBounds`) on the inputs `Fin n`: wire `i < n` is the input `x_i`, gate number `j` is wire `n + j`, and a gate reads the wires named in its input list (a wire that does not exist yet reads `false`). The objects (a notion of the fleet, founders' point 0i). * The SUPPORT of a wire is the set of input indices from which it can be reached: the support of input `i` is `{i}`, the support of a gate is the union of the supports of the wires it reads. * The circuit i

### PEqualNP/Defs/TimeAlt.lean
# Time classes up to constants, alternation in verifier form, and the fixed-pair link Definitions for the conditional steps of the evasion chain. Read by the red team as drafts (`reviews/attack-defs-2026-11-22.md`, last section) before they were placed here. * `DTIMEO t`: deterministic time `K * t + K` for some `K` (no linear speedup is proved for the machine model, so classes are read up to constants). * `NLIN a`: nondeterministic linear time in verifier form; the witness bound `a * |x|` is carried inside the relation. * `Alt j s P`: `j` alternating blocks of length exactly `s`, the leading b

### PEqualNP/Defs/TopForm.lean
# Top form, junk AND gates, operand input sets, star edges and Lambda The setting is the one of `PEqualNP.Defs.EdgeOwnership` and `PEqualNP.Defs.CleanedNonEdge`: a circuit of the root model (`PEqualNP.Defs.CircuitLowerBounds`) on the inputs `Fin n`; wire `i < n` is the input `x_i`, gate number `j` is wire `n + j`, a gate reads the wires named in its input list, and a wire that does not exist yet when a gate is evaluated reads `false`. The inputs are the vertices of a graph `G` on `Fin n`; `F = f_G = graphFun G ∅` is the edge function of `G` (true exactly when both ends of some edge are true). 

### PEqualNP/Defs/TopFormNames.lean
# Names for the one-junk steps: FORM-u vertices, FORM-z vertices, the penalty set, the cone gates The setting is the one of `PEqualNP.Defs.TopForm` (read its header first): a circuit `C` of the root model on the inputs `Fin n`, a graph `G` on `Fin n`, `F = graphFun G ∅`, and a gate index `g` (in the steps, the one junk AND gate: `junk G C = {g}`). These four names are the ones Steps 10 and 11 of the formula-bound steps write, with the same binders and the same argument order (`G`, then `C`, then `g`, then `K` for `pen`). * `formU G C g`: the vertices `u` that are a one-input side of some top: 

### PEqualNP/Defs/TwoColour.lean
# Two-colour OR gates and their count T(C) The setting is the one of `PEqualNP.Defs.TopForm`: a circuit of the root model (`PEqualNP.Defs.CircuitLowerBounds`) on the inputs `Fin n`; wire `i < n` is the input `x_i`, gate number `j` is wire `n + j`. The inputs are split into POINTS and LINES of an incidence structure by a Boolean `isLine : ℕ → Bool` on the input index (as `doubleReread` of `PEqualNP.Defs.ReadK` takes it): input `i` is a line when `isLine i = true`, a point otherwise. For the Fano incidence of the root (points `0 .. 6`, lines `7 .. 13`) this is `fun i => decide (7 ≤ i)`. The noti

### PEqualNP/Gct/L001.lean
L-gct-001: the determinant `det_n` has a determinantal expression of size `n`: the matrix of variables itself.

### PEqualNP/Gct/L002.lean
L-gct-002: a determinantal expression of size `n` pads to one of size `n + 1`, by adding a diagonal entry `1` (the block matrix `[[A, 0], [0, 1]]`, reindexed to `Fin (n + 1)`).

### PEqualNP/Gct/L003.lean
L-gct-003: the determinant of an `n × n` matrix of polynomials of total degree at most one has total degree at most `n`.

### PEqualNP/Gct/L004.lean
L-gct-004: `perm_2 = det [[x₀₀, -x₀₁], [x₁₀, x₁₁]]` (Pólya 1913).

### PEqualNP/Gct/L006.lean
L-gct-006: if `perm_m` has a determinantal expression of size `n + 1` with `m ≤ n`, then the padded permanent lies in the orbit closure of `det_{n+1}` (Mulmuley and Sohoni 2001). Homogenizing the expression writes the padded permanent exactly as `det_{n+1}` after a linear change of variables, and any such matrix is a limit of invertible ones.

### PEqualNP/Gct/L008.lean
L-gct-008: for `m ≥ 3`, `perm_m` is not the determinant of an `m × m` matrix of affine forms over `ℂ` (Marcus and Minc 1961). A corollary of L-gct-009: `m² ≤ 2m` forces `m ≤ 2`.

### PEqualNP/Gct/L009.lean
L-gct-009: over `ℂ`, every determinantal expression of `perm_m` has size at least `m²/2` (Mignon and Ressayre 2004). For `m ≥ 2`, the permanent has a zero with Hessian of rank `m²` (L-gct-013), and at a zero the Hessian of a polynomial with an expression of size `n` has rank at most `2n` (the argument of L-gct-014). For `m = 1`, the size cannot be `0`.

### PEqualNP/Gct/L010.lean
L-gct-010: over `ℂ`, every border determinantal expression of `perm_m` has size at least `m²/2` (border Mignon-Ressayre, Landsberg, Manivel and Ressayre 2013). For `m ≥ 2`, the zero of the permanent with Hessian of rank `m²` (L-gct-013) is a limit of zeros of the approximating polynomials (inverse function theorem), their Hessians there tend to the full-rank one, and the rank bound at a zero (L-gct-014) applies to one of them. For `m < 2` the bound is immediate or the size cannot be `0`.

### PEqualNP/Gct/L012.lean
L-gct-012: at every singular complex matrix the Hessian of `det_n` has rank at most `2n` (Mignon and Ressayre 2004). Reduce to a diagonal matrix by transvections, which preserve the determinant, and read the column space of the Hessian at a diagonal matrix with a zero.

### PEqualNP/Gct/L013.lean
L-gct-013: for `m ≥ 2` the permanent has a zero where its Hessian has full rank `m²` (Mignon and Ressayre 2004). The zero is the all-ones matrix with `1 - m` at `(0, 0)`.

### PEqualNP/Gct/L014.lean
L-gct-014: if `p` is the determinant of an `n × n` matrix of affine forms over `ℂ`, its Hessian has rank at most `2n` at every zero of `p` (Mignon and Ressayre 2004): the Hessian chain rule for an affine substitution, then L-gct-012's bound at the singular matrix `A(y)`.

### PEqualNP/Gct/L015.lean
L-gct-015: over `ℂ`, every determinantal expression of `perm_m` with `m ≥ 3` has size at least `m²/2 + 1`, one more than Mignon and Ressayre (L-gct-009). Suppose `2n ≤ m² + 1`. At the zero of L-gct-013 and at every nearby zero, the adjugate of `A(y)` kills the constant part `A0` (L-gct-021). Differentiating along the tangent space of `{perm = 0}` (the argument of L-gct-018) gives an `(m² - 1)`-dimensional space of matrices `D` with `D A0 = 0 = A0 D` and `D A(x)` in `adj(A(x))` times matrices, while L-gct-019 bounds such spaces by `2n - 3`.

### PEqualNP/Gct/L018.lean
L-gct-018: a polynomial vanishing on a smooth hypersurface `{p = 0}` near a point has zero derivative along the tangent space there (inverse function theorem).

### PEqualNP/Gct/L019.lean
L-gct-019: if `M` is singular with nonzero adjugate and `adj(M) A0 = 0 = A0 adj(M)` with `A0 ≠ 0`, then a space of matrices `D` with `D A0 = 0 = A0 D` and `D M` in `adj(M)` times matrices has dimension at most `2n - 3`.

### PEqualNP/Gct/L020.lean
L-gct-020: for `n ≥ 2`, the adjugate of a singular matrix kills the radical of the Hessian of the determinant there. Transvections reduce to a diagonal matrix, where the second derivatives of the determinant are explicit.

### PEqualNP/Gct/L021.lean
L-gct-021: if `perm_m = det A` with `2n ≤ m² + 1`, then at every zero of `perm_m` with full-rank Hessian the adjugate of `A(y)` kills the constant part `A0` on both sides. The homogenized determinant `det(s A0 + L(z)) = s^(n-m) perm(z)` has a Hessian at `(1, y)` with kernel `(1, -c y)`; the rank bound on the det Hessian forces a kernel vector of `Q J`, which is a multiple of `(1 + c) A0 - c A(y)`, and L-gct-020 finishes.

### PEqualNP/Gct/L035.lean
L-gct-035, subspace reduction. If `y` is a zero of `perm_m` such that every linear subspace `L` with `perm_m` vanishing on `y + L` has dimension at most `k`, then every determinantal expression of `perm_m` has size at least `m ^ 2 - k`. Proof: write `A (y + t) = A y + B t` with `B` linear, pick `u ≠ 0` in the kernel of `A y`, and take `L` the kernel of `t ↦ B t u`; its dimension is at least `m ^ 2 - n` by rank-nullity.

### PEqualNP/Gct/L044.lean
L-gct-044 (ceiling of the subspace method): every zero `y` of `perm_m` lies on an affine space `y + L` of zeros with `dim L ≥ 2m - 2`. If a row of `y` vanishes, `L` is the space of matrices vanishing on that row. Otherwise row `i ≠ 0` of `t ∈ L` is a multiple of row `i` of `y`, and row `0` of `t` lies in the kernel of `v ↦ perm (y with row 0 replaced by v)`.

### PEqualNP/Gct/L048.lean
L-gct-048, chart choice for L-gct-034. Let `G` be a form in `h + 2` variables and `D_{v_1} G, .., D_{v_h} G` its polar derivatives. If the `h + 1` gradients of `G, D_{v_1} G, .., D_{v_h} G` are linearly independent at every nonzero common zero, then some covector `a` vanishes at no nonzero common zero. Proof: by the inverse function theorem the cone of common zeros is locally a line near each of its nonzero points, so by compactness of the unit sphere it is a finite union of lines, and a covector off finitely many hyperplanes exists.

### PEqualNP/Gct/L050.lean
L-gct-050, cone reduction for the linear-space method on the permanent. If the permanent vanishes on the affine space `y + L`, with `L` a linear space, then it vanishes on `y + (L + span y)`: the zero set of a form is a cone, so the affine space may be enlarged by the line through `y`. Proof: a point of `y + (L + span y)` is `u • y + l` with `l` in `L`; for `u ≠ 0` homogeneity gives the value `u ^ m` times a value on `y + L`, and `u = 0` follows by continuity in `u`.

### PEqualNP/Gct/L051.lean
L-gct-051, first and second order conditions for a linear space through a zero `y` inside the permanent hypersurface. If the permanent vanishes on `y + L` for a linear subspace `L`, then for every `t` in `L` the gradient of the permanent at `y` kills `t` and the Hessian quadratic form of the permanent at `y` vanishes at `t`. Proof: the function `s ↦ perm (y + s • t)` is identically zero, so its first and second derivatives at `0` vanish.

### PEqualNP/Gct/L052.lean
L-gct-052, polarized Taylor coefficients on a linear space. If the permanent vanishes on the affine space `y + L`, then for every `k` the `k`-th differential of the permanent at `y`, applied to any `t_1, .., t_k` in `L`, is zero. Proof: the directional derivative along a direction of `L` of a polynomial vanishing on `y + L` again vanishes on `y + L`; iterate and expand.

### PEqualNP/Gct/L055.lean
L-gct-055, the block-only case. If the permanent of `3 × 3` matrices keeps the value `6` on `J + W`, with `J` the all ones matrix and `W` a linear space, then `W` has dimension at most four. Proof: comparing the values at `J + (t + u)`, `J - (t + u)`, `J + (t - u)` and `J - (t - u)` shows that the polar form of the quadratic part of the permanent at `J` vanishes on `W × W`; that form has the invertible matrix `(J₃ - I₃) ⊗ (J₃ - I₃)`, so `W` embeds in its own annihilator in the dual of a nine-dimensional space.

### PEqualNP/Gct/L061.lean
L-gct-061 (sharp Fermat lemma): a complex linear space in `ℂ^M` on which both power sums `x_1^2 + ... + x_M^2` and `x_1^3 + ... + x_M^3` vanish has dimension at most `M/3`. It is L-gct-066 (Kneser implies Fermat) applied to L-gct-065 (Kneser for codes over `ℂ`).

### PEqualNP/Gct/L062.lean
L-gct-062, reduction at Sigma_m = all ones except `1 - m` at `(0, 0)`, with `m = n + 1`. If the permanent vanishes on `Sigma_m + L`, then `dim L <= 4 n + F`, where `F` bounds the dimension of every space of `n × n` matrices on which the second and third power sums vanish. Proof: the directions of `L` vanishing on the first row and column with vanishing row and column sums have codimension at most `4 n`; along them the second and third Taylor terms of the permanent at Sigma_m are nonzero multiples of the second and third power sums of the block.

### PEqualNP/Gct/L063.lean
L-gct-063: for `n ≥ 19`, a complex linear space in `ℂ^(n×n)` on which the second and third power sums vanish satisfies `2 dim W + 6 n + 4 ≤ n^2`. From L-gct-061, `3 dim W ≤ n^2`.

### PEqualNP/Gct/L064.lean
L-gct-064: over `ℂ`, every determinantal expression of `perm_m` (`m ≥ 3`) has size `n` with `3n ≥ 2m² - 10m + 11`. Assembly: at the zero `J - m E_11`, L-gct-062 bounds every linear space through it inside `{perm = 0}` by `4(m-1)` plus a space of `(m-1) x (m-1)` matrices killing both power sums of the entries, which L-gct-061 bounds by `(m-1)²/3`; L-gct-035 turns that into a size bound.

### PEqualNP/Gct/L066.lean
L-gct-066: Kneser's theorem for codes over `ℂ` (the statement of L-gct-065) implies the sharp Fermat lemma (the statement of L-gct-061): a linear space in `ℂ^M` on which both power sums `p2` and `p3` vanish has dimension at most `M/3`. Proof notes: Gct/FermatProof.md.

### PEqualNP/Gct/L069.lean
L-gct-069, border subspace reduction: L-gct-035 for border determinantal expressions. If `y` is a zero of `perm_m` such that every linear subspace `L` with `perm_m` vanishing on `y + L` has dimension at most `k`, then every border determinantal expression of `perm_m` has size at least `m ^ 2 - k`. Proof (in `Helpers/BorderSubspace.lean`): zeros of the approximants tend to `y` by root persistence on a line, the subspaces of L-gct-035 at those zeros carry orthonormal tuples of size `m ^ 2 - n`, and a convergent subsequence of tuples spans a subspace on which `perm_m (y + ·)` vanishes.

### PEqualNP/Gct/L077.lean
L-gct-077, reduction of L-gct-037 to the level-space problem: if every subspace on which `perm_n (J + ·)` is constant `n!` has dimension at most `G`, then every border determinantal expression of `perm_(n+1)` has size at least `(n+1)^2 + 1 - G - 2(n+1)`. Proof: L-gct-069 at `y = Sigma_(n+1)` with `k = G + 2n + 1`. A subspace on which `perm_(n+1) (Sigma + ·)` vanishes meets the matrices supported off row and column `0` in a subspace of codimension at most `2n + 1`, and on those matrices `perm_(n+1) (Sigma + c t) = - c * d/dc perm_n (J + c s)` (`Helpers/GReduction.lean`), so by scaling `perm_n (

### PEqualNP/Gct/L083.lean
L-gct-083, the first-order extension bound for level spaces (R2 of the L-gct-037 level-space study). If `perm_n (J + ·)` is constant `n!` on a subspace `L`, then `dim L + dim W(L) ≤ n^2`, where `W(L)` is the span of the vectors `G(t) q = perm_n (J + t + e_q) - perm_n (J + t)`, `t ∈ L`. Since the permanent is affine in each variable, `G(t)` is the gradient at `J + t` (`Helpers/Extension/Gradient.lean`), and the derivative of `s ↦ perm_n (J + t + s l)` at `0` vanishes for `l ∈ L`, so `L` lies in the orthogonal of `W(L)` under the dot product.

### PEqualNP/Gct/L087.lean
L-gct-087. There is a linear space `L` of `4 × 4` complex matrices, of dimension at least seven, such that the permanent vanishes on the translate of `L` through the all ones matrix with corner entry `-3`. Proof: with `w ^ 2 + w + 1 = 0`, an explicit seven parameter family of matrices containing that point, whose permanent is a multiple of `w ^ 2 + w + 1`; the family is a linear space, so its translate through one of its members is itself.

### PEqualNP/Gct/L090.lean
L-gct-090 (Conjecture C): subspaces `S_1, ..., S_n` of `ℂ^n` all of whose nonempty column product sums vanish have total dimension at most `n - 1`. It is a corollary of the chain bound `ProdSigmaChain.chain` (proved under seat-gct-2's checked L-gct-079): the dimensions plus one are at most the dimension of the span of all subset products, a subspace of `ℂ^n`. Paper proofs on record: Lovitz-Petrov splitting theorem; good partition plus Rado (seat-barrier-1).

### PEqualNP/Gct/L092.lean
L-gct-092, reduction to doubly centred level spaces: if every level space of doubly centred matrices has dimension at most `G`, then every level space has dimension at most `G + 2n`. Proof: let `phi` send a matrix to its row sums and column sums. For a level space `L`, the subspace `L ⊓ ker phi` is level and doubly centred, so it has dimension at most `G`, and by rank-nullity `dim L = dim phi(L) + dim (L ⊓ ker phi) ≤ 2n + G`.

### PEqualNP/Gct/L095.lean
L-gct-095: over every field, `pairId (Fin 2)` (the tensor square of the 2 by 2 identity) is a sum of three riffle-basic functions. Proof: an explicit three-term identity, `PEqualNP.Gct.Riffle.rank_fin_two`.

### PEqualNP/Gct/L096.lean
L-gct-096: riffle rank bounds for `pairId` multiply under products of index types. Proof: the products of the terms, indexed by `Fin r × Fin s`, `PEqualNP.Gct.Riffle.rank_prod`.

### PEqualNP/Gct/L097.lean
L-gct-097: if `n ≤ 2 ^ t` then `pairId (Fin n)` has riffle rank at most `3 ^ t`. Proof: induction on `t` with L-gct-095 and L-gct-096 for `Fin (2 ^ t)`, then restriction along `Fin.castLE`, `PEqualNP.Gct.Riffle.rank_fin_le_pow`.

### PEqualNP/Gct/L098.lean
L-gct-098 (Lemma I): a space `W` of `P × m` matrices on which, for every nonempty set `Y` of columns, the injective sum `∑_(f : Y ↪ P) ∏_y t (f y, y)` vanishes has dimension at most `P - 1`. Proof (helper `InvisibleBlock`): echelon `W` by last nonzero column into spaces `S_j ⊆ ℂ^P` with `∑ dim S_j = dim W`; the injective sums vanish on families with column `y` from `S_y` (column replacement through lifts); Moebius turns them into vanishing diagonal sums (char 0); the chain bound `ProdSigmaChain.chain` (q = m, n = P) gives `∑ dim S_j + 1 ≤ P`.

### PEqualNP/Gct/L102.lean
L-gct-102: `p + 1` row subspaces `W_1, ..., W_p, X` of `ℂ^q` all of whose level sums (over `k`-sets of rows, `k ≥ 1`, of the injective sums) vanish, and a subspace `Y` of the zero-sum hyperplane of `ℂ^p`, have total dimension at most `p + q - 2`. Proof (helper `SProduct`): zero rows isolate each injective sum; `InvisibleBlock.diag_of_inj` and `ProdSigmaChain.chain` give `∑ dim W_i + dim X + 1 ≤ q`; the sum functional gives `dim Y + 1 ≤ p`.

### PEqualNP/Gct/L163.lean
L-gct-163 (T3): if `A + B` is totally isotropic, `C` is orthogonal to `A`, to `B` and to `A * B`, and `∑ a_i^4` vanishes on `A`, then `dim A + dim B + dim C ≤ m`. Proof (notes/gct-086-core/t3/notes.md, F2): with `X = (C1 + A)(C1 + B)` and `H = stab X`, Kneser (L-gct-065) for `H(C1 + A)` and `H(C1 + B)`, whose product is `X` with stabilizer `H`, gives `a + b + h ≤ dim X + dim (H ⊓ A) + dim (H ⊓ B)`; the half bound for isotropic subspaces of `H` and Lemma P (helper `T3LemmaP`) give `dim (H ⊓ A) + dim (H ⊓ B) + 1 ≤ h`; so `a + b ≤ dim (A + B + AB)`, and `C` lies in its orthogonal (assembly in hel

### PEqualNP/Gct/L169.lean
L-gct-169, the corner lemma. A linear space of `4 × 4` complex matrices of dimension at least seven on which the permanent vanishes contains, for any two rows and any two columns, a nonzero member vanishing on both rows or a nonzero member vanishing on both columns. Proof: the members vanishing on the corner block of the chosen rows and columns form a space of dimension at least three, on which the permanent is the product of the `2 × 2` permanents of the two complementary blocks; one factor vanishes on the whole space, and a space on which a `2 × 2` permanent vanishes has dimension at most tw

### PEqualNP/Gct/L218.lean
L-gct-218: for every field, every `c > 0` and every `d`, eventually in `n` the riffle rank of `pairId (Fin n)` is below `c n ^ 2 / (log₂ n) ^ d`. Proof: `t = Nat.clog 2 n`, the bound `3 ^ t` of L-gct-097, and `t ^ d / (4 / 3) ^ t → 0`, `PEqualNP.Gct.Helpers.RiffleBelow.main`.

### PEqualNP/Gct/Helpers/BadZero.lean
Helper module, proofs only. A zero of the permanent with a large linear space through it inside the permanent hypersurface. For `m = k + 2` the point `badZero k` is the matrix in blocks `[[-1, e1ᵀ], [e1, I]]`: entry `(0, 0)` is `-1`, entries `(0, 1)` and `(1, 0)` are `1`, the diagonal entries `(i, i)` with `0 < i` are `1`, and every other entry is `0`. The space `upperSpace k` is the space of points supported on the pairs `(i, j)` with `0 < i < j`. The permanent vanishes on `badZero k + t` for every `t` in `upperSpace k`, and `upperSpace k` has dimension `(k + 1) * k / 2`.

### PEqualNP/Gct/Helpers/BertiniLite.lean
Bertini-lite: a form whose singular points lie in finitely many subspaces of dimension at most `q` has a smooth restriction to a general subspace of dimension `d` when `d + q ≤ n`. The linear algebra (a `d`-dimensional parametrized subspace meeting each of finitely many small subspaces only at the origin) is proved here; the passage from "no singular point on the subspace" to "smooth restriction" is taken as a hypothesis (the statement of L-gct-053).

### PEqualNP/Gct/Helpers/BezCount.lean
Helpers for L-gct-042 (count lemma B), the dimension lower bound, with no regular sequence. Main result `bez_finrank_ge`: if the top forms of `f_1, .., f_n` in `C[x_1, .., x_n]` have only the trivial common zero, then `dim_C C[x] / (f) >= prod_i totalDegree f_i`. Route (elementary, no Koszul complex, no Cohen-Macaulay theory): 1. `bez_filtered_gen`: every polynomial `P` of degree at most `T` is a `C`-combination of `f^a * x^b` with `sum_i d_i a_i <= T` and `|b| <= D0` (graded Nakayama along the top forms). 2. Hence `C[x]` is a finite module over `A = C[f_1, .., f_n]`, so the `f_i` are algebrai

### PEqualNP/Gct/Helpers/BezFinite.lean
Helpers for L-gct-034, count lemma B (Bezout lower bound), commutative algebra route. Count lemma B: a square system `f_1, .., f_n` in `C[x_1, .., x_n]` whose top forms have only the trivial common zero, and all of whose zeros have invertible Jacobian, has at least `prod_i totalDegree f_i` zeros. It is stated here as the Prop `BezCountB`. What this file proves is the finiteness half (the "easy" filtered direction): * `bez_exists_pow_mem`: if the top forms `g` have only the trivial common zero, every `X j ^ N` lies in `(g)` for some `N` (Nullstellensatz). * `bez_monomial_mem`: every monomial of

### PEqualNP/Gct/Helpers/BezoutBox.lean
Helpers for L-gct-038: an elementary Bezout bound with `D i + 1`. A polynomial map with component degrees at most `D i` has at most `∏ (D i + 1)` zeros with invertible Jacobian. Route: perturb `F i` by `c * X i ^ (D i + 1)`; the nondegenerate zeros persist (`nondeg_zeros_persist`); on the common zeros of the perturbed system every polynomial function agrees with a combination of box monomials (exponents `s i ≤ D i`); the polynomial functions on a finite point set are all functions; so the point count is at most the number of box monomials.

### PEqualNP/Gct/Helpers/BezPoints.lean
Helpers for L-gct-042 (count lemma B), the point count. * `bez_points_ge`: if `C[x]/(f)` is finite dimensional and every common zero of `f` has invertible Jacobian, then there are at least `dim_C C[x]/(f)` common zeros. Route: Taylor at a zero `p` gives `m_p ≤ (f) ⊔ m_p^2`, hence `m_p ≤ (f) ⊔ m_p^N`; the ideals `(f) ⊔ m_p^N` are pairwise coprime, so their meet is their product, which lies in `(f) ⊔ (prod_p m_p)^N`; the Nullstellensatz puts `(prod_p m_p)^N` in `(f)` for large `N`. So the vanishing ideal of the zeros lies in `(f)`, and evaluation at the zeros is injective on `C[x]/(f)`. * `bezCo

### PEqualNP/Gct/Helpers/BlockIsotropic.lean
Helper module for L-gct-055, proofs only. A linear space of `3 × 3` matrices on which the permanent stays constant along the all ones matrix is totally isotropic for the polar form of the quadratic part of the permanent at that point; the form is nondegenerate on the full nine-dimensional space, so the space has dimension at most four.

### PEqualNP/Gct/Helpers/Border064.lean
Border form of L-gct-064, conditional on the border subspace reduction (the statement of L-gct-069, the border form of L-gct-035). Mirrors `bound_of_fermat` in `MainAssembly`: the zero `J - m E_11`, L-gct-062 and L-gct-061 are unchanged; only the L-gct-035 step is replaced by the hypothesis. Helper, not a recorded lemma.

### PEqualNP/Gct/Helpers/BorderedPerm.lean
Helper module, proofs only. The bordered expansion of the permanent: the expansion along the last column, along the last row, and the two combined for a matrix written in blocks `[[N, g], [r, c]]`; the corner coefficient of the permanent; and the identity comparing the permanent on the all ones matrix with the permanent on `sigma4`, the all ones `4 × 4` matrix with corner entry `-3`. Helper for L-gct-036.

### PEqualNP/Gct/Helpers/BorderMR.lean
The border Mignon-Ressayre bound (helper for L-gct-010). If `perm_m` is a coefficientwise limit of polynomials `q k` with determinantal expressions of size `n`, the smooth zero `y` of the permanent with nondegenerate Hessian persists: by the inverse function theorem in the space of (coefficients, line parameter) there are zeros `x k` of `q k` with `x k → y`. The Hessians of `q k` at `x k` tend to the Hessian of `perm_m` at `y`, so one of them is invertible, and the rank bound of L-gct-014 at a zero gives `m² ≤ 2n`.

### PEqualNP/Gct/Helpers/BorderSubspace.lean
Helpers for L-gct-069 (border subspace reduction). Let `q k → perm_m` coefficientwise, each `q k` a determinant of an `n × n` matrix of affine forms, and `y` a zero of `perm_m`. * On the line `y + s w` through a point where `perm_m` is nonzero, root persistence gives zeros `y k = y + s k • w` of `q k` tending to `y`. * At each `y k` the argument of L-gct-035 gives a subspace of dimension at least `m ^ 2 - n` on which `q k (y k + ·)` vanishes; pick an orthonormal `(m ^ 2 - n)`-tuple in it. * Orthonormal tuples form a compact set, so a subsequence converges to an orthonormal tuple, whose span `L

### PEqualNP/Gct/Helpers/BorderSubspaceRoots.lean
Helpers for L-gct-069 (border subspace reduction): root persistence for univariate complex polynomials of bounded degree. If `f k → g` coefficientwise, `g ≠ 0` and `g 0 = 0`, then the `f k` have roots tending to `0`. The reason: a polynomial with no root in the disc of radius `ε` is its constant term times `∏ (1 - X / r)` over its roots, whose coefficients are bounded by `(1 + ε⁻¹) ^ deg`, so every coefficient is bounded by the constant term times that factor.

### PEqualNP/Gct/Helpers/BorderSubst.lean
Border determinantal expressions are preserved by affine substitutions. Helper for L-gct-023.

### PEqualNP/Gct/Helpers/ChainRule.lean
Chain rule for partial derivatives under substitution of variables. Helper for L-gct-012 and L-gct-014.

### PEqualNP/Gct/Helpers/ChartA.lean
Helper module for L-gct-048 (chart choice), proofs only. The cone of common zeros of `G, D_{v_1} G, .., D_{v_h} G` in `h + 2` variables, with independent gradients at each nonzero point, is a finite union of lines: near a nonzero zero `x` the map `y ↦ (y j₀, G y, D_{v_k} G y)` is injective by the inverse function theorem, and it takes the same value at a zero `y` and at the point `(y j₀ / x j₀) • x` of the line through `x`. Compactness of the unit sphere gives finitely many lines, and a covector avoiding finitely many hyperplanes exists over an infinite field.

### PEqualNP/Gct/Helpers/ColumnCore.lean
# Column-product core for any number of rows (helpers for L-gct-175) Generalizes `Helpers/ThreeRowRado.lean` from three rows to a finite row type `ρ`. The centred hypothesis is kept in product form: every element of `V` vanishes outside the column support `C`, and for every scalar `c` the sum over `C` of the column products of `c + x` is `|C| c^|ρ|`. Strong induction on `|C|`, Rado's theorem (L-gct-171) for the transversal step, and evaluation at `c = 1` for the contradiction. Conjecture until checked.

### PEqualNP/Gct/Helpers/ConeReduction.lean
Helper module, proofs only. Helpers for L-gct-050 (cone reduction): if the permanent vanishes on `y + L` for a linear space `L`, then it vanishes on `u • y + L` for every scalar `u`, by homogeneity for `u ≠ 0` and by continuity at `u = 0`.

### PEqualNP/Gct/Helpers/Corank.lean
The corank-one reduction for determinants of matrices of polynomials. Jacobi's formula for the derivative of a determinant, the rank-one form of the adjugate of a singular matrix with nonzero adjugate, and their combination: at a zero of `det A` where some partial derivative of `det A` does not vanish, the evaluated matrix has one-dimensional left and right kernels spanned by `v` and `u`, and every partial derivative of `det A` there is `v ⬝ᵥ (∂_k A) *ᵥ u`.

### PEqualNP/Gct/Helpers/CornerLemma.lean
Helper module for L-gct-169, the corner lemma. Let `W` be a linear space of `4 × 4` complex matrices of dimension at least seven on which the permanent vanishes, and fix two rows `I` and two columns `J`. The members of `W` vanishing on the block `I × J` form a space `W0` of dimension at least three. On it the permanent is the product of the `2 × 2` permanents of the blocks `I × J'` and `I' × J` (primes for complements), so one of the two factors vanishes on all of `W0`. The `2 × 2` permanent `a d + b c` vanishes on no subspace of dimension three, so some nonzero member of `W0` also vanishes on

### PEqualNP/Gct/Helpers/CubicAssembly.lean
Assembly of a cubic lower bound on the border determinantal complexity of the permanent from three ingredients taken as hypotheses. Helper for L-gct-027.

### PEqualNP/Gct/Helpers/DetExprExists.lean
# Every polynomial has a determinantal expression Non-vacuity witness for the determinantal complexity lower bounds: every multivariate polynomial over a commutative ring is the determinant of a square matrix with affine entries, in particular the permanent `perm_m` for every `m`. The proof goes through an inverse free form of an algebraic branching program. `IsABP p` says there are a finite index type `ι`, a matrix `A` over `ι` with affine entries and determinant `1`, an affine row `u`, a constant column `v` and a column `w` with `A *ᵥ w = v` and `u ⬝ᵥ w = p` (so `p = u A⁻¹ v`). This predicat

### PEqualNP/Gct/Helpers/DetExprHessian.lean
Hessian rank at zeros of a polynomial with a determinantal expression. Helper for L-gct-014.

### PEqualNP/Gct/Helpers/DetHessian.lean
The Hessian of the determinant has rank at most `2n` at a singular matrix. Helper for L-gct-012.

### PEqualNP/Gct/Helpers/DetRadical.lean
A matrix in the radical of the Hessian quadratic form of the determinant at a singular matrix `M` is killed by the adjugate of `M` on both sides. Helper for L-gct-012.

### PEqualNP/Gct/Helpers/DimCount.lean
# A dimension count for matrices compatible with a corank-one matrix If `det M = 0` and `adj M ≠ 0`, then `adj M = v uᵀ` with `v, u ≠ 0` and the image of `M` is the hyperplane `uᵀ y = 0`. Any matrix `D` with `D M = adj(M) X` then has the form `v aᵀ + b uᵀ`, and the extra constraints `D A0 = 0`, `A0 D = 0` (with `A0 ≠ 0`, `uᵀ A0 = 0`) cut the dimension of a space of such `D` down to at most `2 n - 3`.

### PEqualNP/Gct/Helpers/FactZ.lean
Helpers for L-gct-059 (Fact Z) and `PEqualNP.Gct.Rung.BoundedZeros`: the zeros of a system of `k` polynomials in `l` variables whose top forms `g` (all of degree `e`) have only the trivial common zero are bounded uniformly in the lower order terms. * `fz_exists_pow_mem`, `fz_monomial_mem`, `fz_homog_decomp`: the Nullstellensatz step of `BezFinite`, for `k` forms in `l` variables. * `factz_reduce`: there is `D0`, depending on `g` alone, such that for every `f` with `totalDegree (f i - g i) < e`, every polynomial is congruent mod `(f)` to one of degree `< D0`. * `factz_card_le`: a finite set of 

### PEqualNP/Gct/Helpers/FermatFromKneser.lean
Helper for L-gct-061, proofs only. The Kneser statement for codes over `ℂ` (the form of L-gct-065) implies the sharp Fermat bound: a subspace `W` of `ℂ^M` on which both power sums `∑ x_i^2` and `∑ x_i^3` vanish has `3 * dim W ≤ M`. The proof follows the notes in `FermatProof.md`: polarize, split along an idempotent of the stabilizer of `(W + ℂ1) W`, and apply Kneser when the stabilizer is the scalars.

### PEqualNP/Gct/Helpers/FermatIterated.lean
Helper for L-gct-067, proofs only. The Kneser statement for codes over `ℂ` (the form of L-gct-065) implies the iterated Fermat bound: a subspace `W` of `ℂ^M` on which the power sums `∑ x_i^j`, `2 ≤ j ≤ k`, all vanish has `k * dim W ≤ M`. This generalizes the order 3 proof of `FermatFromKneser.lean`: with `S = W + ℂ1` and the chain `V_a = S^a W`, polarization gives `V_(k-2) ⊥ W`; one splits along an idempotent of the stabilizer of `V_(k-2)`, and when that stabilizer is the scalars so are the stabilizers of all `V_a`, `a ≤ k - 2`, and Kneser applied to `(S, V_a)` gives `dim V_(a+1) ≥ dim V_a + d

### PEqualNP/Gct/Helpers/GapLemma.lean
Helpers for `PEqualNP.Gct.L150`: a polynomial with nonzero constant term over a field of characteristic zero, with `s` distinct roots in an algebraic closure, whose coefficients vanish on a window `[n, n + s)` with `n ≥ 1`, has all coefficients from `n` on equal to zero.

### PEqualNP/Gct/Helpers/GReduction.lean
Helpers for L-gct-077, the reduction of the zero-subspace bound at `Sigma_(n+1)` to the level-space problem for `perm_n`. For `s` an `n x n` matrix and `t` its extension by zeros on row and column `0`, with `x_i = 1 + c * s (σ i, i)`: `perm_(n+1) (Sigma + c t) = - c * d/dc perm_n (J + c s)`, proved permutation by permutation via `Equiv.Perm.decomposeFin`.

### PEqualNP/Gct/Helpers/GrenetMatrix.lean
Helper module, proofs only. The subset graph matrix of Grenet (2011): vertices the subsets of `Fin m`, an edge from `S` to `S ∪ {j}` of weight `w |S| j`. The row vector of path sums `f` solves `f * (1 - N) = e_∅`, the matrix `1 - N` has determinant one, hence the path sum of the full set is an entry of the adjugate of `1 - N`, and for the weights `x_{s, j}` it is the permanent.

### PEqualNP/Gct/Helpers/GrenetMinor.lean
Helper module, proofs only. An entry of the adjugate of a square matrix with affine entries has a determinantal expression of size one less than the matrix: it is, up to a sign, the determinant of a minor, and the sign is absorbed in one row.

### PEqualNP/Gct/Helpers/GrenetPaths.lean
Helper module, proofs only. The path sums of the subset graph: for weights `w s j` (step number `s`, added element `j`), `pathSum w s S` is the sum over the ways to build the set `S` in `s` steps of the product of the weights. It equals a permanent, by the expansion of the permanent along its last row.

### PEqualNP/Gct/Helpers/HessKernel.lean
The linear algebra behind L-gct-013: the Hessian of the permanent at the point of Mignon and Ressayre has trivial kernel. Stated on an arbitrary array `V`.

### PEqualNP/Gct/Helpers/InvisibleBlock.lean
Helper for L-gct-098 (Lemma I), proofs only. A space `W` of `P × m` matrices on which every column-set injective sum vanishes. Three steps. 1. Echelon by last nonzero column: `Wc W n` is the part of `W` vanishing on the columns `≥ n`, and `S W j` is the space of the columns `j` of `Wc W (j+1)`. Rank-nullity telescopes to `finrank W = ∑ j, finrank (S W j)`. 2. The injective sums vanish on families with column `y` taken from `S W y`: replace the columns of an element of `W` by prescribed ones, one column at a time, using a lift and additivity of the injective sum in one column. 3. Moebius withou

### PEqualNP/Gct/Helpers/LevelLow.lean
Helper module, proofs only. A level space of the permanent of dimension `2 * n - 3`: the matrices supported on the last row and the last column, whose last row sums to zero off the corner and whose corner is minus the sum of the last column off the corner. On the all ones matrix plus such a matrix the permanent is `n!`.

### PEqualNP/Gct/Helpers/LevelThree.lean
Helper module, proofs only. A linear space of `3 × 3` complex matrices on which the permanent stays `6` along the all ones matrix has dimension at most three. Route. In Fourier coordinates for the cyclic shifts of rows and columns (`w` a root of `w ^ 2 + w + 1`), a matrix `t` of entry sum zero is `fm w x` for eight numbers `x`, and `perm (J + t) = 6 + 3 * c6 x` for an explicit cubic `c6`. The quadratic part of `c6` pairs the eight coordinates in four hyperbolic pairs, and a space on which `c6` vanishes is totally isotropic for it. An isotropic space meets trivially some coordinate space that t

### PEqualNP/Gct/Helpers/MainAssembly.lean
Assembly for L-gct-064: the Fermat statement for subspaces killing the second and third power sums implies the bound `2 m ^ 2 + 11 ≤ 3 n + 10 m`, via L-gct-035 and L-gct-062. Helper, not a recorded lemma.

### PEqualNP/Gct/Helpers/MethodCeiling.lean
Helpers for L-gct-044 (ceiling of the subspace method): row linearity of the permanent, row scaling, and subspaces of matrices cut out row by row.

### PEqualNP/Gct/Helpers/MignonRessayre.lean
The Hessian bound of L-gct-014 on any finite type of variables. Helper for L-gct-009.

### PEqualNP/Gct/Helpers/MincExpansion.lean
Helper module (proofs only): the Minc expansion of the permanent of `J + t`, with `J` the all-ones matrix, `perm (J + t) = ∑_{k = 0}^{n} (n - k)! * M_k t`, where `M_k t` is the sum of all `k × k` subpermanents of `t`. The proof expands each factor `1 + t (σ j, j)`, groups by the set `C` of columns where `t` was chosen, and counts the permutations extending a given injection of `C` into the rows: there are `(n - k)!` of them.

### PEqualNP/Gct/Helpers/MRPlusOne.lean
The `m² + 2 ≤ 2n` bound for determinantal expressions of the permanent, assuming the pointwise step `adj(A(y)) A₀ = 0 = A₀ adj(A(y))` at smooth zeros `y` of the permanent with Hessian of full rank.

### PEqualNP/Gct/Helpers/OrbitClosure.lean
A determinantal expression puts the padded permanent in the orbit closure of the determinant. Helper for L-gct-006.

### PEqualNP/Gct/Helpers/OrderConditions.lean
Helper module, proofs only. First and second order conditions for a polynomial vanishing on a line: if `p` vanishes at `y + s • t` for every scalar `s`, then the gradient of `p` at `y` kills `t` and the Hessian quadratic form of `p` at `y` vanishes at `t`.

### PEqualNP/Gct/Helpers/ParamTrans.lean
# Parametric transversality If the zero set of a `C^1` map `f : E × P → E` is cut out transversally in the total space, then for almost every parameter `c` every zero of `f (., c)` is nondegenerate. The proof is local: near a zero `z0` the map `z ↦ (f z, L z)` is a local diffeomorphism for a suitable linear `L : E × P → P`, its inverse parametrises the zeros by `t ↦ Ψ (0, t)`, and the bad parameters are the image of critical points of `t ↦ (Ψ (0, t)).2 : P → P`, which is null by the equidimensional Sard lemma. A countable subcover finishes.

### PEqualNP/Gct/Helpers/PermCount.lean
Counting permutations with prescribed values on a finite set. Helper for L-gct-013.

### PEqualNP/Gct/Helpers/PermHessian.lean
The Hessian of the permanent at the point of Mignon and Ressayre. Helper for L-gct-013.

### PEqualNP/Gct/Helpers/Persist.lean
# Persistence of nondegenerate zeros under coefficientwise convergence A polynomial map `F : ℂ^d → ℂ^d` has a nondegenerate zero at `x` when every component vanishes at `x` and the Jacobian determinant at `x` is nonzero. If `Fk k → F` coefficientwise, with all `Fk k i` of total degree at most `D`, then every nondegenerate zero of `F` is a limit of nondegenerate zeros of `Fk k`, and so `Fk k` has, for all large `k`, at least as many nondegenerate zeros as `F`. The proof is soft. Polynomials of degree at most `D` are parametrized by their coefficient vectors on a finite box of monomials; evaluat

### PEqualNP/Gct/Helpers/Pointwise.lean
The pointwise Mignon-Ressayre plus one argument: at a smooth zero `y` of `perm_m` with nondegenerate Hessian, a small determinantal expression `A = A₀ + L` of `perm_m` has `adj (A y) * A₀ = 0 = A₀ * adj (A y)`. Homogenize `A` with a new variable `s`; its determinant is `s ^ (n - m) * perm`, whose Hessian at `(1, y)` has a kernel. The rank bound on the Hessian of the determinant forces a kernel vector of `Hess det (A y) * J`, which is a multiple of `(1 + c) A₀ - c A y`, and L-gct-020 finishes.

### PEqualNP/Gct/Helpers/PolarArith.lean
Arithmetic behind L-gct-041: a weighted count inequality, valid for all test points `(p, q)`, forces `(r - 1) * (h + 1) ≤ 11 * n`. Three ranges of `2 * n` against `h + 1`: * `2 * n ≤ h + 1`: the test point `(4 ^ (h + 1), 1)` contradicts the hypothesis; * `2 * n = h + 2`: the test point `(h + 1, 1)` gives `(r - 1) * (h + 1) < 4 * n`; * `2 * n = m + h + 2` with `1 ≤ m`: the test point `(h + 1, m)` and `(1 + x / m) ^ m ≤ exp x` give `(r - 1) * (h + 1) < 2 * e * (2 * n - 1)`.

### PEqualNP/Gct/Helpers/PolarAsm.lean
Helpers for L-gct-049: the statements of L-gct-047 (independence of the gradients for some directions `v`) and L-gct-048 (a covector `a` with no polar zeros on `a.x = 0`) give the statement of L-gct-034, through count lemma B (L-gct-042). The one non-formal point: none of the forms `G`, `a.x`, `D_{v_k} G` is the zero polynomial. This follows from `polarAsm_nontrivial_zero`: `n` forms of positive degree in `n` variables, one of them zero, have a nonzero common zero. Proof: otherwise `C[x]/(g)` is finite dimensional of some dimension `K`; replacing each zero form by `X_0 ^ (K + 1)` keeps the onl

### PEqualNP/Gct/Helpers/PolarFermat.lean
Helpers for L-gct-043: the Fermat form `G = sum_j x_j ^ r` in `h + 2` variables has `r * (r - 1) ^ h` simple polar points on the chart `x_1 = 1`, exhibited. Coordinates: index `0` is the free coordinate `y`, index `1` is the chart coordinate `x_1` (the covector is `a = e_1`), and index `k + 2` is `x_(k + 2)` for `k : Fin h`. The directions are `v_k = e_1 - alpha e_(k + 2)`, so `D_(v_k) G = r (x_1 ^ (r - 1) - alpha x_(k + 2) ^ (r - 1))`. With `beta = 1 / (h + 1)` and `alpha = beta ^ (-(r - 1))`, the points are `(y, 1, zeta_k beta)` with `zeta_k ^ (r - 1) = 1` and `y ^ r = -(1 + beta ^ r * sum_k

### PEqualNP/Gct/Helpers/PolarGeneric.lean
Helpers for L-gct-034 (hard link H4): polar points of a form. For a form `G` of degree `r` in `h + 2` variables, a covector `a` and directions `v k`, the polar system is `(G, a.x - 1, D_{v_1} G, .., D_{v_h} G)`. The main result here, `polar_jacobian_det_ne_zero`, says that its Jacobian at a zero `x` is invertible as soon as the `h + 1` gradients of the homogeneous equations `G, D_{v_1} G, .., D_{v_h} G` at `x` are linearly independent. The covector row drops out by Euler's identity, since `a.x = 1` while every gradient of a form vanishes on `x`. So H4 reduces to the purely homogeneous statemen

### PEqualNP/Gct/Helpers/PolarLift.lean
The polar lift: simple polar points of a determinant of affine forms lift to nondegenerate zeros of a bilinear system in the point and the two kernel vectors, and the weighted Bezout statement on the lifted system gives the weighted count of the polar points.

### PEqualNP/Gct/Helpers/PolarLift1.lean
General tools for the polar lift (first part). The directional derivative of a polynomial at a point, a weighted degree predicate on the support of a polynomial, the transport of the weighted Bezout statement from `Fin N` to an arbitrary finite index type (with "the derivative is injective" in place of a nonzero determinant), a linear form avoiding finitely many nonzero vectors, the normal form of a polynomial of total degree at most one, and the linear algebra of a corank-one matrix.

### PEqualNP/Gct/Helpers/PolarSard.lean
# Generic polar directions of a smooth form give independent gradients (H4) For a smooth form `G` of degree `r` in `h + 2` variables there are directions `v_1, .., v_h` such that at every nonzero common zero `x` of `G, D_{v_1} G, .., D_{v_h} G` the gradients of these `h + 1` forms at `x` are linearly independent. The proof takes parametric transversality as a hypothesis (`h4_of`). In the chart `x_{j1} = 1` the map `(y, V) ↦ (G(x(y)), (D_{V_k} G (x(y)))_k)` has a surjective derivative at each zero: the `V` directions cover the last `h` components because the gradient of `G` does not vanish, and

### PEqualNP/Gct/Helpers/PowerSum.lean
Helpers for L-gct-029: the power sum `x_1 ^ r + ... + x_d ^ r` is homogeneous of degree `r` and its partial derivatives vanish together only at the origin.

### PEqualNP/Gct/Helpers/ProdSigma.lean
Helpers for L-gct-079 (product-type linear spaces through Sigma_m inside the permanent hypersurface have dimension at most 2m - 2). The permanent of a matrix whose rows outside a set `T` are all ones is handled without any sum over injections: `sum_mul_permanent` (multiply one row at a time pointwise by a vector) and invariance under row swaps give the recursion `rowMat_rec`, and the closed formula `rowMat_perm_formula` follows by induction on the set of special rows. The main theorem `main` takes the chain inequality (proved by another module) as a hypothesis.

### PEqualNP/Gct/Helpers/ProdSigmaChain.lean
Helper for L-gct-079, proofs only. Trace-independent subspaces of `ℂ^n`: if `V_1, ..., V_q` are subspaces of `ℂ^n` such that the sum of the coordinates of every product `t_(i_1) ... t_(i_r)` (coordinatewise, `r ≥ 1`, distinct indices, `t_i ∈ V_i`) vanishes, then the span of all such products, the empty one included, has dimension at least `1 + ∑ dim V_i`. The proof is a chain of Kneser steps (L-gct-065). With `A` the span of the products over subsets of a set `T` of indices and `k ∉ T`, the step is `dim (A (V_k + ℂ1)) ≥ dim A + dim V_k`. Let `H` be the stabilizer of `P = A (V_k + ℂ1)`; it is a

### PEqualNP/Gct/Helpers/PsumAsm.lean
# Assembly of the power sum bound The bound `(r - 1) * (d - 1) ≤ 11 * n` for the power sum `∑ i, X i ^ r` in `d` variables with a border determinantal expression of size `n`, from the statement of the weighted count for the polar system of a determinant of affine forms (L-gct-040, half (b)), the checked count of simple polar points of the Fermat form (L-gct-043), the checked persistence of nondegenerate zeros (L-gct-030) and the checked arithmetic (L-gct-041).

### PEqualNP/Gct/Helpers/RadoLinear.lean
Helpers for L-gct-171: Rado's transversal theorem for linear matroids, by the Rado / Mirsky reduction (shrink a set of size at least two while keeping the rank condition, using submodularity of the dimension of spans).

### PEqualNP/Gct/Helpers/RankOne.lean
Helper module, proofs only. The injection form of the Minc coefficients of `perm (J + t)` and the rank-one lemma. For an `n × n` matrix `t` (a function `Fin n × Fin n → ℂ`) let `Mk n k t` be the sum over `k`-subsets `S` of rows and `T` of columns of the permanent of `t[S, T]`. Then * `injForm`: `k! * Mk n k t = ∑ i : Fin k ↪ Fin n, ∑ j : Fin k ↪ Fin n, ∏ a, t (i a, j a)`; * `MkPol n k ts` is the `k`-linear form `∑ i, ∑ j, ∏ a, ts a (i a, j a)` (the full polarization of `Mk n k` times `k!`), with `MkPol_diag : MkPol n k (fun _ => t) = k! * Mk n k t`; * `MkPol_rankOne`: on rank-one arguments `u 

### PEqualNP/Gct/Helpers/RealLevel.lean
Helper module, proofs only. The off-row, off-column product sum of a `p × q` array equals the square of the total sum, minus the squared row sums, minus the squared column sums, plus the squared entries. Over the reals, a linear space of arrays on which both the total sum and this product sum vanish is mapped injectively by the row and column sum map into the pairs of sum-zero vectors, so its dimension is at most `p + q - 2`.

### PEqualNP/Gct/Helpers/Riffle.lean
Helpers for L-gct-095, L-gct-096 and L-gct-097: riffle rank (two blocks) of the tensor square of the identity, `pairId X F a b c d = [a = b] * [c = d]`. * `rank_fin_two`: over every commutative ring, `pairId (Fin 2)` is a sum of three riffle-basic functions (an explicit identity, checked on all 16 points; no division, valid in characteristic 2). * `of_fintype`: a sum of riffle-basic functions over any finite index type `ι` has riffle rank at most `Fintype.card ι`. * `rank_prod`: riffle rank is submultiplicative on `pairId` under products of index types. * `rank_of_injective`: `pairId X` inheri

### PEqualNP/Gct/Helpers/RiffleBelow.lean
Helpers for L-gct-218: with `t = Nat.clog 2 n` one has `n ≤ 2 ^ t < 2 n`, the riffle rank of `pairId (Fin n)` is at most `3 ^ t`, and `3 ^ t` is eventually below `c n ^ 2 / (log₂ n) ^ d` because `t ^ d / (4 / 3) ^ t → 0`.

### PEqualNP/Gct/Helpers/S2ElemPlan.lean
Plan module for the elementary proof of the two-row case of conjecture S (hub row L-gct-143), after the paper proof in `notes/gct-086-S-p2-elementary.md`. It holds the shared definitions and the statements of the pieces as `Prop`s; each piece is proved in its own file.

### PEqualNP/Gct/Helpers/S2Height.lean
Helpers H and P for Lemma S2 (route R3, R4, start of R5): the ideal of variables `m0` in `MvPolynomial (Fin d) k` is prime, has height at least `d`, so it is minimal over no ideal spanned by fewer than `d` elements; if it is not minimal over `I ≤ m0`, some prime between misses a variable.

### PEqualNP/Gct/Helpers/S2Val.lean
# Lemma T for the two-row S2 route (hard link L-gct-086) `tlin`: pure linear algebra (route step T6). `valT`: the valuation lemma (route steps T1 to T6).

### PEqualNP/Gct/Helpers/S2ValExists.lean
# Lemma V for Lemma S2 (L-gct-086) Over an algebraically closed field `k`, an element `y` of a field extension `K` that is not in the image of `k` lies in the maximal ideal of some valuation subring of `K` containing `k`.

### PEqualNP/Gct/Helpers/Sigma4Space.lean
Helper module for L-gct-087. An explicit seven dimensional linear space of `4 × 4` complex matrices, through the all ones matrix with corner `-3`, on which the permanent vanishes. With `w` a root of `w ^ 2 + w + 1`, put `U1 = (3, 0, 3 + 3 w, 2 + w)` and `U2 = (0, 3, -3 w, 1 - w)`. The space is the set of matrices with rows `s1 U1 + t1 U2`, `s2 U1 + t2 U2`, `(3 a, 3 b, -3 w a + 3 (1 + w) b, c)` and `(3 a, 3 b, -3 w a + 3 (1 + w) b, 2 (w - 1) a - (4 + 2 w) b - c)`. Its permanent is `(108 (s1 s2 + t1 t2) a b - 54 (s1 t2 + t1 s2) (a ^ 2 + b ^ 2)) * (w ^ 2 + w + 1)`.

### PEqualNP/Gct/Helpers/SigmaReduction.lean
Helper for L-gct-062, the reduction at the point of Mignon and Ressayre. For a direction `t` of `L` that vanishes on the first row and column and has vanishing row and column sums, the second and third order Taylor terms of the permanent along `t` are nonzero multiples of the power sums of `t`; these directions form a subspace of codimension at most `4 n` in `L`, mapped injectively to `n × n` matrices by restriction to the block.

### PEqualNP/Gct/Helpers/SigmaSums.lean
Helper for L-gct-062: sums over pairwise distinct indices, and the second and third order distinct sums of a matrix whose row and column sums all vanish.

### PEqualNP/Gct/Helpers/SigmaThird.lean
Helper for L-gct-062: the third partial derivatives of the permanent at the point of Mignon and Ressayre, at three positions off the first row and column.

### PEqualNP/Gct/Helpers/SmoothAssembly.lean
# Assembly of the smooth form bound The bound `(r - 1) * (d - 1) ≤ 11 * n` for a smooth form of degree `r` in `d` variables with a border determinantal expression of size `n`, from three statements taken as hypotheses (the count of nondegenerate zeros of the polar system of a smooth form, the weighted count for the polar system of a determinant of affine forms, and the arithmetic that turns the two into the bound) and the checked persistence of nondegenerate zeros under coefficientwise limits. The polar system of `f` with covector `a` and vectors `v` is `Fin.cons f (Fin.cons (∑ j, C (a j) * X 

### PEqualNP/Gct/Helpers/SProduct.lean
Helper for L-gct-102, proofs only. `p + 1` row subspaces of `ℂ^q`, indexed by `Option (Fin p)`, on which every level sum (the sum over all `k`-sets of rows of the injective sums) vanishes, plus a subspace `Y` of `ℂ^p` inside the zero-sum hyperplane. 1. Isolation: putting zero rows outside a set `A` kills every `k`-set other than `A` in the level sum with `k = card A`, so every injective sum over a nonempty set of rows vanishes. 2. Transport to `Fin (p + 1)` by `finSuccEquiv` (reindexing the embeddings), then `InvisibleBlock.diag_of_inj` (diagonal sums vanish) and `ProdSigmaChain.chain` give `∑

### PEqualNP/Gct/Helpers/STwoRow.lean
Helper module, proofs only. Two-row isotropic spaces: a linear space of pairs of rows of length `q ≥ 2` on which both the total entry sum and the off-diagonal row product `∑_{j ≠ l} a_j b_l` vanish has dimension at most `q - 1`. The polar form of the off-diagonal product is a nondegenerate symmetric bilinear form, the space is isotropic for it, and the all ones vector lies in its orthogonal but not in the space.

### PEqualNP/Gct/Helpers/SubspaceReduction.lean
Helpers for L-gct-035 (subspace reduction): a polynomial of total degree at most one is affine, so its value at `y + t` is its value at `y` plus a linear function of `t`.

### PEqualNP/Gct/Helpers/SupportCriterion.lean
Helper module (proofs only): the support criterion for `perm (J + t)` when `t` is a sum of rank-one matrices (Binet-Cauchy for permanents). For vectors `u_i, w_i ∈ ℂ^n` and scalars `c_i` (`i < d`), let `A = ∏_j (1 + ∑_i u_i(j) X_i)` and `B = ∏_j (1 + ∑_i w_i(j) X_i)` in `ℂ[X_1, .., X_d]`, with coefficients `a_α`, `b_α`. Then `perm (J + ∑_i c_i u_i w_iᵀ) = ∑_α (n - |α|)! * α! * a_α * b_α * c^α`. The proof expands each column factor over a label `o : Option (Fin d)` (`none` for the entry `1`, `some i` for the `i`-th rank-one term). A labelling `μ` of the columns has a type `typ μ`, the number of

### PEqualNP/Gct/Helpers/T3Assembly.lean
Helper for L-gct-163, proofs only. Assembly of T3 (notes/gct-086-core/t3/notes.md, F2) from Kneser (L-gct-065) and two facts about subalgebras from `T3LemmaP`: `iso_half` (an isotropic subspace of a unital subalgebra `H` has at most half its dimension) and `lemmaP` (if it is moreover isotropic for the four-fold form, strictly less than half). With `X = (C1 + A)(C1 + B)` and `H = stab X`, Kneser applied to `H(C1 + A)` and `H(C1 + B)` gives `a + b + h ≤ dim X + dim (H ⊓ A) + dim (H ⊓ B)`, and the two facts give `dim (H ⊓ A) + dim (H ⊓ B) + 1 ≤ h`; so `a + b ≤ dim (A + B + AB)`, and `C` is orthog

### PEqualNP/Gct/Helpers/T3LemmaP.lean
Helper for the t3 notes (F2, Lemma P), proofs only. Inside a unital subalgebra `H` of `ℂ^m` the dot product is nondegenerate, because an element orthogonal to `H` has all power sums zero. So an isotropic `N ≤ H` has `2 dim N ≤ dim H` (`iso_half`). If equality held and the quartic form vanished on `N`, then every odd power of an `x ∈ N` would lie in `N`, so all power sums of `x^2` vanish and `x = 0`; then `H = 0`, which `1 ∈ H` rules out (`lemmaP`).

### PEqualNP/Gct/Helpers/Tangent.lean
# Tangent space of a smooth polynomial hypersurface A polynomial `q` vanishing near `x` on the hypersurface `{p = 0}`, smooth at `x`, has directional derivative zero along every tangent vector of the hypersurface at `x`. The proof uses the inverse function theorem.

### PEqualNP/Gct/Helpers/TaylorOnSpace.lean
Helper module, proofs only. If a polynomial `p` vanishes on an affine subspace `y + L`, then every iterated directional derivative of `p` along directions of `L` vanishes on `y + L`, and therefore the `k`-th differential of `p` at `y`, written as a sum over index tuples of iterated partial derivatives, vanishes on `L`. Valid for any polynomial over `ℂ` in finitely many variables.

### PEqualNP/Gct/Helpers/ThreeRow.lean
# Three-row level spaces: the centred bound implies the full bound `ls3_of_centred` derives the statement of row L-gct-156 (`StmtLS3`) from the statement of row L-gct-157 (`StmtCentred`). The latter is a conjecture; this is a helper only.

### PEqualNP/Gct/Helpers/ThreeRowCore.lean
Helper module, proofs only. The three-row core: a linear space `V` of complex `3 × q` matrices containing the all ones matrix `J`, with a functional `lam` satisfying `lam J = 1` and `∑_j x_{0j} x_{1j} x_{2j} = q · lam(x)^3` on `V`, has dimension at most `q`. Proof: pass to `W = V ⊓ ker lam` and induct on the number of columns. A proper nonempty column set `U` gives, by restriction to the other columns, a smaller instance; so the part of `W` vanishing on `U` is small (a strict surplus condition). The transversal theorem for independent sets, in the abstract form `transversal` below (an antitone

### PEqualNP/Gct/Helpers/ThreeRowRado.lean
# Three-row level bound from Rado's theorem `centred_of_rado` derives the statement of row L-gct-157 (`ThreeRow.StmtCentred`) from Rado's theorem for linear independence (`RadoStmt`, the statement of row L-gct-171), taken as a hypothesis. Conjecture until checked. Encoding. Columns are a fixed finite type `κ`; a support `C : Finset κ` stands for the column set, so passing to the complement of a column set `U` keeps the type and shrinks the support to `C \ U`. The level space is replaced by its centred part `V` (the kernel of the functional), and the condition `N(x + c J) = q c^3` by the vanish

### PEqualNP/Gct/Helpers/TransSection.lean
# A smooth linear section from a transversal subspace Let `G` be a form of degree `r` in `N` variables and `L` a linear map from `d` variables such that the full gradient of `G` vanishes on the image of `L` only at `L 0`. Then for some linear map `M` the form `G ∘ M` in `d` variables is smooth. The proof works with the map `F (y, M) = M^T g (M y)`, the gradient of `G ∘ M` at `y`, where `g` is the gradient of `G`. No charts are used. * The parameters `M` with `g (M y) ≠ 0` for all `y ≠ 0` contain a neighbourhood of `L` (compactness of the unit sphere). * At a zero `(y, M)` of `F` with `y ≠ 0` a

### PEqualNP/Gct/Helpers/WeakFermat.lean
Helper for L-gct-063: L-gct-061 (Fermat bound) transferred to the index `Fin n × Fin n`, by the same reindexing as in `MainAssembly.bound_of_fermat`. Helper, not a recorded lemma.

### PEqualNP/Gct/Helpers/WeightedBezout.lean
Weighted Bezout from the plain degree bound, by a power substitution. Helper for L-gct-039. Give variable `j` the weight `w j`. Substituting `X j ^ (q * w j) + c` for `X j` turns a system of weighted degrees `D i` into one of plain degrees `q * D i`, and every nondegenerate zero of the old system into `∏ j, q * w j` nondegenerate zeros of the new one. The plain bound applied to the new system, with `q` growing, gives the weighted bound.

### PEqualNP/Gct/Helpers/Extension/Gradient.lean
Helpers for L-gct-083, the first-order extension bound for level spaces. With `P z = ∑ σ, ∏ i, z (σ i, i)` (the permanent) and the polarization `D a l = ∑ σ, ∑ i, l (σ i, i) * ∏ j ≠ i, a (σ j, j)`: * the finite difference `P (a + e_q) - P a` is `D a e_q` (the permanent is affine in each variable), so `∑ q, (P (a + e_q) - P a) * l q = D a l`; * if `s ↦ P (a + s l)` is constant then `D a l = 0` (it is the derivative at `0`).

### PEqualNP/Gct/Helpers/Kneser/Assembly.lean
Helper module, proofs only, for L-gct-065 (Kneser for codes over the complex numbers, after Mirandola and Zemor 2015, Theorem 3.3). The assembly: from finiteness of the set of subalgebras of `Fin n → ℂ` and the e-transform lemma (both taken as hypotheses here), the Kneser inequality `dim S + dim T ≤ dim (S * T) + dim St (S * T)` for nonzero subspaces `S`, `T`. Two stages. * `Asm.full_of`: if `S` is nonzero with full support and `T` contains a unit, some subalgebra `H` stabilizes `S * T` and has `dim S + dim T ≤ dim (S * T) + dim H`. The units `x` of `S` are sorted by the subalgebra the e-trans

### PEqualNP/Gct/Helpers/Kneser/ETransform.lean
# The e-transform lemma for coordinatewise products of subspaces (helper module, proofs only) Helper module for the Kneser-type theorem for products of subspaces of `ℂ^n` under the coordinatewise product (after Mirandola and Zemor, 2015, Lemma 3.6). No definitions of the project are introduced here: only proofs. For `S T : Submodule ℂ (Fin n → ℂ)` and an invertible `e ∈ T` the transform is `S(e) = S ⊓ e⁻¹ T` and `T(e) = T ⊔ e S`. We write `e⁻¹ T` as the preimage of `T` under multiplication by `e`, so no inverse appears in the induction. * `ETr.core`: the normalized statement (`1 ∈ S`, `1 ∈ T`)

### PEqualNP/Gct/Helpers/Kneser/SubalgFinite.lean
# Helper module: finitely many subalgebras of a finite product of fields Helper module, proofs only. It serves the Kneser-type theorem for coordinatewise products of subspaces of `ℂ^n` (Mirandola and Zemor 2015, Theorem 3.3). The algebra is `ι → K` with pointwise multiplication, `ι` finite and `K` a field. A unital subalgebra `A` contains, for every `x ∈ A` and every scalar `c`, the indicator of the level set `{j | x j = c}`: it is the Lagrange product `∏ μ ≠ c, (c - μ)⁻¹ • (x - μ)` over the values `μ` of `x`. Every `x ∈ A` is the combination `∑ c, c • indicator {j | x j = c}` over its values,

### PEqualNP/Gct/Helpers/LS4/GlueRow.lean
Helper for L-gct-091 (LS(4) <= 5). `no_glue_oneRow` for an arbitrary row `r` and an arbitrary pair of distinct columns `c0, c1`: reduced to columns `0, 1` by the column symmetry of `Symmetry.lean`.

### PEqualNP/Gct/Helpers/LS4/GlueTwo.lean
Helper for L-gct-091 (LS(4) <= 5). `no_glue_twoCol_twoRow` for arbitrary distinct columns `c0, c1`, arbitrary distinct rows `r0, r1`, and arbitrary skew `4 x 4` matrices `K, K2` with zero row sums, reduced to rows and columns `0, 1` by the symmetry of `Symmetry.lean` (the matrices are conjugated by the permutations, which keeps them skew with zero row sums).

### PEqualNP/Gct/Helpers/LS4/OddPart.lean
Helper for L-gct-091 (LS(4) <= 5), the `r <= 1` gluing step. `twoCol y z` is the `4 x 4` matrix with columns `y, z, 0, 0`; `oneRow r w` has row `r` equal to `w` and is zero elsewhere. When `y, z, w` have sum zero (so `twoCol y z` has zero column sums and `oneRow r w` zero row sums), the part of `perm (J + A + R)` odd in `A = twoCol y z` is `2 (w 0 * y r + w 1 * z r)`: `perm (J + A + R) - perm (J - A + R) = 4 (w 0 * y r + w 1 * z r)`. Consequence: a level space (`perm (J + t) = 24` on it) containing such `A` and `R` has `w 0 * y r + w 1 * z r = 0`, so a one- or two-column level space whose firs

### PEqualNP/Gct/Helpers/LS4/PermFour.lean
Helper for L-gct-091 (LS(4) <= 5). The `4 x 4` permanent written out as its 24 terms, in the convention of `Helpers/Extension/Gradient.lean`: `z (σ i, i)`, first coordinate the row.

### PEqualNP/Gct/Helpers/LS4/Symmetry.lean
Helper for L-gct-091 (LS(4) <= 5). The permanent is invariant under permuting rows and columns and under transposition, for every `n`. Hence the linear map `t ↦ t ∘ e` induced by `e = σ × τ` (or by the swap of coordinates) sends a level space (`perm (J + t) = n!` on it) to a level space of the same finrank.

### PEqualNP/Gct/Helpers/LS4/TwoTwo.lean
Helper for L-gct-091 (LS(4) <= 5), the `r <= 1` gluing step for a two-column and a two-row space. `twoRow w v` has rows `w, v, 0, 0`. With `A = twoCol y z`, `R = twoRow w v` and all of `y, z, w, v` of sum zero, the four-sign combination of `perm (J ± A ± R)` is `8 (w 0 * y 0 + w 1 * z 0 + v 0 * y 1 + v 1 * z 1)` (the polar of the quadratic part at `J`; cubic terms cancel since `R` has two rows). A level space containing `A` and `R` makes that form vanish. For the skew two-column spaces `{twoCol y (K y)}` (`K = Kf a b e`, the general skew `4 x 4` matrix with zero row sums) and the transposed tw

### PEqualNP/Gct/Helpers/LS4/WcIdentity.lean
Helper for L-gct-091 (LS(4) <= 5), the `r <= 1` cases of the split by `dim (L ∩ DC)`. `W_c` is the space of `4 x 4` matrices `t` with every column sum zero (`t (i, j)`: row `i`, column `j`). On `W_c`, `perm (J + t) - 24 = -2 Σ_i e₂(row i) + 2 Σ_i e₃(row i) + perm t`, where `e₂`, `e₃` are the elementary symmetric polynomials of the four entries of a row. The hypothesis is satisfiable (`t = 0`, or any `t` with rows `u, -u, 0, 0`); without it the identity fails (sympy check, `t` the single entry `t (0, 0) = 1` gives `perm (J + t) - 24 = 6` against `0`).

### PEqualNP/Gct/Helpers/Rung/AllM.lean
# The rung for every large size The construction of L-gct-057 with a free number `a` of top rows: the permanent of every size `a + 3 r N - r` restricts to a smooth section of the block sum. Since `a` is free, every large size is reached, which gives the superquadratic bound for all large `m` (L-gct-074).

### PEqualNP/Gct/Helpers/Rung/Arith.lean
# The rung: the choice of parameters Proof of the step statement `PEqualNP.Gct.Rung.Arith`: pure arithmetic of natural numbers. A helper module; nothing here is a recorded lemma.

### PEqualNP/Gct/Helpers/Rung/AssemblyBound.lean
# The rung: from the smooth restriction to the superquadratic bound Proof of the step statement `PEqualNP.Gct.Rung.AssemblyBound`: the statements of L-gct-057, L-gct-024 and L-gct-023 together imply the statement of L-gct-056. A helper module; nothing here is a recorded lemma.

### PEqualNP/Gct/Helpers/Rung/AssemblyRestriction.lean
# The superquadratic rung: assembly of L-gct-057 from its steps Proves `AssemblyRestriction`: the step statements `RowSpaceExists`, `FewRows`, `GoodSubspace`, `BlockPerm`, `Arith` and the recorded statement of L-gct-053 together give the recorded statement of L-gct-057. Nothing here proves any of the steps.

### PEqualNP/Gct/Helpers/Rung/Avoidance.lean
# Avoidance Finitely many subspaces of dimension at most `q` of a finite dimensional complex vector space are met only in `0` by one subspace of dimension `dim V - q`. Induction on the dimension of the avoiding subspace: a vector outside the finitely many proper subspaces `W i ⊔ U` and `U` raises the dimension by one.

### PEqualNP/Gct/Helpers/Rung/BlockPerm.lean
# Helper module (proofs only): Theorem C, the block sum as a restriction of the permanent `blockPerm : BlockPerm`. The matrix is the one of `BlockPermA4` (rows `BPA.Row`, columns `BPA.Col`), transported to `Fin (a + N * (b + r) - r)` along two bijections; its permanent is computed by `BPA.pm_block`. The constant is `stab (grp) * (-1) ^ (r + 1) * stab (pad)`, a product of two positive integers (the numbers of permutations of the rows preserving the groups) and a sign.

### PEqualNP/Gct/Helpers/Rung/BlockPermA1.lean
# Helper module (proofs only): permanents with repeated rows as polynomial coefficients For a matrix with rows indexed by `ρ` and columns by `κ` we write `pm M` for the sum over all bijections `σ : κ ≃ ρ` of the products `∏ j, M (σ j) j` (the permanent when `ρ = κ`, and `0` when the two types have different cardinalities). The main result `pm_group`: if the row `i` only depends on its group `π i`, then `pm M` is the number of permutations of the rows that preserve the groups, times the coefficient, in the product over the columns `j` of the linear forms `∑ γ, W γ j * X γ`, of the monomial that

### PEqualNP/Gct/Helpers/Rung/BlockPermA2.lean
# Helper module (proofs only): coefficient extraction and the root of unity product * `coeff_sep`: in a polynomial ring in the variables `σ₀ ⊕ H`, the coefficient of a product over `h : H` of factors, each a sum of terms `(polynomial in σ₀) * X h ^ e`, is read off factor by factor. * `prod_add_root_mul`: `∏ l < r, (y + ζ ^ l * x) = y ^ r + (-1) ^ (r + 1) * x ^ r` for a primitive `r`-th root of unity `ζ` in a domain.

### PEqualNP/Gct/Helpers/Rung/BlockPermA3.lean
# Helper module (proofs only): the padding columns `coeff_pad`: for an `a × r` matrix `Y`, the coefficient of the squarefree monomial of full degree in `(∑ i, X i) ^ (a - r) * ∏ n, ∑ i, Y i n * X i` (which is the permanent of `Y` padded with `a - r` columns of ones) is a positive integer times the sum of the permanents of the `r × r` submatrices of `Y`.

### PEqualNP/Gct/Helpers/Rung/BlockPermA4.lean
# Helper module (proofs only): the block matrix and its permanent The matrix of Theorem C of the notes, with rows `Row` (the `a` top rows, `(N - 1) r` extra rows, `b` rows per block) and columns `Col` (`a - r` padding columns, `b` columns per block, `r` selector columns per block). The rows only depend on their group (`grp`: top rows are alone, the extra rows form one group, the rows of a block form one group), so `pm_group` turns the permanent into a coefficient of the product of the column forms, and the selector columns of a block multiply to `q ^ r + (-1) ^ (r + 1) * U ^ r`. `pm_block` is 

### PEqualNP/Gct/Helpers/Rung/BoundedZeros.lean
`BoundedZeros` (Fact Z) of the superquadratic rung, from `PEqualNP.Gct.Helpers.factz`.

### PEqualNP/Gct/Helpers/Rung/Chain.lean
# The rung, with one step left as a hypothesis Every step of the chain to the statement of L-gct-057 except the block-sum permanent identity (`BlockPerm`), which stays a hypothesis here.

### PEqualNP/Gct/Helpers/Rung/FewRows.lean
# Few rows, from the row system and Fact Z `fewRows : RowSystem → BoundedZeros → FewRows`. Restrict the row system to the row space: the forms `g_j = ∂_j e_r ∘ P` are homogeneous of degree `r - 1` in `l` variables, with only the common zero `0` by `RowSpaceGood`; the restricted system `f_j ∘ P` differs from them in degree below `r - 1`; the parameters of the rows are common zeros of it, so there are at most `M` of them, and so at most `M` distinct rows.

### PEqualNP/Gct/Helpers/Rung/FewRowsHolds.lean
# Few rows, unconditionally `fewRows` applied to the row system (identity I2) and to Fact Z.

### PEqualNP/Gct/Helpers/Rung/GoodSubspace.lean
# The good subspace `goodSubspace : GoodSubspace`. Singular points of the gadget with rows in a good row space have at most `M` distinct rows, so their parameters lie in finitely many subspaces (rows constant on the classes of a colouring of the rows with `M` colours) of dimension at most `M l` of the `a l`-dimensional parameter space. A subspace of dimension `(a - M) l` misses them all (`exists_matrix_avoiding`), and the product over the `N` blocks does the same for the block sum, whose gradient splits block by block.

### PEqualNP/Gct/Helpers/Rung/LemmaE.lean
# The superquadratic rung: proof of `LemmaE` Helper module, proofs only. It proves the step `LemmaE` of `Statements.lean`: a point at which all partial derivatives of the elementary symmetric polynomial `e_r` (`r ≥ 2`) vanish takes at most `r - 1` distinct coordinate values. Route. Write `esymmOn s k` for the `k`-th elementary symmetric polynomial in the variables of a finite set `s`. Then `∂ e_{k+1} / ∂ z_i = esymmOn (univ.erase i) k` (`pderiv_esymm_succ`), and `e_{k+1} = esymmOn (univ.erase i) (k+1) + z_i * esymmOn (univ.erase i) k`, which unrolls to `esymmOn (univ.erase i) k = ∑_{l ≤ k} e_{

### PEqualNP/Gct/Helpers/Rung/RootsEsymm.lean
# Elementary symmetric sums of the powers of a primitive root of unity For a primitive `r`-th root of unity `z` in a commutative domain, the `t`-th elementary symmetric sum of `z ^ 0, ..., z ^ (r - 1)` is `1` for `t = 0`, `(-1) ^ (r + 1)` for `t = r` and `0` otherwise. This is Vieta's formula read off `X ^ r - 1 = ∏ l, (X - C (z ^ l))`.

### PEqualNP/Gct/Helpers/Rung/RowSpaceExists.lean
# The superquadratic rung: a good row space exists Helper module, proofs only. It proves the step `RowSpaceExists` of `PEqualNP.Gct.Rung` from the two steps `Avoidance` and `LemmaE`, which are taken as hypotheses. The vectors of `ℂ^b` with at most `r - 1` distinct coordinate values lie in the finitely many subspaces `colourRange b (r - 1) c`, one for each colouring `c : Fin b → Fin (r - 1)`, each of dimension at most `r - 1`. `Avoidance` gives a subspace of dimension `b - (r - 1)` meeting all of them in `0`; a basis of it is the family `P`.

### PEqualNP/Gct/Helpers/Rung/RowSystem.lean
# The superquadratic rung: proof of `RowSystem` Helper module, proofs only. It proves the step `RowSystem` of `Statements.lean` (identity I2 of the notes): at a point where the gradient of the gadget vanishes, all rows are common zeros of one system of `b` polynomials whose top forms are the partials of `e_r`. Route. Write the gadget as a sum over matchings (`Bridge.lean`) and expand along a row (`Matching.lean`): `G_(s+1)(all rows, U) = G_(s+1)(rows without i, U) + ∑_{c ∈ U} x_ic G_s(rows without i, U without c)`. The polynomials `Q s U`, defined by `Q 0 U = 1`, `Q (s+1) U = G_(s+1)(all rows,

### PEqualNP/Gct/Helpers/Rung/Statements.lean
# The superquadratic rung: shared definitions and step statements STATUS: statements only. Nothing in this file is proved; every `def ... : Prop` below is a CONJECTURE until some module proves `theorem ... : <Name>` and the checker accepts the lemma that rests on it. The chain is ours (notes: `Gct/Gadget025/dim.md`, `rung-notes.md`). Target: L-gct-057 (the permanent restricts to smooth forms with `(r-1)(d-1)/m^2` unbounded) and from it L-gct-056 (border determinantal complexity of the permanent is not `O(m^2)`). The gadget is `G_r(X)`, the sum of all `r × r` subpermanents of an `a × b` matrix,

### PEqualNP/Gct/Helpers/Rung/RowSystem/Bridge.lean
# The sum of subpermanents is a matching sum Helper for `PEqualNP.Gct.Rung.RowSystem`: `sumSubperm s Z` (sum of permanents of all `s × s` submatrices) equals the sum over matchings of size `s` of the product of the entries on the edges. Nothing here is a result until the lemma that rests on it is checked.

### PEqualNP/Gct/Helpers/Rung/RowSystem/Matching.lean
# Matchings of the complete bipartite graph, for the row system of the rung Helper for `PEqualNP.Gct.Rung.RowSystem` (statement in `Rung/Statements.lean`). Nothing here is a result until the lemma that rests on it is checked. A matching is a finite set of edges `(row, column)` with distinct rows and distinct columns. `mpOn rows cols s W` is the sum over matchings of size `s` inside `rows × cols` of the product of the weights `W` of the edges. Main facts: expansion along a row (`mpOn_row_expand`) and the bijection that removes one edge (`sum_erase_bij`).

### PEqualNP/Library/L066.lean
# L-lib-066: every constant function to a fixed binary string is polynomial-time computable The machine `Machines.constList u` erases its input, then pushes the symbols of `u` (last symbol first, so that the output stack reads `u`) and halts, in `n + 1` steps on an input of length `n`.

### PEqualNP/Library/L067.lean
# L-lib-067: every oracle is in P relative to itself The oracle machine `Helpers.OracleCopy.ocM` copies its input onto the query stack, asks the oracle once and writes the answer, in `n + 3` steps on an input of length `n`.

### PEqualNP/Library/L068.lean
# L-lib-068: P^A is closed under polynomial-time many-one preimages If `f` is computable in polynomial time and `S ∈ OracleP A`, then `f ⁻¹' S ∈ OracleP A`: run the machine for `f`, then the oracle machine for `S` on its output (`Helpers/OracleCompose.lean`).

### PEqualNP/Library/L069.lean
# L-lib-069: P^A is contained in NP^A The verifier ignores the witness: on `encodePair (x, w)` it keeps the `inl` symbols, which spell `x` (`Machines/FilterMap.lean`), then runs the oracle machine deciding `S` on them (`Helpers/OracleCompose.lean`). The witness bound is `0`.

### PEqualNP/Library/L072.lean
# L-lib-072: an oracle with P^A = NP^A, by padding Baker, Gill and Solovay's Theorem 1, from an abstract enumeration `g` of the verifiers relative to any oracle together with polynomial bounds `r` on how far each verifier looks into its oracle. No universal machine is used. A code `c` stands for a triple `(i, j, k)`: the verifier `g i`, the witness bound `e j` (for a surjection `e : ℕ → Polynomial ℕ`) and a padding exponent `k`. The oracle `A` is defined by recursion on length: the padded string `pad c k x` is in `A` exactly when some witness `w` with `|w| ≤ (e j)(|x|)` has `(x, w) ∈ g i B`, w

### PEqualNP/Library/L073.lean
# L-lib-073: DTIME(t) has fan-in-two circuits of size O((t + n + 1)^3) At each input length `n` the machine runs at most `T = t n` steps, so every stack holds at most `H = n + p * T + 1` symbols (`p` the most a statement pushes). A configuration whose symbols lie in the finite set of symbols that can ever be on a stack is written as bits: one-hot label and state, and per stack and cell a bit per symbol and a height bit. One step is two layers of formulas: the window (label, state, top symbols of every stack) in `O(H)` gates, then each new bit as a fixed-size formula of the window and the local

### PEqualNP/Library/Mono5Assembly.lean
Data of `L-meta-8613`, written by notes/data/table2/statements/mono5/lean_cover.py. The pieces assembled: every monotone table of five inputs is a listed table after relabelling.

### PEqualNP/Library/Evasion/Clock.lean
# Evasion chain: the constant-factor unary scaling (T2a) and the exponential clock (CLK) * `tp_time`: the two-pass machine with the explicit bound `4 * n + 4`. * `lin_comp`: linear time composes with linear time when the intermediate output is linear. * `scalePair`: `x ↦ (x, 1^(M * |x|))` in linear time, by `M` passes of the two-pass machine on the pair encoding, each pass appending `|x|` symbols to the second component. * `t2a : StmtT2a`: `x ↦ 1^(a * |x| + b)` in linear time (project, then `b` times `true ::`). * `clk : StmtCLK`: scale by `p`, the exponential clock L083 at `k = 1`, scale by `

### PEqualNP/Library/Evasion/MBudget.lean
# M4 of note 209: a verifier run under a step budget `budget : StmtBudget`. Given a decider of `S` on pairs, the set `B` holds `(z, w)` when `z` has a `false`, and the decider, run on `(body z, w)`, reaches its accepting halt within `lead z` steps. Part 1 (pure): soundness and completeness of that definition, from the determinism of `step`. Part 2 (machine): a wrapper that strips the leading `true`s of the input onto a budget stack, then runs the decider, popping one budget symbol per simulated step, and empties every stack at the end.

### PEqualNP/Library/Evasion/MConstr.lean
# Evasion chain: affine and composed bounds are constructible, and the pad clock * `constrAff : StmtConstrAff`: the writer is `t2a C C`. * `constrComp : StmtConstrComp`: write `1^(f n)`, then run `g`'s writer on it. * `dup_time`: `x ↦ (x, x)` in the pair encoding, in `4 n + 4` steps (two-pass machine). * `clockPairLin`: `x ↦ (1^(t |x|), x)` with linear overhead: the machine of `clockPair_time` with the linear duplication in place of the polynomial one. * `padClock : StmtPadClock`: `clockPairLin`, then `sepPair_time`.

### PEqualNP/Library/Evasion/MED.lean
# Evasion chain: the inner encoding `E` and its reader `D` (piece `StmtED`) Both maps are outputs of finite-state transducers (`Machines/Transducer.lean`), so each is computed in `2 * n + 3` steps. * `E (s, y) = 1^k 0 (1 b₁) (1 b₂) ... (1 bₘ) 0 y` when `s = 1^k 0 b₁ ... bₘ`: the leading `true`s of `s` and its first `false` are copied, every later bit of `s` is preceded by the marker `true`, and the marker `false` ends `s`. At most two output symbols per input symbol and one at the end, so `|E p| ≤ 2 (|p.1| + |p.2|) + 1`. * `D (e, w)` reads `e` back as `(s, y)` and returns `(s, y ++ w)`; one ou

### PEqualNP/Library/Evasion/MGuard.lean
# Evasion chain: negating a decider and the length guard * `notTime : StmtNotTime`: negation costs no step. The same machine computes `!f` once its output alphabet equivalence is composed with `Bool.not` (the answer is the one-symbol string `encodeBool b = [b]`). * `gfirst_time`: the generic "run on the first component" machine `Gen.firstM` with an explicit time bound and a typed second component. * `lenLE_time`: the length comparison machine `LenCmp.lenM` within `2 * n + 3` steps. * `lenGuard : StmtLenGuard`: the scheme of `nf_and` (`Machines/NormalForm.lean`) with explicit linear times: dupl

### PEqualNP/Library/Evasion/MPadExp.lean
# Evasion chain: exponential padding (`StmtPadExp`) `padP s x = 1^((s-1)|x|) ++ false :: x` has length `s|x| + 1`. The unpadder `padU s y` returns the part after the first `false` when the leading run of `y` has exactly `(s-1)` times its length, and the empty string otherwise; so `|padU s y| * s ≤ |y|` and `padU s (padP s x) = x`. Both are polynomial-time, by the string combinators of `Universal/PrimsCPT.lean`. The padded language is `{y | padU s y ∈ L}`; each direction is one `comp_time`.

### PEqualNP/Library/Evasion/MRoot.lean
# Evasion chain: a constructible bound of the order `n^(u/v)` (`rootDom : StmtRootDom`) For `u = v` the bound is `g n = n`. For `u ≥ v + 1` it is `g n = 2^(u * k n) + 1` with `k n = ⌈size n / v⌉`, `size n` the bit length of `n`. The clock: 0. `x ↦ ([], x)` in the pair encoding (two-pass machine); 1. `|x|` binary increments, least significant bit first, from the empty string (bounded iteration `iterM`, each increment a finite-state transducer): the bits of `|x|`; 2. a transducer writing one mark per `v` symbols, rounded up: `1^(k n)`; 3. the exponential clock `clk`. The iteration costs `O(n * s

### PEqualNP/Library/Evasion/MTrans.lean
# Evasion chain: the two symbol-level transducers of note 209 (M5, M6) * `toPairBody : StmtToPairBody`: `s ↦ (s, [])` by the two-pass machine, and `(s, w) ↦ (body s, w)` by a two-state finite transducer. * `fixLead : StmtFixLead`: `(s, w) ↦ (s, fixLen (lead s) w)` by a hand-built machine with a unary counter stack, within `4 * n + 4` steps.

### PEqualNP/Library/Evasion/NoCollapse.lean
# The padding form of the time hierarchy, from its pieces Note 210 of the evasion route, item 3.9, with `p' := P`, `q := Q`; the scaled family of inclusions (item 3.5) is the hypothesis of `StmtNoScaledCollapse`. The pieces T5b (patch), T5d, T5e, CLK and item 3.1 are taken as hypotheses; the hierarchy is the checked L-lib-088.

### PEqualNP/Library/Evasion/Patch.lean
# T5b, the patch lemma A machine `M` deciding `L` within `K * s n + K` steps is wrapped into a machine deciding `L` within `t n` steps, with the constant `C0 = 1`. In this model one step of a machine runs a whole labelled statement until a jump or a halt, and a statement is a finite tree. The start statement of the wrapper pops up to `n0` input symbols, branching on each bit, so the prefix read so far is kept in the tree and only one symbol in transit is kept in the state. If the input ends first, the statement pushes the answer and halts: one step in all. Otherwise it pushes the `n0` bits bac

### PEqualNP/Library/Evasion/Plan.lean
# Evasion chain, conditional steps: draft definitions and the statements of the pieces The definitions are in `PEqualNP/Defs/TimeAlt.lean` (read by the red team as drafts first). Source: `routes/evasion/notes/156-builder-sketches.md` (definitions D1 to D5, steps C2, C3, C5 and the small tasks of its section 8) after `00-adversary-builder-sketches.md`. Each piece is stated as a `Prop`; each is proved in its own file of this folder.

### PEqualNP/Library/Evasion/Pure.lean
# Evasion chain: the machine-free pieces Pieces T3d, T5a, T5d, T5e and 3.1 (`dtimeoO`) of the plan module, the facts about `rootUp` used by the assembly (`rootUp_spec`, `rootUp_mono`, `rootUp_pow_le`), and three helper lemmas: `dtime_subset_dtimeo` (DTIME t inside DTIMEO t), `dtimeo_absorb` (constants absorbed by DTIMEO), `alt_congr` (Alt respects pointwise equivalence of the predicate).

### PEqualNP/Library/Evasion/RungPlan.lean
# Evasion chain: the rung, reduced to named pieces Plan module of the slowdown side. `rung_of_pieces` proves `StmtRung` from the pieces below and `StmtNoScaledCollapse`; every machine fact is a named `Prop`. Paper derivation: `notes/evasion-build/f5.md`. Exponent bookkeeping. For `L` in `DTIMEO (2^(q v^3 s m))`, pad to length `N = v^3 s m + 1` (`StmtPadExp` at scale `v^3 s`). The padded language is in `DTIMEO (2^(q N))`; `FP3` puts it in `SigmaV 3 (K 2^(p N) + K)`; the slowdown `StmtSlow3` at a constructible `g` with `g n ^ v ≤ A n^u + A` (`StmtRootDom`) gives time `y3 = g (C g (C g (C X + C) 

### PEqualNP/Library/Evasion/SpaceDraft.lean
# Space-bounded classes: draft definitions Draft, NOT under the definitions root; with the red team. The machine model is the one of `Defs/Base.lean` (Mathlib's `Turing.FinTM2`: finitely many stacks, the input on one of them). Caveat stated up front: the input sits on a work stack and is consumed by reading, so every stack counts toward the space and no machine decides in space below the input length. The classes below are therefore meaningful for bounds `s n ≥ n` only (linear space and above). Trap found by the red team's read: exact `DSPACE s` is EMPTY if `s n < n` for some `n` or if `s 0 = 

### PEqualNP/Library/Helpers/AlgCollapse.lean
# The algebrizing collapse NP^E inside P^A, from the verifier enumeration The algebrizing analogue of L-lib-072. The oracle `A` is defined by recursion on length: the padded string `pad c k x` (with `c` coding a verifier index, a witness bound and a padding exponent) is in `A` exactly when some short witness `w` has `(x, w)` accepted by the verifier relative to `extOracle codes (mlext B)`, where `B` is the part of `A` shorter than the padded string. The extension is `E := mlext A`. The two hypotheses `hext` (the multilinear extension is a multiquadratic extension) and `hcongr` (the encoded ext

### PEqualNP/Library/Helpers/AlgCollapseBase.lean
# The multilinear extension of an oracle, for the algebrizing collapse `mlext A` assigns to every finite field `GaloisField p k` and arity `m` the multilinear polynomial that equals the oracle `A` on the Boolean cube (a point `z` is the string `List.ofFn z`). Used for L-lib-077 (Aaronson and Wigderson 2009: NP^E inside P^A).

### PEqualNP/Library/Helpers/AlgCollapseFacts.lean
# Facts about the multilinear extension of an oracle `mlext A` is a multiquadratic extension of `A`, and the extension oracle built from it depends only on the short strings of `A`: oracles agreeing below length `L` give extension oracles agreeing below length `L`.

### PEqualNP/Library/Helpers/AlgDiagonal.lean
# The algebrization diagonal Helper module (proofs only, no statement may use it). From deciders `g i`, uniform in the oracle, each depending on the oracle through at most `q i (length of x)` strings, and from an injective naming of field elements, an oracle `A` and a multiquadratic extension `E` of `A` are built in stages so that no `g i` relative to `extOracle codes E` is the length test of `A` (Aaronson and Wigderson 2009, Theorem 5.3). With `L060` this gives `of_enum`. Stage `i` holds the oracle so far, its extension (zero at every length not fixed yet) and a bound `N` above every fixed le

### PEqualNP/Library/Helpers/AlgDiagonalParse.lean
# Reading extension-oracle queries, and evading them Helper module for `PEqualNP.Library.Helpers.AlgDiagonal` (proofs only). Under the hypothesis that `algEncodeNat` is prefix-free (`henc`), a query string of `extOracle` names its prime, its exponent and its arity (`hdr`), and, for an injective naming of field elements, its point (`ptOf`). From a finite set of query strings, `Yq` collects the points queried at a given arity in each field, and `evade` (from `L064`) gives one cube point `w` and, in every field, a polynomial of degree at most 2 in each variable vanishing on the queried points and

### PEqualNP/Library/Helpers/AlgEncode.lean
# The self-delimiting number encoding is prefix-free `algEncodeNat` writes each bit of a number preceded by `true` and ends with `false`. We show that an encoded number followed by any string determines both the number and the rest.

### PEqualNP/Library/Helpers/BGSDiagonal.lean
# The Baker-Gill-Solovay diagonal, as combinatorics Helper module for `L-lib-059` (proofs only, no statement may use it). Given deciders `g i`, uniform in the oracle, whose answer on `x` depends on the oracle only through at most `q i (length of x)` strings, an oracle `B` is built in stages so that no `g i B` is the language `{x | B has a string of length |x|}`. Stage `i` holds a finite set `S` of strings put in `B` so far and a length bound `N` above every length fixed so far. It picks `n` at least `N` with `q i n < 2 ^ n`, asks `g i` about the string of `n` falses relative to `S`, and puts i

### PEqualNP/Library/Helpers/BGSSeparation.lean
# The Baker-Gill-Solovay separation, assembled Helper module for `L-lib-062` (proofs only). From the enumeration statement of `L-lib-058`, the diagonal `L-lib-059` gives an oracle `B` whose length test is outside `P^B`, and `L-lib-060` puts that test inside `NP^B`.

### PEqualNP/Library/Helpers/BranchingProgramSanity.lean
Sanity statements for `PEqualNP.Defs.BranchingProgram` (local attempts, conjecture until checked).

### PEqualNP/Library/Helpers/Erasure.lean
# A machine must erase its input Helper module (proofs only, no statement may use it). One labelled statement pops a bounded number of symbols from any one stack, so after `m` steps a stack has lost at most `m * d` symbols, where `d` is the largest pop count over the finitely many labels. A halted machine holds on each stack at most its output.

### PEqualNP/Library/Helpers/ExpBound.lean
# Functions below `2 ^ (A * (n + 1) ^ D)` Helper module (proofs only, no statement may use it). The class of functions `f : ℕ → ℕ` with `f n ≤ 2 ^ (A * (n + 1) ^ D)` for some `A`, `D` is closed under sums, products, constants and polynomials, contains `2 ^ (g n ^ K)` for `g` below a monomial, and every member is below `2 ^ (n ^ j) + j` for some `j`.

### PEqualNP/Library/Helpers/ExpClockK0.lean
# The exponential clock statement fails at `k = 0` Helper module (proofs only, no statement may use it). At `k = 0` the claimed time bound `c * 2 ^ (n ^ 0) + c = 3 * c` is a constant, but a machine must erase its input, and one step pops a bounded number of symbols, so the running time grows linearly in the input length.

### PEqualNP/Library/Helpers/ExpDoubling.lean
# A machine that writes `2 ^ |x|` ones Helper module (proofs only, no statement may use it). Three stacks of bits: the input `I`, a temporary stack `B` and the output `O`. * Label `start`: push one `true` on the output. * Label `outer`: pop one symbol of the input; when the input is empty, halt. * Label `dbl`: move the output to `B`, two symbols for each one. * Label `back`: move `B` back to the output, then return to `outer`. On an input of length `m` it takes `3 * 2 ^ m + 3 * m - 1` steps.

### PEqualNP/Library/Helpers/FirstTimeGen.lean
# Running a function on the first component of a pair, with a general time bound Helper module (proofs only, no statement may use it). If `f` is computed within a monotone time `t` and its output length is at most a monotone `len` of the input length, then `(x, w) ↦ (f x, w)` is computed, on the pair encoding, within `t n + 2 n + 2 len n + 5` steps. This is `first_polyTime` with the time bound kept explicit.

### PEqualNP/Library/Helpers/NaturalVacuous.lean
# The hypothesis of the natural proofs lemma is false The hypothesis asks for a function family whose truth tables fool every small circuit of the model, where a circuit may use one MOD 2 gate of unbounded fan-in. There are `2^n` seeds and the tables are vectors of length `2^n` over the field with two elements, so some nonempty set of positions has the same parity on every table of the family. One MOD 2 gate on that set accepts all of the tables or none of them, and exactly half of all strings.

### PEqualNP/Library/Helpers/OracleCanon.lean
# Every oracle machine behaves like one from a countable family Helper module (proofs only, no statement may use it). * `CodeData a b c d`: an oracle machine with stack indices `Fin a`, labels `Fin b`, internal states `Fin c` and every alphabet `Fin d`, with an input map `Bool → Fin d` and an accepting output symbol. `Code` gathers them over all sizes; it is a countable type (`code_countable`). * `canonData M ιin o`: the translation of an oracle machine `M`, with input map `ιin` and output symbol `o`, onto such types. Only the finitely many symbols that can ever be on a stack (the pushed ones,

### PEqualNP/Library/Helpers/OracleCanonIn.lean
# Every oracle machine behaves like one from a countable family, any finite input alphabet Helper module (proofs only, no statement may use it). A copy of `OracleCanon.lean` with the input alphabet `Bool` replaced by any finite type `α` (for verifiers, `Bool ⊕ Bool`). * `CodeData α a b c d`: an oracle machine with stack indices `Fin a`, labels `Fin b`, internal states `Fin c` and every alphabet `Fin d`, with an input map `α → Fin d` and an accepting output symbol. `Code` gathers them over all sizes; it is a countable type (`code_countable`). * `canonData M ιin o`: the translation of an oracle 

### PEqualNP/Library/Helpers/OracleClock.lean
# Clocked runs of oracle machines and their locality Helper module (proofs only, no statement may use it). * `runFrom M A c n`: the configuration after `n` steps of `M.step A` from `c` (as Mathlib's `EvalsTo` iterates it). * `Accepts M A ιin o t x`: within `t` steps, the run on `x` (written with `ιin`) reaches the halting configuration with output `[o]`. * `queries M A c n`: the query strings asked during the first `n` steps; at most `n` of them, and an oracle agreeing with `A` on them gives the same run (`runFrom_congr`). * `decides_iff_accepts`: a machine deciding `L` relative to `A` within 

### PEqualNP/Library/Helpers/OracleCompose.lean
# Running a plain machine, then an oracle machine Helper module (proofs only, no statement may use it). Given a plain machine `M1`, an oracle machine `O`, a map `φ` from the output alphabet of `M1` to the input alphabet of `O.tm` and a default symbol `dd` of that alphabet, `ocomp M1 O φ dd` is the oracle machine whose underlying machine is `comp M1 O.tm φ (some dd)` of `Machines/Compose.lean`, with the query stack, query bits and labels `ask`, `yes`, `no` of `O` relabelled into the composite. The run of `M1` and the transfer never stand at the relabelled `ask`, so there the oracle step is the 

### PEqualNP/Library/Helpers/OracleCopy.lean
# An oracle machine deciding its own oracle Helper module (proofs only, no statement may use it). The oracle machine `ocM` pops each input symbol and pushes it on the query stack, so that the query stack read bottom to top is the input. It then asks the oracle and writes `true` on a yes answer, `false` on a no answer. On an input of length `n` it halts after `n + 3` steps.

### PEqualNP/Library/Helpers/OracleEmpty.lean
# The empty oracle gives the plain classes Helper module (proofs only, no statement may use it). Relative to the empty oracle, a step at label `ask` empties the query stack and goes to label `no`. A plain machine does the same in (length of the query stack) + 1 steps: `plainFin M` is `M.tm` with one more bit of internal state, where the statement of `ask` is "pop one symbol of the query stack, remember in the bit whether there was one; if so go to `ask`, else go to `no`". When the loop ends the bit is `false` again, so outside the loop the bit is always `false` and the halting configuration is

### PEqualNP/Library/Helpers/OracleLift.lean
# A machine as an oracle machine that never asks Helper module (proofs only, no statement may use it). Given a machine `tm`, `liftTM tm` has labels `Option tm.Λ`: label `some l` runs the statement of `l` with every jump relabelled by `some`, and the fresh label `none` serves as `ask`, `yes` and `no`. No run from a configuration whose label is `some` reaches `none`, so relative to any oracle the oracle machine runs exactly as `tm`, in the same number of steps, to the same halting configuration.

### PEqualNP/Library/Helpers/OracleQueryLength.lean
# Oracle queries are short Helper module (proofs only, no statement may use it). One oracle step grows a stack by at most `maxPush` symbols (the oracle step only empties the query stack), so every query asked during the first `n` steps from a configuration whose query stack has at most `B` symbols has length at most `B + maxPush * n`. Hence two oracles that agree on all strings up to that length give the same run, and on input `x` within `t` steps the bound is `|x| + maxPush * t`.

### PEqualNP/Library/Helpers/OracleTranslate.lean
# Translating a machine to other stack indices, alphabets, labels and states Helper module (proofs only, no statement may use it). Given an equivalence of stack indices `eK`, a map of labels `eΛ`, an equivalence of internal states `eσ`, a map `π` of all stack symbols into one alphabet `G`, and partial inverses `ι k : G → Option (Γ k)` of `π` on a set `T` of symbols, `tr` rewrites a statement over the new types. As long as every symbol on the stacks lies in `T` and every symbol the statement pushes lies in `T`, the translated statement does exactly what the original does, read through `mapC` (`

### PEqualNP/Library/Helpers/OracleVerifier.lean
# An oracle verifier for "some string of the same length is in the oracle" Helper module (proofs only, no statement may use it). The oracle machine `ovM` reads an encoded pair `x.map inl ++ w.map inr` from its input stack. For each `inl` it pushes a marker on a counter stack; for each `inr b` it pushes `b` on the query stack and pops a marker (remembering a mismatch when there is none). Leftover markers are then popped, also recording a mismatch. It asks the oracle about the query stack, which holds `w` bottom to top, and writes `true` iff the answer is yes and there was no mismatch.

### PEqualNP/Library/Helpers/OutputLength.lean
# The output of a polynomial-time function is polynomially long Helper module (proofs only, no statement may use it). A stack grows by a bounded number of symbols per step, so the output of a polynomial-time function on strings is at most a monomial in the input length. Applied to the binary encoding of CNF formulas: a formula naming the variable `2 ^ n` has a short code, so no polynomial-time function can output an assignment as a list indexed by variable number.

### PEqualNP/Library/Helpers/PaddedOracle.lean
# Padded oracles Helper module (proofs only, no statement may use it). Ingredients for the padded-oracle proof of Baker, Gill and Solovay's Theorem 1 (an oracle `A` with `P^A = NP^A`): * `exists_fix`: a set of strings defined by recursion on length, where membership of `s` may depend on the members shorter than `s`. * `pad a k x`: `a` ones, a zero, `(|x| + 2)^k` ones, then `x`; it is injective in `a` and, for fixed `a` and `k`, in `x`, and computable in polynomial time for fixed `a` and `k`. * `exists_pad_exp`: the padding exponent can be made to dominate any polynomial. * `exists_surj_poly`: 

### PEqualNP/Library/Helpers/PadMap.lean
# Linear-time transducers with an explicit time bound, and two small rewrites Helper module (proofs only, no statement may use it). * `fst2_time`: a function produced by a finite-state transducer (at most two output symbols per input symbol, at most one at the end) is computable within `2 * n + 3` steps. This is `fst2_polyTime` with the time bound kept explicit. * `sepPair_time`: the pair `(a, x)`, in the pair encoding, goes to `a ++ false :: x`. * `consTrue_time`: `y` goes to `true :: y`.

### PEqualNP/Library/Helpers/PadTest.lean
# A polynomial-time test on an exponentially padded pair Helper module (proofs only, no statement may use it). For polynomial-time `u`, `v` and a polynomial-time test `h` on pairs, `z ↦ h (1 ^ (2 ^ (|u z| ^ k) + k) 0 (u z), v z)` runs within `2 ^ (n ^ j) + j` steps for some `j`. The machine computes the pair `(u z, v z)`, pads the first component (L-lib-094 for `k ≥ 1`, three transducers for `k = 0`), then runs `h`.

### PEqualNP/Library/Helpers/PeelableSanity.lean
Scratch for the root module `Defs/Peelable.lean`: the first API lemmas, the bridge to the helper notions of the full-basis bound (`GoodLeaf`, `Run`, `delV`, `Hered`, `Dich`), the bound itself on every peelable graph, and the sanity examples of the concept.

### PEqualNP/Library/Helpers/PolyBelowExp.lean
# A polynomial is below `2 ^ (n ^ k)` up to constants, for `k ≥ 1` Helper module (proofs only, no statement may use it).

### PEqualNP/Library/Helpers/PolyExp.lean
# Helper module (proofs only): polynomial bounds below an exponential This is a helper module: it contains only auxiliary lemmas used in proofs of library lemmas, and no definitions. * `polynomial_le_pow_add`: every polynomial with natural coefficients is below `n ^ k + k` for some `k`. * `polynomial_le_two_pow_pow_add`: hence below `2 ^ (n ^ k) + k` for some `k`.

### PEqualNP/Library/Helpers/PromiseCol.lean
# Column replay on the one-left-one-right promise (seat-gct-2) `Represents A C` asks the circuit only at the `n * m` inputs `oneEach u v`. This helper replays a circuit on exactly those rows, one bit per row: row `u * m + v` is the input with left vertex `u` and right vertex `v` on. Every wire becomes one number of `n * m` bits, and a gate is one big-number operation (the gate fold `ReplayCol.gateCol` with the mask of `2 ^ N` rows, `n * m ≤ 2 ^ N`). The input columns and the target column have closed forms, built Horner style, so no column is built by evaluating a function row by row: * `lcol 

### PEqualNP/Library/Helpers/PromiseColTree.lean
# Promise column replay with the wires in a balanced tree (seat-gct-2) `PromiseCol.pcols` keeps the wire columns in a list: each gate appends and reads by index, so its cost grows like the square of the number of gates (255 gates in 5.4 s, 2047 gates past five minutes, locally). Here the columns live in a complete binary tree of depth `D` (`2 ^ D` leaves, one a wire), read and written along one path, so a gate costs `D` steps and a big-number operation. `tcols_eq_pcols` says the tree gives the same column as the list for every wire, when the circuit has at most `2 ^ D` wires; `represents_of_tc

### PEqualNP/Library/Helpers/QueryEvasion.lean
# Query evasion on the Boolean cube Helper module for `PEqualNP.Library.L063` (Lemma 4.3 of Aaronson and Wigderson 2009, "Algebrization"). For a finite set `Y` of points of `F ^ n`, all but at most `|Y|` points `w` of the Boolean cube admit a polynomial of individual degree at most two that vanishes on `Y` and restricts on the cube to the indicator of `w`.

### PEqualNP/Library/Helpers/QueryEvasionUnion.lean
# Query evasion across finitely many fields Union bound step: from the single-field query evasion lemma (assumed as a hypothesis), a Boolean point `w` that is good for every field simultaneously exists as soon as the total number of queried points is below `2 ^ n`.

### PEqualNP/Library/Helpers/Replay.lean
# Replaying a circuit on every input, as one Boolean Helper for FIND steps (an existential row whose proof is the found object and an evaluation). `allInputs n t` runs a Boolean test on all `2 ^ n` inputs; `replayAll n C f` runs the circuit `C` on all `2 ^ n` inputs and compares with `f`; it is a `Bool`, so a proof that `C` computes `f` is one `decide` on `replayAll n C f = true`, followed by `replayAll_sound`. The inputs are enumerated by a recursion on the number of bits (depth `n`, not `2 ^ n`), input `k` being the bits of the number `k`, least significant first. `fanInTwoB` and `monotone2B

### PEqualNP/Library/Helpers/ReplayBP.lean
# Replaying a branching program on every input, as one Boolean Helper for FIND steps on `PEqualNP.BranchingProgram.HasBPSize`: `forwardB` and `readsBelowB` are Boolean forms of `Program.Forward` and `Program.ReadsBelow`, and `hasBPSize_of_replay` turns one Boolean (both checks, the size bound, and agreement on all `2 ^ n` inputs by `allInputs`) into the size statement, so a proof is the program and one `decide +kernel`.

### PEqualNP/Library/Helpers/ReplayCol.lean
# Replaying a circuit on every input at once, by bit columns The same verdict as `replayAll`, computed the fast way for the kernel: every wire carries one number whose binary digit `k` is the wire's value on input `k` (the input whose bit `i` is digit `i` of `k`). An AND gate is one `&&&` of numbers, an OR gate one `|||`, a NOT gate one `^^^` with the all-ones number; the function `f` is tabulated once, by a recursion of depth `n`. So the kernel does a few big-number operations per gate, and `2 ^ n` evaluations of `f` only. `colReplay n C f = true` says: every gate of `C` is AND, OR or NOT (an

### PEqualNP/Library/Helpers/ReplayColExpr.lean
# One output wire against an explicit column expression (seat-gct-2) A cheaper certificate than `ReplayCol.colReplay` when the target is given as a formula over input bits. Instead of `table n f`, which evaluates `f` on all `2 ^ n` inputs, the target column is written as an expression `E` over the input columns `inCol n i` (with `&&&`, `|||`, `^^^` and `mask n`). The fact that `E`'s bits are `f` is shown once, symbolically, by `Nat.testBit_and`, `Nat.testBit_or` and `inCol_bit`, with no enumeration. Then each output wire is ONE comparison of two `2 ^ n`-bit numbers, decided by `decide +kernel`

### PEqualNP/Library/Helpers/RRAssembly.lean
# Assembly of the Razborov-Rudich argument From a circuit simulation of polynomial-time languages on truth-table prefixes (`hA`) and small circuits for the seeded function tables of a polynomial-time language (`hB`), a pseudorandom function family rules out natural properties that are large, in P, and useful against every polynomial (Razborov-Rudich 1997, Theorem 4.1).

### PEqualNP/Library/Helpers/RRDistinguisher.lean
# A circuit reading a prefix of a longer input From the circuit simulation, every language in P is decided on the first `2^m` bits of an input of any length `N >= 2^m` by a circuit of size polynomial in `2^m`.

### PEqualNP/Library/Helpers/RRFanInTwo.lean
# Razborov-Rudich links with fan-in-two distinguishers The prefix-reading circuit built from the circuit simulation keeps the fan-in-two AND, OR and NOT gates of the simulating circuit, so the distinguisher in the assembly may be required to have fan-in two.

### PEqualNP/Library/Helpers/RRSeeded.lean
# Seeded restrictions of polynomial-time languages have small circuits Helper for the Razborov-Rudich barrier. From the circuit of a language at input length `2 n`, the bits of a seed `s` of length `n` are hardwired, the next `m` inputs are kept and the rest are fixed to `false`. Two gates make the constants.

### PEqualNP/Library/Helpers/StmtCountable.lean
# Statements over finite types form a countable type Helper module (proofs only, no statement may use it). A statement is written in prefix (Polish) form as a list of labels, each label being one constructor with its non-recursive data. The labels form a finite type when the stack indices, the alphabets, the labels and the internal states are finite, and the prefix form is injective, so the statements are countable.

### PEqualNP/Library/Helpers/TableauEnc.lean
# Configurations of a stack machine as bit vectors Helper module (proofs only, no statement may use it). A configuration whose symbols lie in a finite set `T` and whose stacks hold at most `H` symbols is written as bits (`enc`): one bit per label and per internal state (one-hot), and for each stack and each of `H` cells (counted from the bottom) one bit per symbol of `T`, plus a bit saying whether the cell is below the height. `wenc` writes the label, the state and the top `d` symbols of each stack (the window). `locenc` adds, for one cell, its old content and the height of its stack relative 

### PEqualNP/Library/Helpers/TableauExpr.lean
# Layered circuits from formulas Helper module (proofs only, no statement may use it). * `Ex α`: formulas over variables `α` with constants, NOT, binary AND and OR; `Ex.eval`, `Ex.size` (number of nodes), `Ex.bind` (substitution). * `Sim F s`: a fan-in-two AND/OR/NOT gate list of at most `s` gates that, appended to any wire list whose wires `w a` carry `ρ a`, makes wires `w' b` carry `F ρ b`. The gate list depends only on the length of the wire list and on `w`, not on the values. * `sim_comp`, `sim_iter`, `sim_layer`: composition, iteration and one layer of formulas. * `exists_ex`: every funct

### PEqualNP/Library/Helpers/TableauFinal.lean
# DTIME(t) has circuits of size O((t + n + 1)^3) Helper module (proofs only, no statement may use it). `dtime_size`: the machine is simulated by `t n` layers of the step circuit of `TableauStep`, on configurations of height at most `H = n + p * t n + 1`, from the bits of the initial configuration; the answer is the bottom cell of the output stack. The symbols are restricted to the finitely many that can ever be on a stack (`pushSet`, the input symbols and the accepting output symbol). The size is `O(t n * H)`, below `c * (t n + n + 1) ^ 3`.

### PEqualNP/Library/Helpers/TableauMachine.lean
# One step of a stack machine only looks at the tops of the stacks Helper module (proofs only, no statement may use it). * `pops q`: the largest number of pops and peeks along one run of the statement `q`. * `stepAux_split`: running `q` on stacks `P k ++ R k` is running it on `P` and putting `R` back underneath, as long as each `P k` holds at least `pops q` symbols or `R k` is empty. * `good_stepAux`: a statement that only pushes symbols of `T` keeps every stack inside `T`. * `stepT`: the step function made total (a halted configuration stays put), and `iterate_stepT`: a run that halts within 

### PEqualNP/Library/Helpers/TableauRun.lean
# A whole run of a stack machine as a layered circuit Helper module (proofs only, no statement may use it). * `sim_init`: the bits of the initial configuration on input bits `ρ`, a constant number of gates per bit. * `run_bits`: for `n + p * tt ≤ H`, a `Sim` from the `n` input bits to the bits of the configuration after `tt` total steps, of size linear in `H` per step.

### PEqualNP/Library/Helpers/TableauStep.lean
# One step of a stack machine as a layered circuit Helper module (proofs only, no statement may use it). * Layer A (`eA`) computes the window bits from the configuration bits: the top symbols of each stack, picked out with the height bits, `O(H)` gates per window bit. * Layer B (`exists_eB`) computes each new configuration bit from the window and the local bits of its cell, with a constant number of gates per bit. * `sim_step`: the composite is a `Sim` of size linear in `H` computing `stepT` on the bits of every configuration with symbols in `T` and stacks of height at most `H`. * `sim_init`: 

### PEqualNP/Library/Helpers/TreeComplete.lean
# Completeness of tree-like Res(lin) over the integers Every unsatisfiable set of clauses over a finite variable type has a tree-like Res(lin) refutation: branch on the variables one by one, refute each total assignment by the axiom of a clause it falsifies, and merge two branches on `v` by subtracting `v = 0` from `v = 1`.

### PEqualNP/Library/Ladner/Core.lean
# The delayed diagonal language works, given the properties of its stage function Helper module (proofs only, no statement may use it). The pure-mathematics part of the proof of the theorem of Ladner (1975), in its padding form: from the stated properties of the stage function and of the enumeration of deciders, the language `LL cA q` is in NP, outside P and not NP-hard when P differs from NP.

### PEqualNP/Library/Ladner/Defs.lean
# String functions for the delayed diagonal language Helper module (proofs only, no statement may use it). Everything here is a total function on bit strings, built from the primitives of the interpreter toolbox, so that polynomial-time computability comes from combinators. The construction takes a code string `cA` and a polynomial `q` (a verifier for an NP-complete language, as given by `np_code`). The language `Acq cA q` is the verifier language. The delayed diagonal language is `LL cA q = {y | psi y ∈ Acq cA q ∧ (|psi y| + 2) ^ stage (|psi y|) ≤ |y|}`, where `psi y` is the first component o

### PEqualNP/Library/Ladner/Machine.lean
# The machine part of the delayed diagonalization Helper module (proofs only, no statement may use it). The history step is polynomial-time computable, by combinators only; hence the padding condition is in P. Every enumerated decider is in P, every language in P is one of them (by the compiler), short members of the verifier language are found by a bounded exhaustive search, and some verifier language is NP-complete.

### PEqualNP/Library/Ladner/Plan.lean
# Plan for the delayed diagonalization (Ladner 1975) Helper module: the design and the chain of statements, as propositions that elaborate. Nothing is proved here. ## Route The padding form of the theorem (the textbook proof by padding an NP-complete language with a slowly growing exponent) and not the classical form that blows holes in SAT. Reason: the interpreter `V` of the toolbox only tests one answer bit, so polynomial-time deciders can be enumerated as codes, but reductions (string outputs) cannot without new machinery. In the padding form only deciders are enumerated; NP-hardness is ref

### PEqualNP/Library/Ladner/Spec.lean
# The string functions of the delayed diagonal against their meaning Helper module (proofs only, no statement may use it). No machines here: the capped power has the stated length, the history has the prefix property, and the witness bit of the history of length `n` is `true` exactly when the three budget conditions hold and the decider number `stage n` differs from the language on the candidate string. From this: the stage moves by the witness bit, the witness bit is sound, and a wrong decider is caught at arbitrarily late steps.

### PEqualNP/Library/LRAT/Checker.lean
## The clause store: a binary trie keyed by clause id

### PEqualNP/Library/LRAT/Cube.lean
# Cube and conquer for the AND/OR lower rows 1. The library's definitions are the root's (`PEqualNP.Defs.LratEncoding`): each is proved equal by `rfl` (`lib_*_eq`), so a shard stated on the root names is the library's statement. 2. Covering (`enc2_cover`): an assignment satisfying `enc2 n s g rows` (with `s > 0`) satisfies `enc2Cube n s k` for some `k < enc2CubeCount n s`: the cube is read off the at-least-one clauses of `enc2` for the first source (`fSrcAlo`) and the operation (`fOp`) of gate `s - 1`. 3. Combination (`lower_of_cubes`): if every piece `enc2 n s (rowFun n f) rows ++ enc2Cube n 

### PEqualNP/Library/LRAT/Floor301Cert.lean
# No circuit with NOT gates of at most 5 gates represents the 4 by 4 graph with mask 301 The certificate of L-meta-19337 (seat-gct-2), last part. The formula handed to the checker is `enc2 (4 + 4) 5 (Promise.gMask 4 4 301) (Promise.repRows 4 4)` itself (LinkN); the certificate is a CaDiCaL LRAT refutation, trimmed (4038 steps, 82755 hints), packed by notes/data/lrat-link/genrow.py --not, its words split over Floor301CertA, Floor301CertB and this file.

### PEqualNP/Library/LRAT/Floor301CertA.lean
# Certificate data, part A Part of the certificate of L-meta-19337 (seat-gct-2): a CaDiCaL LRAT refutation of `LinkN.enc2 (4 + 4) 5 (Promise.gMask 4 4 301) (Promise.repRows 4 4)`, trimmed (4038 steps, 82755 hints), packed by notes/data/lrat-link/genrow.py --not. Plain data: lists of numbers.

### PEqualNP/Library/LRAT/Floor301CertB.lean
# Certificate data, part B Part of the certificate of L-meta-19337 (seat-gct-2): a CaDiCaL LRAT refutation of `LinkN.enc2 (4 + 4) 5 (Promise.gMask 4 4 301) (Promise.repRows 4 4)`, trimmed (4038 steps, 82755 hints), packed by notes/data/lrat-link/genrow.py --not. Plain data: lists of numbers.

### PEqualNP/Library/LRAT/Link.lean
# From a monotone circuit to a satisfying assignment of a formula `enc n s g rows` is a formula (literals in the form of `PEqualNP.Library.LRAT.Checker`). The main theorem `link`: if some circuit of AND and OR gates of fan-in at most two (`Monotone2`) with at most `s` gates computes `f` on `n` inputs, then `enc n s (rowFun n f) rows` is satisfiable, for every list `rows` of rows below `2 ^ n`. So a certificate of unsatisfiability accepted by the kernel-replayed checker gives the lower bound `s + 1 ≤ C.size` (`lower_of_unsat`). The road: 1. A circuit with at most `s` gates gives an abstract mod

### PEqualNP/Library/LRAT/Link2.lean
# The link with a lexicographic order of adjacent independent gates `enc2 n s g rows = enc n s g rows ++ fLex n s`. The new family `fLex` says: if gate `j` is not padding and gate `j + 1` reads neither of its sources from wire `n + j`, then the triple `(first source, second source, operation)` of gate `j` is lexicographically below that of gate `j + 1` (with both operations AND or OR, the last case is AND before OR). Justification (`exists_nf2`): among valid models take one of least `meas2`, where `meas2 = B ^ s * muf (ind) + word`, `word` the base-`B` word of the gate keys `key j = s1 j * 3 (

### PEqualNP/Library/LRAT/LinkN.lean
# From a circuit with NOT gates to a satisfying assignment of a formula The NOT version of `PEqualNP.Library.LRAT.Link`: circuits of AND, OR and NOT gates of fan-in at most two (`FanInTwo`). Operation 3 is NOT; a NOT gate has its two sources equal (the wire it reads), so moving a gate to the front and swapping sources act on it as on the other gates. The normal form allows equal sources exactly at NOT gates, and no NOT gate reads a NOT gate.

### PEqualNP/Library/LRAT/LinkN2.lean
# Lexicographic order of the gates, with NOT gates The NOT version of `PEqualNP.Library.LRAT.Link2`, over `LinkN`: the triple `(s1, s2, op)` of a gate is below that of the next gate, unless the next gate reads it or the gate is padding. `lower_of_unsat2` is for circuits of AND, OR and NOT gates of fan-in at most two, and `size_of_unsat2` states it for `HasCircuitSize`.

### PEqualNP/Library/LRAT/Promise.lean
# Lower bounds from an unsatisfiable encoding, agreement on the listed rows only `lower_of_unsat2` asks the circuit to be right on every input. Here it only has to be right on the rows listed, which is what representing a graph (`Represents`) and free negated inputs (`HasLitSize`) need. The encoding has AND and OR gates (and constants) only, no NOT gate.

### PEqualNP/Library/LRAT/PromiseCube.lean
# The representing lower bound from unsatisfiable cubes `lower_of_cubes` for circuits that represent a bipartite graph. The encoding and the cubes are the root's (`PEqualNP.Defs.LratEncoding`); `g` and the rows may be given as `gMask n m M` and `repRows n m` or by any terms that unfold to them.

### PEqualNP/Library/LRAT/PromiseGen.lean
# The representing lower bound at every `n` by `m` `rep_lower` is `rep_lower44` for `n` left and `m` right vertices; `rep_lower_mask` takes the graph as a number whose bit `m * u + v` says whether left `u` and right `v` are joined.

### PEqualNP/Library/LRAT/PromiseN.lean
# Refusal certificates for circuits with NOT gates, agreement on the listed rows only `LinkN2.lower_of_unsat2` asks a circuit of AND, OR and NOT gates (`FanInTwo`) to be right on every input. Here it only has to be right on the rows listed, which is what representing a graph (`Represents`) by a circuit with NOT gates needs. This is `Promise.promise_lower` and `Promise.rep_lower_mask` with the NOT encoding `LinkN.enc2` in place of the AND/OR one: an unsatisfiable `LinkN.enc2` formula (an LRAT refutation) says that no circuit with NOT gates of at most `s` gates represents the graph.

### PEqualNP/Library/LRAT/PromiseNSplit.lean
# Splitting the NOT-gate refusal formula into pieces A refutation of `LinkN.enc2` can be too long for one file. Every satisfying assignment of the formula picks an operation for the last gate (one of 4) and a first source for it (one of `n + s`), since both at-least-one clauses are clauses of the formula. So the formula is unsatisfiable as soon as each of the `4 * (n + s)` pieces, the formula with those two choices added as unit clauses, is: `repN_lower_mask_pieces` turns one certificate per piece into the floor.

### PEqualNP/Library/Machines/AllTrue.lean
# A machine that decides whether every bit of a pair of strings is true Helper module (proofs only, no statement may use it). Two stacks: the input (tagged bits) and the output (one bit). The single labelled statement pops one input symbol and ANDs its bit into the internal state; when the input is empty it pushes the accumulated bit onto the output, resets the internal state and halts. On an input of length `n` it halts after `n + 1` steps.

### PEqualNP/Library/Machines/Clock.lean
# A polynomial clock Helper module (proofs only, no statement may use it). For every polynomial `p` with natural coefficients, the function sending a string `x` to `p (|x|)` copies of `true` is computable in polynomial time, provided every constant function on strings is. The proof builds powers by repeated multiplication of lengths, monomials by one more multiplication with a constant string, and sums by concatenation.

### PEqualNP/Library/Machines/Compose.lean
# Running one machine after another Helper module (proofs only, no statement may use it). Given machines `M1` and `M2` and a map `φ` from the output alphabet of `M1` to the input alphabet of `M2`, `comp M1 M2 φ d` keeps the stacks of both machines side by side, plus one temporary stack. It runs `M1`; where `M1` would halt it moves the output stack of `M1` onto the temporary stack (which reverses it) and from there onto the input stack of `M2` (which restores the order), translating each symbol by `φ`; then it runs `M2`. A push needs a total function from the internal state to the symbol pushed

### PEqualNP/Library/Machines/ComposeRun.lean
# The composite machine computes the composition in polynomial time Helper module (proofs only, no statement may use it). The run of `comp M1 M2 φ d` is the run of `M1`, then the two transfer loops, then the run of `M2`. The output of `M1` is no longer than the input plus `maxPush M1` per step, which keeps the whole run polynomial.

### PEqualNP/Library/Machines/ComposeTime.lean
# Composition with general time bounds Helper module (proofs only, no statement may use it). The composite machine `comp M1 M2 φ d` runs the first machine, moves its output across, then runs the second machine. Here the run length is packaged with arbitrary time functions instead of polynomials: the first function runs in time `t₁`, its encoded output has length at most `len n`, and the second runs in a monotone time `t₂`.

### PEqualNP/Library/Machines/Const.lean
# A machine that erases its input and answers a fixed bit Helper module (proofs only, no statement may use it). One stack of bits, used for both input and output. The single labelled statement pops one symbol; if there was one it loops, otherwise it pushes the answer and halts. On an input of length `n` it halts after `n + 1` steps.

### PEqualNP/Library/Machines/ConstList.lean
# A machine that erases its input and writes a fixed string Helper module (proofs only, no statement may use it). One stack of bits, used for both input and output. The single labelled statement pops one symbol; if there was one it loops, otherwise it pushes the whole fixed string (last symbol first) and halts. On an input of length `n` it halts after `n + 1` steps.

### PEqualNP/Library/Machines/ExpPad.lean
# A machine that pads its input exponentially Helper module (proofs only, no statement may use it). Given a string `x` of length `n` on its input stack, the machine writes `2 ^ n` copies of `true`, then one `false`, then `x` itself on its output stack. It has five stacks: the input `I`, a saved copy `S` of the input (reversed), two unary counters `A` and `B`, and the output `O`. * Label `start`: push one mark on `A`. * Label `outer`: pop one symbol of the input and save it on `S`; when the input is empty go to `unsave`. * Label `dbl`: move `A` to `B`, writing two marks on `B` per mark of `A`. 

### PEqualNP/Library/Machines/FilterMap.lean
# A machine that maps and filters its input symbol by symbol Helper module (proofs only, no statement may use it). For `φ : Γ₀ → Option Γ₁` the machine `fm φ d` turns the input `l` into `l.filterMap φ`. It moves the input onto a temporary stack (which reverses it), then moves the temporary stack to the output, writing `φ x` for each symbol `x` when it is defined. It takes `2 * length + 2` steps. Used for: negating an answer bit, and the first component of a pair. A push needs a total function from the internal state to the symbol pushed, so the machine takes a default output symbol `d` that is

### PEqualNP/Library/Machines/First.lean
# Running a machine on the first component of a pair Helper module (proofs only, no statement may use it). For a machine `M` computing `f` on binary strings, `firstM M e₀ e₁` computes `(x, w) ↦ (f x, w)` on the pair encoding. It has the stacks of `M` and four more: the input `I`, a store `W` for the second component, a temporary stack `T` and the output `O`. 1. `l1`: empty `I`; first components go to `T`, second components to `W` (both reversed). 2. `l2`: move `T` to the input stack of `M` (order restored). 3. run `M`, whose statements never touch the four extra stacks. 4. `l3`: move `W` to `O

### PEqualNP/Library/Machines/FirstG.lean
# Running a machine on the first component of a pair, any alphabets Helper module (proofs only, no statement may use it). A pair of a list over `A` and a list over `C` is written over `A ⊕ C`: the first list tagged `Sum.inl`, then the second tagged `Sum.inr`. For a machine `M` computing `f` from strings over `A` to strings over `B`, `firstM M e₀ e₁` computes `(a, w) ↦ (f a, w)`. It has the stacks of `M` and five more: the input `I`, a store `W` for the second component, temporary stacks `TA` and `TB`, and the output `O`. 1. `l1`: empty `I`; first components go to `TA`, second components to `W`

### PEqualNP/Library/Machines/FirstGRun.lean
# The run of the first-component machine over any alphabets Helper module (proofs only, no statement may use it). Five loops and the run of `M` in between, then the time bound: the output of `M` is at most the input plus `maxPush M` per step. The result is that running a polynomial-time function on the first component of a pair is polynomial time, for any encodings of the first component.

### PEqualNP/Library/Machines/FirstPoly.lean
# Running a polynomial-time function on the first component of a pair is polynomial time Helper module (proofs only, no statement may use it).

### PEqualNP/Library/Machines/FirstRun.lean
# The run of the first-component machine Helper module (proofs only, no statement may use it). Five loops and the run of `M` in between, then the time bound: the output of `M` is at most the input plus `maxPush M` per step.

### PEqualNP/Library/Machines/FirstTime.lean
# Pairing an input with the output of a clock, with a general time bound Helper module (proofs only, no statement may use it). If the clock `x ↦ 1 ^ t |x|` is computed within `c * t n + c` steps, then `x ↦ (1 ^ t |x|, x)` is computed, into the pair encoding, within `c * t n + c + 2 * t n + p n` steps for a fixed polynomial `p` that does not depend on `t`. The machine duplicates the input and then runs the clock on the first component; the run is assembled on the specific pair `(x, x)`, so no monotonicity of `t` is needed.

### PEqualNP/Library/Machines/Iter.lean
# Bounded iteration of a machine: the machine Helper module (proofs only, no statement may use it). For a machine `M` computing `g` on binary strings, `iterM M e₀ d₀ e₁` computes `(y, u) ↦ g^[|u|] y` on the pair encoding. It has the stacks of `M` and four more: the input `I`, a counter `C` holding one symbol per symbol of `u`, a temporary stack `T` and the output `O`. 1. `l1`: empty `I`; first components go to `T` (reversed), second components to `C`. 2. `l2`: move `T` to the input stack of `M` (order restored), then go to `l3`. 3. `l3`: pop `C`. If a symbol was there, run `M` from its first l

### PEqualNP/Library/Machines/IterMeasure.lean
# Bounded iteration with a growth measure Helper module (proofs only, no statement may use it). A variant of the bounded iteration theorem in which the growth of the iterated function at each application is bounded by a measure that the function does not increase and that is at most linear in the length. The main loop and the run are proved again under the hypothesis that all the iterates have bounded length.

### PEqualNP/Library/Machines/IterRun.lean
# Bounded iteration of a polynomial-time function is polynomial time Helper module (proofs only, no statement may use it). The loops of the iteration machine, the main loop by induction on the counter, and the time bound: each round costs one run of the iterated machine on a string of bounded length plus two linear transfers.

### PEqualNP/Library/Machines/LenLE.lean
# A machine that decides whether the second string of a pair is no longer than the first Helper module (proofs only, no statement may use it). It lives in its own namespace `LenCmp`, so that it can be imported together with the multiplication machine. Four stacks: the input (tagged bits), two unary counters and the output (one bit). The first loop moves the input onto the counters, one mark per symbol of the first and of the second component. The second loop pops one mark from each counter until one of them is empty: if the second counter is empty the answer is true, otherwise the answer is fa

### PEqualNP/Library/Machines/Mul.lean
# A machine that multiplies two lengths Helper module (proofs only, no statement may use it). Given a pair of strings `(x, w)` on its input stack, the machine writes `|x| * |w|` copies of `true` on its output stack. It has five stacks: the input `I`, two counters `A` and `B`, a temporary stack `C` and the output `O`. * Label `split`: empty the input, one symbol on `A` for each symbol of `x`, one symbol on `B` for each symbol of `w`. * Label `outer`: pop one symbol of `A`; when `A` is empty go to `clean`. * Label `copy`: move `B` to `C`, writing one `true` on the output per symbol. * Label `bac

### PEqualNP/Library/Machines/NormalForm.lean
# Helper module (proofs only): the witness length bound inside the verifier This is a helper module: it holds proofs only, no new notions. Given a polynomial-time decider `fR` for a set of pairs and a polynomial `p`, the function `q ↦ decide (q.2.length ≤ p.eval q.1.length) && fR q` is polynomial-time computable. A machine is only specified on well-formed inputs, so the construction works on raw lists over `Bool ⊕ Bool`: decode the raw list into a pair, compute each of the two bits from a copy of the raw list, and answer whether both bits are true. Restricting to well-formed inputs at the end 

### PEqualNP/Library/Machines/Pairing.lean
# Pairing combinators for polynomial-time computable functions Helper module (proofs only, no statement may use it). Small closure properties of `PEqualNP.Library.ComputableInPolyTime` on binary strings and on pairs of binary strings written with `PEqualNP.Library.encodePair`: composition, swapping, duplication, the two projections, concatenation, acting on one component, and pairing two functions. They are all obtained from the machines built in the neighbouring modules.

### PEqualNP/Library/Machines/ReduceNP.lean
# Polynomial bound on the output length of a polynomial-time function Helper module (proofs only, no statement may use it). A stack grows by a bounded number of symbols per step, so the output of a polynomial-time function on strings has length bounded by a polynomial in the input length.

### PEqualNP/Library/Machines/Reverse.lean
# A machine that reverses its input Helper module (proofs only, no statement may use it). Two stacks of bits, the input (`false`) and the output (`true`), and one label. The single labelled statement pops the input; if a symbol was there it pushes it on the output and loops, otherwise it halts. The input stack has the first symbol on top, so the output stack ends with the last symbol on top: the reversal. On an input of length `n` it halts after `n + 1` steps. The internal state holds the symbol in transit and is `none` between steps.

### PEqualNP/Library/Machines/Run.lean
# Running machines: generic facts Helper module (proofs only, no statement may use it). * iterating the step function from `none` stays at `none`; * a step-by-step simulation carries a run of one machine to a run of another; * a stack grows by at most a constant per step (`maxPush`), so the output of a machine is at most the input length plus a constant times the number of steps; * the initial and the final configuration written with `Function.update`; * a polynomial with natural coefficients is monotone.

### PEqualNP/Library/Machines/SquareClock.lean
# The quadratic clock Helper module (proofs only, no statement may use it). The duplication machine and the unary multiplication machine are repackaged with explicit time functions and composed, so that `x ↦ replicate (x.length ^ 2) true` is computed within an explicit quadratic time.

### PEqualNP/Library/Machines/Transducer.lean
# A machine that runs a finite-state transducer over its input Helper module (proofs only, no statement may use it). A finite-state transducer reads the input from the first symbol on, keeps a state from a finite set, and for each symbol read writes at most one output symbol (`fstRun`) or at most two (`fstRun2`); at the end of the input it may write one more symbol depending on the final state. The machine `trM` has three stacks: input, temporary, output. Loop A pops the input and pushes on the temporary stack the pair (transducer state, symbol read) while updating the transducer state, which 

### PEqualNP/Library/Machines/TwoPass.lean
# A machine that reads its input twice, mapping and filtering it symbol by symbol Helper module (proofs only, no statement may use it). For `φ₁ φ₂ : Γ₀ → Option Γ₁` the machine `tp φ₁ φ₂ d` turns the input `l` into `l.filterMap φ₁ ++ l.filterMap φ₂`. It has five stacks: input, three temporary stacks, output. * Loop `a` moves the input onto the first temporary stack (which reverses it). * Loop `b` moves the first temporary stack onto the second one, writing `φ₂ x` on the output for each symbol `x` when it is defined. The second temporary stack is again in the original order. * Loop `c` moves th

### PEqualNP/Library/Mono5/CoverA.lean
Data of `L-meta-8613`, written by notes/data/table2/statements/mono5/lean_cover.py. Piece 0: the tables whose lower half is in `c00`.

### PEqualNP/Library/Mono5/CoverB.lean
Data of `L-meta-8613`, written by notes/data/table2/statements/mono5/lean_cover.py. Piece 4: the tables whose lower half is in `c04`.

### PEqualNP/Library/Mono5/CoverC.lean
Data of `L-meta-8613`, written by notes/data/table2/statements/mono5/lean_cover.py. Piece 8: the tables whose lower half is in `c08`.

### PEqualNP/Library/Mono5/Tables.lean
# Truth tables as numbers, monotone tables built from two halves, and a checker for relabelling Helper of `L-meta-8613` (the five-input assembly). Everything here is general except the checker `chk`, which is for five inputs. * `idx x`: the position of `x` in a truth table, `∑ i, if x i then 2 ^ i else 0`. * `tableNat n f`: the truth table of `f` as a number, built from the half with the last input `false` (low bits) and the half with it `true` (high bits). `testBit_table`: bit `idx x` of it is `f x`. * `monoTables n`: the list of tables of monotone functions on `n` inputs, built as ordered pa

### PEqualNP/Library/SearchHelpers/Encoding.lean
# Helpers: the binary encoding of CNF formulas is uniquely decodable Used by the proof of `L-lib-026`. Each lemma peels one encoded object off the front of a string followed by an arbitrary rest.

### PEqualNP/Library/SearchHelpers/KSatHard.lean
# Helpers: SAT reduces to 3-SAT in polynomial time Helper module (proofs only, no statement may use it). The main result is `KSat.sat_reduces_ksat3`. The reduction is the function `g` of `KSatHardStr.lean`: on the encoding of a formula `φ` it is the encoding of `split φ` (`KSatHardSplit.lean`, a uniform variant of the splitting of Karp, 1972), which is a 3-CNF formula satisfiable exactly when `φ` is; on a string that encodes no formula it is `[false]`. This file proves that `g` is polynomial-time computable. The item functions and the two tests are finite-state transducers, the item number `i`

### PEqualNP/Library/SearchHelpers/KSatHardSplit.lean
# Helpers: splitting the clauses of a CNF formula into clauses of width at most three Helper module (proofs only, no statement may use it). The transformation is a uniform variant of the one of Karp (1972). The items of a formula are its literal occurrences and its clause ends, numbered `0, 1, 2, ...` in the order of the encoding. An old variable `i` becomes the odd number `2 * i + 1`. The fresh variable of the item `m` is the even number `2 ^ (m + 1)`, written `y m` here. The new formula has * the unit clause `(y 0)`, * for a literal `l` at item `m` the clause `(¬ y m ∨ l ∨ y (m + 1))`, * for

### PEqualNP/Library/SearchHelpers/KSatHardStr.lean
# Helpers: the splitting of clauses as a function on encodings Helper module (proofs only, no statement may use it). It defines a total function `g` on bit strings from small named total functions and proves `g (encodeCNF φ) = encodeCNF (split φ)` (`g_enc`), with `split` of `KSatHardSplit.lean`, and `g x = [false]` when `x` encodes no formula (`g_not`). No machine appears here. The string is read in items (`headI`, `dropI` of the verifier of SAT): an item is a literal or the end-of-clause pair. The round `i` looks at the item number `i`, the first item of `dropI^[i] x`, and writes the clauses 

### PEqualNP/Library/SearchHelpers/KSatNP.lean
# 3-SAT is in NP Helper module (proofs only, no statement may use it). 3-SAT reduces to SAT in polynomial time: a string that passes the width test is sent to itself, every other string to the encoding of the formula with one empty clause, which is unsatisfiable. The width test reads the string in pairs of bits and rejects when more than three end-of-literal pairs occur since the last end-of-clause pair. On the encoding of a formula it passes exactly when every clause has at most three literals. It is a finite-state transducer, so it runs in polynomial time. Membership in NP then follows from 

### PEqualNP/Library/SearchHelpers/ResLin.lean
# Helpers: soundness of Res(lin) Used by `L-lib-054`.

### PEqualNP/Library/SearchHelpers/SatVerifier.lean
# The string verifier `SV` characterizes SAT Helper module (proofs only, no statement may use it). Pure mathematics on bit strings: no machine appears here. The main results are `SV_iff` (the verifier accepts `(x, w)` exactly when `x` encodes a formula that the assignment denoted by `w` satisfies), `SV_spec` (membership in SAT with witnesses no longer than the input) and `SAT_in_NP_of` (SAT is in NP as soon as `SV` is computable in polynomial time). The length bounds `memStep_length` and `evStep_length` hold on all strings.

### PEqualNP/Library/SearchHelpers/SatVerifierCPT.lean
# The verifier for SAT is polynomial-time computable Helper module (proofs only, no statement may use it). The verifier `SV` of `SatVerifierDefs.lean` is polynomial-time computable on the pair encoding. The pair is first packed into one string, and every subexpression of `SV` is then built bottom up as a polynomial-time function of that string. Boolean subexpressions are carried as flag strings (nonempty for true) and combined with `sel`. The item functions and the fixed-prefix tests are finite-state transducers; the two bounded iterations go through `cpt_iterGrow`.

### PEqualNP/Library/SearchHelpers/SatVerifierDefs.lean
# String functions for a verifier of SAT Helper module (proofs only, no statement may use it). It defines a total verifier `SV` on pairs (input, witness) of bit strings as a composition of small named total functions on bit strings. `SatVerifier.lean` proves that `SV` characterizes SAT with witnesses no longer than the input. No machine appears here. Strings are read in pairs of bits, as in `PEqualNP.Search.encodeLiteral`: `[true, d]` is a digit, `[false, b]` is a terminator. An item is a run of digit pairs closed by one terminator pair. The witness is any bit string. It is read as a sequence 

### PEqualNP/Library/SearchHelpers/SearchToDecision.lean
# Helpers: search reduces to decision for SAT Helper module (proofs only, no statement may use it). Given a polynomial-time decider of SAT, a satisfying assignment of a satisfiable formula whose variables are all below the length `n` of its code is found by fixing the variables `0 .. n - 1` one at a time (Levin 1973). The loop state is `pairB x (pairB U (pairB B out))`: the input, the code of the unit clauses chosen so far, the binary digits of the index of the current variable (least significant first) and the chosen values so far. One round asks the decider whether the input with the units a

### PEqualNP/Library/SearchHelpers/TableauAssembly.lean
# Helpers: SAT is NP-complete, from the three properties of the tableau formula Helper module (proofs only, no statement may use it). Given soundness and completeness of the tableau formula of a micro-instruction code and the polynomial-time computability of its encoding, every language in NP reduces to SAT by `x ↦ encodeCNF (tableau c x' m T)` where `c` is the compiled verifier, `m` the witness bound and `T` a polynomial time bound.

### PEqualNP/Library/SearchHelpers/TableauComplete.lean
# Helpers: an accepting run satisfies the tableau formula Helper module (proofs only, no statement may use it). One direction of the correctness of `tableau`: if the code `c`, started on the input symbols `zs` followed by a witness of at most `m` symbols `2` or `3`, halts within `T` steps with `[1]` on its output stack, then `tableau c zs m T` is satisfiable (`sat_of_accepts`). The assignment makes a variable true exactly when it describes the real run (`Cpl.asg`). The variable numbering `uvar` is injective (`Cpl.uvar_inj`), so a true variable pins down the real configuration; every implicatio

### PEqualNP/Library/SearchHelpers/TableauDefs.lean
# Helpers: the tableau formula of a micro-instruction code (definitions) Helper module (proofs only, no statement may use it). The formula `tableau c zs m T` is a CNF that is satisfiable exactly when the code `c`, started on the input symbols `zs` followed by some witness of at most `m` symbols `2` or `3`, halts within `T` steps with `[1]` on its output stack. The proof is in `TableauSound.lean` and `TableauComplete.lean`. ## Variables A variable is named by a list of indices `l`, and its number `uvar l` is the number whose binary digits, least significant first, are `false^a ++ [true]` for ea

### PEqualNP/Library/SearchHelpers/TableauEdgeCPT.lean
# Helpers: the initial and final clauses of the tableau formula in polynomial time Helper module (proofs only, no statement may use it). The encoded initial clauses and the encoded final clauses of the tableau formula of a fixed micro-instruction code are computable in polynomial time from the input string, and so is the whole encoded formula once the encoded step clauses are. The variable `uvar l` has binary digits `false^a ++ [true]` for each index `a` of `l`, so an encoded literal is a constant prefix, a unary block `U i` for the one growing index `i`, and a constant suffix. A family of cla

### PEqualNP/Library/SearchHelpers/TableauSound.lean
# Helpers: a satisfying assignment of the tableau formula gives an accepting run Helper module (proofs only, no statement may use it). The direction "satisfiable implies an accepting run" of the tableau formula of `TableauDefs.lean` (`accepts_of_sat`). The proof. Take a satisfying assignment. The clauses of time `0` on the witness cells give a witness: the cells before the first blank one, each read as a bit. Then, by induction on the time, every variable that describes the real configuration of the run on that witness is true (`Snd.Inv`, kept by `Snd.step_inv`); the same invariant carries the

### PEqualNP/Library/SearchHelpers/TableauStepCPT.lean
# Helpers: the encoded step clauses of the tableau are polynomial-time computable Helper module (proofs only, no statement may use it). The main result is `cpt_stepPart`: for a fixed code `c` and polynomials `p`, `q`, the binary encoding of the step clauses of all times `t < q |x|` of the tableau is a polynomial-time function of `x`. The code is fixed, so the step clauses of one time are a constant number of clauses and of families of clauses over the cell index. The proof is by structure: a number, a variable, a clause or a formula that depends on a string is "computable" when its unary strin

### PEqualNP/Library/SearchHelpers/TableauStepWLoop.lean
# Helpers: a polynomial-time loop that concatenates the outputs of a function Helper module (proofs only, no statement may use it). The main result is `cpt_flatMapRange`: if `f` is polynomial-time computable on bit strings, then so is `s ↦ f (pairB (un 0) (arg s)) ++ ... ++ f (pairB (un (n - 1)) (arg s))` with `n = |cnt s|`, for polynomial-time `cnt` and `arg`. The output of one round may be long (not a constant), so the loop carries a padding string as long as the polynomial bound on the output of `f`, and each round appends its output cut at the length of the padding; the growth of one round

### PEqualNP/Library/SearchHelpers/TwoSat.lean
# Helpers: a criterion for the satisfiability of a 2-CNF formula Helper module (proofs only, no statement may use it). A clause `[a]` forces `a` from the negation of `a`; a clause `[a, b]` forces `b` from the negation of `a` and `a` from the negation of `b` (`forced`). The closure of a literal is computed by a bounded procedure: the formula is rotated, one clause at a time, and the literals forced by the clause in front from the list so far are appended to the list (`rot`, `clos`). The main result is `sat_iff` (Krom 1967): a formula whose clauses have one or two literals is satisfiable exactly

### PEqualNP/Library/SearchHelpers/TwoSatCPT.lean
# Helpers: the decision function for 2-SAT is polynomial-time computable Helper module (proofs only, no statement may use it). The function `dec` of `TwoSatStr.lean` is polynomial-time computable. Every subexpression is built bottom up as a polynomial-time function of the input. Boolean subexpressions are carried as flag strings (nonempty for true) and combined with `sel`. The item functions and the tests are finite-state transducers. The rotation `stepS` keeps the length of the code of the formula and lengthens the list by at most that length, so its iteration goes through the measured iterat

### PEqualNP/Library/SearchHelpers/TwoSatStr.lean
# Helpers: the criterion for 2-SAT as a function on encodings Helper module (proofs only, no statement may use it). It defines a total decision function `dec` on bit strings from small named total functions and proves `dec x = true` exactly when `x` is in 2-SAT (`dec_iff`). No machine appears here. The string is read in items (`headI`, `dropI` of the verifier of SAT): an item is a literal or the end-of-clause pair. A list of literals is the concatenation of its literal items (`encL`). `stepS` is one rotation of `TwoSat.lean` on the packed state `pairB formula list`; `closS` runs it `|x| * |x|`

### PEqualNP/Library/SearchHelpers/Weight.lean
# Helpers: a CNF formula of weight below one is satisfiable Used by the proof of `L-lib-028`. The weight of a formula is the sum over its clauses of `2^-(length)`. If every clause mentions each variable at most once and the weight is below one, then splitting on a variable gives two formulas whose weights add up to at most twice the weight, so one of them has weight below one; induction on a bound for the variables.

### PEqualNP/Library/Universal/Assembly.lean
# From a polynomial-time interpreter to an NP-complete language Helper module (proofs only, no statement may use it). Given an encoding of micro-instruction codes as bit strings and a polynomial-time verifier `V` that, on a code, an input, a unary clock and a witness, answers whether the code accepts the input with the witness within the clock, the language of all strings that have an accepted witness no longer than themselves is NP-complete.

### PEqualNP/Library/Universal/BruteForce.lean
# NP is contained in exponential time, by brute-force search Helper module (proofs only, no statement may use it). For a language in NP, recognized by a code under the interpreter `V` with a polynomial budget, the decider pads the query exponentially and then searches all candidate witnesses with the polynomial-time search `srch` of `LazyDefs.lean`. The running time is at most `2 ^ (n ^ k) + k` for some `k`.

### PEqualNP/Library/Universal/Compile.lean
# Compiling a stack machine to the numbered micro-instruction machine Helper module (proofs only, no statement may use it). Every finite multi-stack machine with input alphabet `Bool ⊕ Bool` and output alphabet `Bool` has a micro-instruction code that, on the numbered input, halts with the numbered answer bit on its output stack within a constant factor of the running time of the machine (`compile`). How the code is built. * Flattening. `subs q` lists the statement `q` and all its sub-statements in preorder; the blocks `subs (m l)` of all labels are concatenated into one list `L`. Program posi

### PEqualNP/Library/Universal/CompileBool.lean
# Compiling a stack machine with input alphabet `Bool` Helper module (proofs only, no statement may use it). The generic compilation environment of `Compile` is instantiated a second time, for machines whose input alphabet is `Bool`: the input number `1` reads as `true` and every other number below `4` reads as `false`. The simulation lemmas of the generic development are reused unchanged (`compileBool`).

### PEqualNP/Library/Universal/ExpHierarchy.lean
# A language decidable in exponential time outside P Helper module (proofs only, no statement may use it). By diagonalization against the polynomial-time interpreter `V` of `Verify.lean`: the language of all strings `z` whose leading code, run on `z` itself with a clock of `2 ^ |z|` steps, does not answer `true`, is decided within `2 ^ (n ^ k) + k` steps for some `k` (pad the input exponentially, then run a polynomial-time test on the padded string) but is not in P.

### PEqualNP/Library/Universal/GenHierarchy.lean
# The time hierarchy for time-constructible bounds, with a fixed polynomial gap Helper module (proofs only, no statement may use it). By diagonalization against the polynomial-time interpreter `V` of `Verify.lean`: for a bound `t` with `n ≤ t n` whose clock `x ↦ 1 ^ t |x|` is computed within `c * t n + c` steps, the language of all strings `z` whose leading code, run on `z` itself with a clock of `t |z| * |z|` steps, does not answer `true`, is decided within `c' * t n ^ k + c'` steps for a fixed `k` (compute the clock, then run a fixed polynomial-time test on the pair of the clock and the inpu

### PEqualNP/Library/Universal/Hierarchy.lean
# A language in P outside a fixed polynomial time bound Helper module (proofs only, no statement may use it). By diagonalization against the polynomial-time interpreter `V` of `Verify.lean`: the language of all strings `z` whose leading code, run on `z` itself with a clock of `|z| ^ (k + 2)` steps, does not answer `true`, is in P but is not decided within `n ^ k + k` steps.

### PEqualNP/Library/Universal/IM.lean
# A numbered micro-instruction machine Helper module (proofs only, no statement may use it). The intermediate model between the pinned library's stack machines and a universal machine: everything is a natural number, so a program is plain data. * A configuration is a program counter (`none` once halted), a state number and a list of stacks of symbol numbers. * A program is a list of instructions. Each instruction is one step and does one thing: push, pop, peek, load, branch, goto or halt. What a stack machine computes with a function on its finite state is here a lookup in a table, a list of n

### PEqualNP/Library/Universal/Lazy.lean
# The lazy diagonal language is not in NP Helper module (proofs only, no statement may use it). The language `DLang` of `LazyDefs.lean` is outside NP, by lazy diagonalization along the chain `y₀ ++ un m`; and if the relation `RD` is polynomial-time computable then NP is strictly contained in NEXP.

### PEqualNP/Library/Universal/LazyCPT.lean
# The lazy diagonal relation is polynomial-time computable Helper module (proofs only, no statement may use it). The relation `RD` of `LazyDefs.lean` is polynomial-time computable on the pair encoding. The pair is first packed into one string, and every subexpression of `RD` is then built bottom up as a polynomial-time function of that string. Boolean subexpressions are carried as flag strings (nonempty for true) and combined with `sel`.

### PEqualNP/Library/Universal/LazyDefs.lean
# String functions for the lazy diagonal relation Helper module (proofs only, no statement may use it). It defines a total relation `RD` on pairs of bit strings as a composition of small named total functions on bit strings, and proves each of them against its mathematical meaning. The language defined by `RD` with witnesses of exponential length is shown to lie outside NP in `Lazy.lean`. An input is read as `z = pairB cs (pairB au mu)`: a code string `cs`, a padding `au`, and a counter `mu` whose length `m` is the position in a chain. The start of the chain is `y0Of z = pairB cs (pairB au [])

### PEqualNP/Library/Universal/Padding.lean
# Upward padding: an exponential-time language, padded in front, is in P Helper module (proofs only, no statement may use it). A string `s` is a padded string `replicate (2 ^ (x.length ^ k) + k) true ++ false :: x` exactly when a flag string `padF k s` is empty, and then `x = dropN s`. The flag is built from three polynomial-time tests: `s` contains a `false`; the leading run, less `k` symbols, does not vanish under `(dropN s).length ^ k` halvings; the same string less one more symbol does vanish. The decider of the padded language runs the format test, extracts `dropN s` (or a fixed non-membe

### PEqualNP/Library/Universal/Pair.lean
# Unary strings and a self-delimiting pair of bit strings Helper module (proofs only, no statement may use it).

### PEqualNP/Library/Universal/Prims.lean
# Primitive polynomial-time operations on bit strings Helper module (proofs only, no statement may use it). Closure properties of `PEqualNP.Library.ComputableInPolyTime` used to program polynomial-time functions by combinators: joining a pair into a self-delimiting string and splitting it again, conditionals on emptiness, turning a decision bit into a flag string, bounded iteration with the count and the argument packed in one string, and pairing on any source type.

### PEqualNP/Library/Universal/PrimsCPT.lean
# The string primitives are polynomial-time computable Helper module (proofs only, no statement may use it). Each primitive of `Strings.lean` is shown to be `ComputableInPolyTime` on plain bit strings, either as a finite-state transducer or by combinators from the toolbox of `Prims.lean` and `Machines/Pairing.lean`.

### PEqualNP/Library/Universal/Projection.lean
# Projection of an NP language along a polynomial-time map Helper module (proofs only, no statement may use it). Given `E` in NP, a polynomial-time map `π` on pairs and a polynomial `p`, the language of all `x` having some `c` of length at most `p (length of x)` with `π (x, c)` in `E` is in NP. The new witness is the self-delimiting pair of `c` and a witness for `π (x, c)`. The new verifier is built by packing its input into one string and computing every subexpression as a polynomial-time function of that string.

### PEqualNP/Library/Universal/SStep.lean
# The string-level step of the micro-instruction machine Helper module (proofs only, no statement may use it). `sstep` maps the encoding of a configuration to the encoding of the next configuration, the program part being carried along unchanged, and it is total on all bit strings. ## Primitives and the toolbox item that computes each From `Pair.lean`: * `pairB a b`: pairing (a transducer `true ↦ true` on a copy of `a` gives `un a.length`, then append of the constant `[false]`, `a` and `b`). * `unpairB`: the two components of a pair. From `Strings.lean`: * `hd` (leading run of `true`): transdu

### PEqualNP/Library/Universal/SStepCPT.lean
# The string-level step is polynomial-time computable Helper module (proofs only, no statement may use it). Every subexpression of `sstep y` is shown to be `ComputableInPolyTime` as a function of the single argument `y`, bottom up, from the primitives of `PrimsCPT.lean`. The main result is `cpt_sstep`.

### PEqualNP/Library/Universal/Strings.lean
# Bit-string encodings of programs and configurations, and string primitives Helper module (proofs only, no statement may use it). Pure mathematics on bit strings. Encodings. A number `n` in a list is `un (n + 1) ++ [false]`; a list of numbers is the concatenation; a list of lists adds a `false` after each inner list. An instruction is the list of numbers `[opcode, k, w, next₁, next₂] ++ table`; a program is the list of its instructions. Primitives. Each is a small total function on bit strings; `SStep.lean` lists the toolbox item that computes each of them.

### PEqualNP/Library/Universal/UnaryPad.lean
# Unary padding of a witness bound keeps a verifier relation in NP Helper module (proofs only, no statement may use it). For a polynomial-time decidable relation `R`, the language of the strings `1 ^ t 0 x` such that some `w` of length at most `t` has `(x, w) ∈ R` is in NP: the verifier reads the leading run and the rest of the string, compares the witness length with the run, and runs the decider of `R`.

### PEqualNP/Library/Universal/Verify.lean
# The verification function on bit strings Helper module (proofs only, no statement may use it). `V (z, w)` splits `z` into a code string, an input and a budget, builds the initial configuration string with the symbols of the input and of the witness `w`, iterates the string-level step budget-many times, and tests that the result is halted with output stack exactly `[1]`. ## Primitives and the toolbox item that computes each * `hNst`, `hPc`, `hSt`, `hKin`, `hKout`: compositions of `hd`, `dropN` and `List.tail`. * `insK kf new sk`: the iteration `splitK` (see `SStep.lean`), two `unpairB` compon

### PEqualNP/Library/Universal/VerifyCPT.lean
# The verification function is polynomial-time computable Helper module (proofs only, no statement may use it). Given that the string-level step `sstep` is polynomial-time computable, the verification function `V` of `Verify.lean` is polynomial-time computable on the pair encoding. The pair is first packed into one string, and every subexpression of `V` is then built bottom up as a polynomial-time function of that string.

> Raw module docstrings extracted from the repo. They are project prose and can lag the proof
> term (e.g. switching-lemma headers still say “CONJECTURE”). Check the `.lean` file and the
> closed proof before relying on a status word.

### PEqualNP/MetaComplexity/L11096.lean
# L-meta-11096: the sharp bridge from two checked rows Its hypotheses are the statements of L-meta-9020 and L-meta-9023.

### PEqualNP/MetaComplexity/L12318.lean
# L-meta-12318: the representing threshold, rebuilt, conditional on the sharp conversion The proof is `Threshold.threshold`.

### PEqualNP/MetaComplexity/L1695.lean
Size form of the transposition count, conditional on that count: for sets meeting pairwise in at most one point, a fan-in-two AND/OR circuit reading only earlier wires that computes their incidence function with at most k ANDs of two line-dependent wires has at most (6k+6)(size) + (12k^2+13k+2)m + 6k^2 + 5k incidences. A circuit computing the function exactly is sound on one-line inputs and accepts every incident pair, so the hypothesis applies with s = size.

### PEqualNP/MetaComplexity/L2604.lean
# L-meta-2604: the implicant lift In a circuit, an OR gate `j` reading `[u, t]`, where wire `t` implies the output, may drop its input `t` if a new last gate ORs the old output with `t`: the function is unchanged. Proof: the two wire lists agree below gate `j`; if `t` reads `false` gate `j` has the same value in both and so does everything after it, and the new gate ORs in `false`; if `t` reads `true` both sides are `true` (the new gate by its input `t`, the old circuit by the hypothesis).

### PEqualNP/MetaComplexity/L708.lean
# L-meta-708 The sets of a family missing a given set `y` can be re-indexed by `Fin m'` injectively, `m'` their number, keeping set size and pairwise intersections.

### PEqualNP/MetaComplexity/L7430.lean
L-meta-7430: from two lists of small-graph lower bounds, the bounds for 134 graphs on 8 vertices. Each graph has a vertex of degree one; fixing that input to false costs one gate and leaves a listed graph on 7 vertices. Generated by `notes/data/table2/eight/gen_n8b_lean.py`.

### PEqualNP/MetaComplexity/Helpers/A5387.lean
# Helpers for L-meta-5387: the true, separating AND below a re-read edge * `orIn_up`: an input in `orIn` of an operand of an OR gate is in `orIn` of the gate. * `orIn_val`: an input in `orIn w` makes wire `w` true at its one-hot input. * `descent`: a wire true at the pair input of `u, v` has `u` or `v` in `orIn`, or reaches through ORs a true AND. * `sep_below`: under the one-hot clause, a true AND has a true AND separating `u, v` at or below it. * `read_one`: an AND reached from the output through ORs and separating `u, v` gives a read-1 vector.

### PEqualNP/MetaComplexity/Helpers/Chain016.lean
# The assembly of L-meta-016, parametrised by the short-witness verifier Helper module (proofs only, no statement may use it). `chain016` proves: from a verifier for partial MCSP whose witness is short when the circuit is small (the statement of L-meta-023, taken as a hypothesis), NP-hardness of partial MCSP gives a language decided within `2 ^ (n ^ k) + k` steps outside NP ∩ P/poly. Layers: pure facts (unique decomposition at the first `false`, the odd bits of the code of a partial table, the parse of the bit language, two polynomial bounds), polynomial-time facts for the parsing maps and the

### PEqualNP/MetaComplexity/Helpers/Coding.lean
# The satisfiability coding bound and the depth 3 parity bound Helpers for `L-meta-027` and `L-meta-028`. No project definition is used. A set `S` of points of the cube `Fin m → Bool` has certificates of width `k` when every non-member lies in a subcube, fixing at most `k` coordinates, that misses `S` (so `S` is the solution set of a CNF of width `k`). If moreover no two members of `S` are neighbours, then `S.card ≤ 2 * k * 2 ^ (m - m / (2 * k))`. The proof orders the coordinates by a permutation `σ`. Coordinate `i` is forced at `x` under `σ` when some certificate of the neighbour of `x` acros

### PEqualNP/MetaComplexity/Helpers/Columns.lean
# Evaluating a circuit on all inputs at once Helper for "MCSP is in NP". A circuit on `n` inputs is evaluated on all `2 ^ n` inputs together: every wire carries its whole column of values, one entry per input, the entry of the input `x` at position `tableIndex x`. One gate adds one column, computed pointwise from the columns it reads. The column of the output wire is then the truth table of the circuit. Contents: * `tableIndex` is a bijection onto the numbers below `2 ^ n`, with inverse `bitsOf`; * `inputColumn`, `gateColumn`, `columns` and their correctness against `Circuit.wires`; * `outputC

### PEqualNP/MetaComplexity/Helpers/Counting.lean
# Counting small circuits Helper for `L-meta-002`. A circuit on `n` inputs with at most `s` gates never has a wire numbered `n + s` or more, so every wire number in it can be cut down to `B = n + s` without changing what it computes. Such circuits are then listed by a finite type of codes, and there are fewer codes than Boolean functions on `n` inputs once `n ≥ 5` and `s = 2 ^ n / (4 * n)`.

### PEqualNP/MetaComplexity/Helpers/CoverCircB.lean
# Helpers for the root cover circuit `coverCircuitB` Shape (every gate is an AND or an OR reading two wires), size, and the function computed, by induction over the owner lists with the start wire, the lead flag and the accumulator wire generalised.

### PEqualNP/MetaComplexity/Helpers/CoverCircB2.lean
# The function computed by the root cover circuit `coverCircuitB` Invariant: after the blocks of the owners processed so far, placed from wire `B` on, the last wire holds the OR over those owners of (owner AND OR of its list), and the inputs are unchanged.

### PEqualNP/MetaComplexity/Helpers/CoverCircuitGraph.lean
# The cover circuit for a graph on `Fin n`: upper bound and exact size The statements of `L-meta-154` (size + 1 at most edges + cover) and `L-meta-221` (size + 1 equal to edges + cover, after appending gates that read no wire), derived from the explicit list circuit `coverCircuit`. The import closure of this file reaches neither `OrChain` nor `Parity3`, so these bounds can be used next to the lower bounds built over `Parity3`.

### PEqualNP/MetaComplexity/Helpers/CoverCircuitList.lean
# The cover circuit, explicit, from an edge list and a cover list For a graph given as a list of edges `(u, v)` and a vertex cover given as a list, an explicit circuit for the edge function `q(x) = OR over listed edges (u, v) of (x u AND x v)`. ASSIGNMENT RULE. Each edge is assigned to the FIRST entry of the cover list that is one of its ends. Edges with no end in the cover list are assigned to nobody (and dropped). The pass runs over the cover list keeping the edges not yet assigned: at entry `c`, the remaining edges with an end `c` are assigned to `c`, and the other end of each, in edge-list

### PEqualNP/MetaComplexity/Helpers/CoverPromise.lean
# Promise vertex cover: the combinatorial core of its coNP-hardness From a CNF formula `φ` an explicit graph and an explicit vertex cover of it are built, such that the cover is always within one of a minimum cover, and it is a minimum cover exactly when `φ` is unsatisfiable. The construction: `φ' = {C ∨ y : C ∈ φ} ∪ {¬y}` with `y` a fresh variable, then the textbook reduction from CNF satisfiability to vertex cover on `φ'` (an edge between the two literals of every variable that occurs, a clique on the occurrences of every clause, every occurrence joined to its literal). The cover is the one 

### PEqualNP/MetaComplexity/Helpers/CycleCore.lean
# The cycle function meets the hypotheses of the reader lemma L-meta-107 Helper for `L-meta-106` (proofs only, no statement may use it). `Stmt107` is the statement of the reader lemma `L-meta-107`, verbatim. This file proves that the cycle function on `N ≥ 5` inputs satisfies its three hypotheses (it depends on every input; fixing any input leaves a non-constant function; no pair funnel), so that `Stmt107` gives `StmtCycCore`, and with `cyc_exact_of_core` the statement of `L-meta-106`. `N ≥ 5` is used once: for inputs `p ≠ q` there is a neighbour `r` of `p` with `r ≠ q` and `r` not adjacent to

### PEqualNP/MetaComplexity/Helpers/CyclePathGates.lean
# The path gates for the cycle upper bound, without the OR chain Helper for `L-meta-106` (proofs only, no statement may use it). Copies, in a fresh namespace, of the gate list for the path function from `Helpers/PathSizeUpper.lean` (`pathB`, `pathB_iff`, `pathB_step`, `three_gates`, `pathGates`, `getD_ofFn_ext`), so that the cycle files do not import `Helpers/OrChain.lean`, whose `Helpers.getD_ofFn` clashes with the one in `Helpers/Parity3.lean`.

### PEqualNP/MetaComplexity/Helpers/CycleUpper.lean
# The cycle function: upper bound, restrictions, and the assembly for L-meta-106 Helper for `L-meta-106` (proofs only, no statement may use it). The cycle function on `n` inputs is true when two cyclically consecutive inputs are both true. This file proves: * rotation invariance, and the reduction of "input `v` fixed" to "the last input fixed"; * the upper bound `n + (n + 1) / 2 - 1` gates for `n ≥ 2`, by the path on the first `n - 1` inputs and one more centre at input `n - 1`; * the two restriction identities at the last input (value `false`: the path on `n - 1` inputs; value `true`: the cla

### PEqualNP/MetaComplexity/Helpers/Deg2Alpha.lean
# The alpha count D2-12 (helper for L-meta-649) Card `card12_alpha` of the degree-two card plan, with its statement exactly as there. Paper proof: the paper text of the cards, section 2. * `Q o`: the points `p` of an alpha edge `(p, w)` (outside the exclusions) with an alpha witness path on which `o` comes no later than the first labelled step. * Privacy: two distinct points of `Q o` have the same line. Otherwise the unlabelled prefix of one witness, joined to the other witness from `o` down to the child of its p-gate, is a path from a root of a line off `p` whose labels are alive at `p`: that

### PEqualNP/MetaComplexity/Helpers/Deg2Api.lean
# Basic facts on the degree-two DAG (helper for L-meta-649, package P0) Proved here: the `api_*` cards of `Deg2Skeleton` that need no foldl bridge, and D2-03a, D2-03b.

### PEqualNP/MetaComplexity/Helpers/Deg2Assembly.lean
# The assembly of L-meta-649 (card D2-18), from the cards still missing Conjecture until the checker accepts it. `assembly_of` proves the exact statement of L-meta-649 from the statements of the cards of the skeleton plan (the degree-two card plan) that are not yet proved, each verbatim and universally quantified: `card10_e0`, `card12_alpha`, `card13_beta`, `card15_identity`, `card15c_contexts`, `card16_form`, `card17_cover`. The cards on main are used directly (D2-03c, D2-03d, D2-04 in `Deg2Bridge`; D2-07, D2-08 in `Deg2Circuit`; D2-09, D2-10 E1, D2-11 through `card14_of` in `Deg2Count`). `ca

### PEqualNP/MetaComplexity/Helpers/Deg2Beta.lean
# The beta count: card D2-13 (helper for L-meta-649) Conjecture until the checker accepts it. `card13_beta` has the statement of the skeleton plan (the degree-two card plan) verbatim. Proof (paper: the paper text of the cards, section 3, in a simpler form: the condition "LAST p-gate" is not used, only the p-gate with a beta child). * A wire `v` is beta for `p` when a root `R u` of a line `u` off `p` reaches it by a path whose labels are true at `e_p`. A beta wire reaching `y_{u'}` through ORs of degree 1 has `u'` through `p` (soundness at the input with the point `p` and the lines `u, u'`). * 

### PEqualNP/MetaComplexity/Helpers/Deg2Bridge.lean
# The foldl bridges and cleaning for the degree-two chain (helper for L-meta-649) Cards of the degree-two card plan, statements as there: * `api_prefix`: appending gates keeps the old wires (value and degree). * `card03c_val`, `card03d_deg`: the translation `ofCircuit` keeps every value and does not raise any degree. * `card03r_val`: the converse translation `toCircuit` keeps values and degrees. * `card04_clean` (D2-04): every AND of a never-dead label (degree 0, true at every test input of at most two lines) and a degree 1 wire is replaced in place by the OR of the degree 1 wire with itself. 

### PEqualNP/MetaComplexity/Helpers/Deg2Circuit.lean
# Walks and counts on one circuit: cards D2-06, D2-07, D2-08 (helper for L-meta-649) Conjecture until the checker accepts it. Statements exactly as in the skeleton plan (the degree-two card plan). * D2-06 (honest path): strong induction on the wire with the invariant "degree 1, true at `e_p + e_w`, false at `e_p`, and true at `e_p + e_u` only for `u` through `p`". * D2-07 (two-line privacy at `D = 2`): a gate with a dead set of at most two lines has at most two lines carrying three of its alive points (no rectangle); each pair of `F_2` is charged, along the walk of D2-05, to a gate of such a l

### PEqualNP/MetaComplexity/Helpers/Deg2Count.lean
# The count for sound partial forms at degree two: card D2-14, from the missing cards Conjecture until the checker accepts it. `card14_of` proves the statement of `card14_form_count` of the skeleton plan (the degree-two card plan) from the cards on main (D2-07 `card07_two_line`, D2-09 `card09_form_clean`, D2-10 E1 `card10_e1`, D2-11 `card11_cover`) and three hypotheses: the exact statements of `card10_e0`, `card12_alpha`, `card13_beta` of the plan, universally quantified. Proof (builder sheet, card D2-14): clean the form (D2-09; no larger, keeps the counted edges); every counted edge of the cl

### PEqualNP/MetaComplexity/Helpers/Deg2Cover.lean
# The universal cover at degree two: card D2-17 (cover), from the identity of D2-15 Conjecture until the checker accepts it. `cv_cover_of_identity` proves the statement of `card17_cover` of the skeleton plan (the degree-two card plan) under one extra hypothesis: the exact statement of `card15_identity` of the same plan. Proof (builder sheet, card D2-17): the edge input `e_p + e_w` is accepted, so by the identity an item `b` is alive there; by the honest factor lemma (D2-02, `HonestFactor.main`, with the context of `b` as the point-only part) some factor `r` of `b` is p-honest, of degree 1; the

### PEqualNP/MetaComplexity/Helpers/Deg2Cover2.lean
# D2-17 (cover), with the identity supplied The cover card of the degree-two build, in the statement of the plan: `cv_cover_of_identity` applied to `card15_identity`.

### PEqualNP/MetaComplexity/Helpers/Deg2Defs.lean
# Definitions for the degree-two chain (L-meta-649), helper Everything the cards D2-03 to D2-18 of the builder sheet (the builder sheet, section 0) speak of, in Lean. DESIGN. The circuit is read as an abstract fan-in-two DAG `Dag N` with THE SAME WIRE INDEXING as the root circuit on `N + N` inputs: wire `p < N` is the point input `x_p`, wire `N + l` is the line input `y_l`, gate `j` is wire `N + N + j`. A gate is `and a b`, `or a b` or a constant `cst v`. Value and line-degree are defined by recursion on the wire index with the root's guard (a read of a wire that is not below the gate reads `f

### PEqualNP/MetaComplexity/Helpers/Deg2E0.lean
# The E0 count D2-10 (helper for L-meta-649, package P2) Card `card10_e0` of the degree-two card plan, statement exactly as there. Proof (paper: the paper text of the cards, section 1). For `w ∈ W` the root `R w` is false at the test input `z_{w}` (soundness). A pair `(p, w)` of `E0` whose root has at most one alive point is charged to `w`. Otherwise the walk of E1 (`Forms.walk_two`, from the path lemma D2-05) goes from `R w` to a gate `g` of the form with two alive points, false at `z_{w}`, and a kid `c` with alive set `{p}`; `w` is the unique line of `g` (no rectangle) and `p` is one of at m

### PEqualNP/MetaComplexity/Helpers/Deg2Forms.lean
# Sound partial forms, STEP 1 (helper for L-meta-649, package P2, part one) Cards D2-09 (`card09_form_clean`), D2-10 E1 part (`card10_e1`) and D2-11 (`card11_cover`) of the degree-two card plan, with their statements exactly as there. * D2-09: every AND of the DAG reading a never-dead label `f` (degree 0) and a wire `v` of degree 1 is replaced in place by `or v v`. Degrees are unchanged, values go up, and values are equal at every test input with at most two lines; soundness comes back through the fact that a wire of degree at most `d` true at `z` is true at `z` with at most `d` of its lines. 

### PEqualNP/MetaComplexity/Helpers/Deg2Path.lean
# The path lemma D2-05 (helper for L-meta-649, package P1) A wire true at `e_p` and false at a test input `z_S` has a downward path to `x_p` along which every wire is true at `e_p` and false at `z_S`.

### PEqualNP/MetaComplexity/Helpers/Deg2S0.lean
# The degree-two count for a circuit below the incidence function `assembly_below`: the count of L-meta-649 with "computes the incidence function" weakened to "below it", taken on the incident pairs the circuit accepts. Conjecture until checked.

### PEqualNP/MetaComplexity/Helpers/Deg2S0Cover.lean
# Below the edge function: the cover (card D2-17) `card17_cover` with "computes" weakened to "below", for the incident pairs the circuit accepts. Conjecture until checked.

### PEqualNP/MetaComplexity/Helpers/Deg2S0Form.lean
# Below the edge function: the marker form (card D2-16) `card16_form` with "computes" weakened to "below". Conjecture until checked.

### PEqualNP/MetaComplexity/Helpers/Deg2S0Top.lean
# Below the edge function: cleaning and the identity (cards D2-04, D2-15) The cards of the degree-two chain with "computes the edge function" weakened to "below the edge function" (`Below`): true only at inputs carrying an incident pair. Conjecture until checked.

### PEqualNP/MetaComplexity/Helpers/Deg2Transp.lean
# The top part of the degree-two chain: D2-15 (helper for L-meta-649) Card `card15_identity` of the degree-two card plan, with its statement as in the plan. Proof: a single downward walk (no frontier invariant). Conjecture until checked.

### PEqualNP/MetaComplexity/Helpers/Deg2Transp2.lean
# The contexts as appended gates: D2-15 (iii) (helper for L-meta-649) Card `card15c_contexts` of the degree-two card plan, with its statement as in the plan. Construction: the senders `T_or ∪ T_andf` are processed in descending order; each wire carries absent, the constant `1`, or a wire computing its context so far; an OR of T sends its context to each child of degree at least one, an AND of T with a label sends context AND label to its degree-two child; two wires meeting at a receiver are merged by one OR gate. At most two new gates per sender. Conjecture until checked.

### PEqualNP/MetaComplexity/Helpers/Deg2Transp3.lean
# Toward D2-16: the terms of the marker form (helper for L-meta-649) Semantic lemmas for `card16_form` of the degree-two card plan: a marker of `w` is above `y_w`; a term (context AND the other factors) under `y_w` is below the edge function; a degree-one marker item never has the constant context; a degree-one item other than the output has a parent OR of T, and an OR of T has at most one child of degree at most one. Conjecture until checked.

### PEqualNP/MetaComplexity/Helpers/Deg2Transp4.lean
# D2-16: the form of the marker edges (helper for L-meta-649) Card `card16_form` of the degree-two card plan. The gates of D2-15 (iii) are taken as given (`card15c_contexts`); the jobs (item, marker factor, line) are processed in a list; each job makes a term (the context wire, or context AND the other factor, or the other factor alone when the context is the constant one) and merges it into the root of its line by one OR. Conjecture until checked.

### PEqualNP/MetaComplexity/Helpers/Deg3Assembly.lean
# Theorem A at line-degree 3 (product shape): the assembly, conjecture until checked `theoremA_of` derives the recorded statement of the line-degree-3 Theorem A from one card of the skeleton taken as a hypothesis, statement verbatim: card 04 (substitution of fixed inputs). Card 05 (the sub-incidence is large) is proved here (`card05_count`). Card 01 (output factorization) is not a hypothesis: it is `d3r_out_and`. Card 03 is used in its repaired form `card03_restrict_of_edge`; with no incident pair the branch-1 bound is trivial, since the counted sub-incidence is then empty. Cards 09 (`card09_R

### PEqualNP/MetaComplexity/Helpers/Deg3R1.lean
# Theorem A at line-degree 3: card 09 (Statement R1), conjecture until checked Card 09 of the line-degree-3 skeleton, from the recorded statements of L-meta-270, L-meta-669 and L-meta-738 taken as hypotheses. `card09_R1_of` takes cards 07 (pruning) and 08 (an unreached input is not read) as explicit hypotheses, statements verbatim from the skeleton; both cards are proved here (`card07_prune`, `card08_unreached`), and `card09_R1` is the card with the statement of the skeleton. No monotonicity card is used: the identity of L-meta-738 at one line missing a point already makes the point-only part 

### PEqualNP/MetaComplexity/Helpers/Deg3Restrict.lean
# Theorem A at line-degree 3: card 02 (monotonicity) and card 03 (Lemma RESTRICT, padded) Card 02: every wire of an AND/OR circuit is monotone in the input. Card 03 as stated in the plan is false when the incidence is empty: a circuit whose output gate reads a later wire is constant false and so computes the empty edge function, while the wires `a` and `b` it reads may be constant true (`card03_restrict_false`). Two repairs are proved: with both reads below the output (`card03_restrict_of_lt`), and with a nonempty incidence (`card03_restrict_of_edge`), which implies the first.

### PEqualNP/MetaComplexity/Helpers/Deg3Subst.lean
# Theorem A at line-degree 3: card 04 (substitution of fixed inputs), conjecture until checked Fixing some inputs to constants is realized by a circuit on the same inputs, no larger, AND/OR of fan-in at most two, of no larger line-degree. Gate by gate: an AND reading an input fixed false becomes the constant-false gate `OR []`; otherwise its reads of inputs fixed true are dropped. An OR reading an input fixed true becomes the constant-true gate `AND []`; otherwise its reads of inputs fixed false are dropped. Reads of gate wires, of free inputs and of later or missing wires are kept: they read 

### PEqualNP/MetaComplexity/Helpers/EdgeFnAnd.lean
# Piece C6 of the edge function plan: an unshared AND partner pays `stmtAnd : StmtAnd` (FULL-PROOF 3.5, plan piece C6, P-AND). The proof is the in-place change of the plan: the partner gate `ph` is replaced by `not [y]`. At every input where the literal `l` is false, gate `p` is false before and after, and `p` is the only reader of `ph`, so every other wire keeps its value and the new list still computes `F` there. In the new list, at `y := b`, the positions `ph`, `p`, the NOT gate on `y` (second case) and a later reader of `p` all read a wire of constant status, and `Readers.save` counts them

### PEqualNP/MetaComplexity/Helpers/EdgeFnBase.lean
# The base-point form of the semantic hypotheses (primed statements of the edge function plan) `DeepHyp'` is `DeepHyp` with H5 ("`F` is false at the all-false input") weakened to "some point `z0`, false on `D`, with `F z0 = false`". Field names are kept. The primed statements below are the old ones with `DeepHyp'` in place of `DeepHyp`; `StmtWin'` drops the gate conjunct of the AND half, and `StmtTP` is the new two-point piece used in its place. Nothing of the old chain is changed: the old statements and proofs stay as they are.

### PEqualNP/MetaComplexity/Helpers/EdgeFnBaseExt.lean
# The extremal choice and the main lemma with the base point (`stmtExt'`, `stmtML'`) The lemmas of `EdgeFnExt.lean` that take `DeepHyp`, under `DeepHyp'`. `deepHyp_dep'` feeds the base point to the window in place of the all-false input. `stmtExt'` keeps the conclusion of `StmtExt'`; its AND branch splits on whether the partner `h` has a second reader: yes, the exchange as before; no, a gate partner is the stop rule as before, and an input partner is excluded by the two-point piece `StmtTP`. The other bodies are the old ones verbatim, copied because the old statements ask for `DeepHyp`.

### PEqualNP/MetaComplexity/Helpers/EdgeFnBaseFront.lean
# The frontier gate with the base point (`stmtFront'`) The lemmas of `EdgeFnFront.lean` that take `DeepHyp`, under `DeepHyp'`. Bodies are the old ones verbatim except `front_dep'`, which feeds the base point to the window in place of the all-false input. They are copied because the old statements ask for `DeepHyp`, which `DeepHyp'` does not give. `front_dlit` and the support lemmas are reused as they are.

### PEqualNP/MetaComplexity/Helpers/EdgeFnBaseTP.lean
# The two-point piece (`stmtTP`) An AND gate `p` reading a literal `l` of `y` and an input wire `h` that nothing else reads cannot occur when `F` is true wherever `h` is false and both restrictions of `F` at `y` are not constant. Proof: let `b` be the value of `y` that makes the literal false; a point `u` with `u y = b` and `F u = false` has `h` true; flipping `h` to false makes `F` true, but only gate `p` reads `h`, and gate `p` is false at both points, so every wire not `h` agrees, the output among them (`agree_B`). Minimality of the list is not used.

### PEqualNP/MetaComplexity/Helpers/EdgeFnBaseTwo.lean
# The two-reader shape with the base point (`stmtTwo'`) `stmtTwo` of `EdgeFnTwo.lean` under `DeepHyp'`, from `StmtExch` and `StmtWin'`. Three changes from the old body: the window gives only the cover (no gate conjunct); the case "the second reader is `not [h]` and is the output" takes its window point from the base point in place of the all-false input; and in the case where the NOT gate `r` on `h` is the NOT gate of the literal (so `h = y`), the contradiction comes from the one-reader fact on `y` (gates `r` and `p` both read `y`, so `r = p`) in place of the arithmetic `n + 1 ≤ h`.

### PEqualNP/MetaComplexity/Helpers/EdgeFnBaseWin.lean
# The window at a frontier gate with the base point (`stmtWin'`) `win_core'` is `win_core` of `EdgeFnWin.lean` under `DeepHyp'`: the body is the old one verbatim (it never used H5); it is copied because the old statement asks for `DeepHyp`, which `DeepHyp'` does not give. `stmtWin'` drops the gate conjunct of the AND half.

### PEqualNP/MetaComplexity/Helpers/EdgeFnExch.lean
# Piece C5: the exchange with the strict count, on clean lists The gates of `gs` up to and including wire `h` are kept; the pass of `Helpers/Elim.lean` runs on the rest with the status of wire `h` set to the constant `true` (as in `Helpers/ExchangeElim.lean`). Its invariant holds at every input where `h` is true. A position of `T` reads `h`, of constant status, or reads an OR or NOT gate reading `h`, whose status is then a constant too; the counting lemma `Helpers.elim_count` (over a set of positions) drops `|T|` gates. The output status decides the list: a constant `true` is impossible (`F` w

### PEqualNP/MetaComplexity/Helpers/EdgeFnExt.lean
# Piece C10 of the edge function plan: the extremal choice and the main lemma `stmtExt`: among the least clean lists for `F` take one whose tail potential is largest (a bounded natural measure, `Nat.findGreatest`). If none of the three stop rules held in it, the frontier gate (`StmtFront`) would admit a lift (`StmtWin`, `StmtLift`: tail plus one) or an exchange (`StmtWin`, `StmtTwo`, `StmtXMove`: tail plus two), against the choice. `stmtML`: the stop rules pay. Two readers of an input of `D` (`Least.two_readers`), two readers of a NOT gate on one (`Least.not_two_readers`), or an AND frontier g

### PEqualNP/MetaComplexity/Helpers/EdgeFnFinal.lean
The class-form lower bound with every piece proved: for a graph in the class (T) (every cycle of length at least 7, no walk shorter than 7 between two distinct vertices of degree at least 3) with extra OR-variables no edge meets, every circuit over AND, OR, NOT (fan-in two, every gate counted) for the edge function has `|A| + |E| + k ≤ size + 1` for every `k` below all covers.

### PEqualNP/MetaComplexity/Helpers/EdgeFnFront.lean
# Piece C8 of the edge-function plan: the frontier gate `stmtFront : StmtFront` (FULL-PROOF 3.2 and 3.4 on least clean lists). Take the least position `p` holding an AND or OR gate whose support meets `D`. Every wire before it whose support meets `D` is a deep literal (an input of `D` or a NOT gate on one; a NOT of a NOT would be an alias). Two deep literals as operands of gate `p` are impossible (same input: two readers or an alias; two inputs of `D`: a pair funnel, as in `Least.funnel`). So one operand is a deep literal and the support of the other avoids `D`. The gate is not the output, sin

### PEqualNP/MetaComplexity/Helpers/EdgeFnGraphPlan.lean
# Graph pieces and the induction of the full-basis bound (FULL-PROOF Theorem 6.1) Statements of the graph pieces G1, G3, G4, G6 and of the class form A1 of the bound, on the shared graph layer `LocGraph.lean` (`delV`, `tau`, `Phi1`, `AFree`, `Run`, `Deep`, `BoundOf`). G2 is not restated: it is `Loc.ToolRes0`, `Loc.ToolRes1` (the residuals at a deep vertex) and `Loc.ToolDrop0`, `Loc.ToolDrop1` (edge counts and covers), all basis-free and proved in `LocRes.lean`. Proved here: `stmtG1` (heredity of (T)), `stmtG3` (the run gives `DeepHyp` and two deep inputs), `stmtG4` (good leaf or run, for (T)),

### PEqualNP/MetaComplexity/Helpers/EdgeFnLift.lean
# Piece C3 of the edge function plan: the lift An OR gate at `p` reading `l` and `h`, with `h` below `F`, in a least list for `F`: deleting the gate, letting its readers read `l` (`rdel`) and appending `or [rd o, h]` gives a least list for `F` again (where `h` is false the gate equals `l`, where `h` is true `F` is true), and if gate `p` is not a tail gate the tail grows by one (`tailGE_rdel_app` with the good set `h = false`).

### PEqualNP/MetaComplexity/Helpers/EdgeFnModel.lean
# The model layer of the edge function plan: pieces C1 and C2 Piece C1 (`stmtRD`): deleting gate `p` and letting its readers read an earlier wire `a` keeps the list clean, removes one gate, keeps every earlier wire, and where gate `p` agrees with `a` keeps every wire up to the renaming `rd`. The proof is a strong induction on the wire index with `vl_input`, `vl_gate` and `vl_beyond`. Piece C2: facts on the tail potential `TailGE` and on least lists. From the plan: the tail is at most the length (`TailGE.le`), a gate that is not a tail gate lies before the tail (`TailGE.lt_of_not`), the tail of

### PEqualNP/MetaComplexity/Helpers/EdgeFnOfFront.lean
The class-form lower bound from the one remaining piece, the frontier gate.

### PEqualNP/MetaComplexity/Helpers/EdgeFnPlan.lean
# Plan module for the lower bound on the edge function (pieces specific to the lifting proof) Statements only: every `Stmt*` below is a `Prop`, none is proved here. A builder proves `theorem x : StmtX` in a file of its own. The plan, the paper proofs of the pieces and the list of what is expected from the shared model and graph layers are in `notes/fullproof/plan.md`. Nothing of the shared layers is defined here. The objects are the checked ones: clean gate lists (`CleanL`, `vl` of `Parity3.lean`, `Parity4.lean`), readers and least lists (`Readers.Reads`, `Readers.Least`, `Readers.Drop`, `Read

### PEqualNP/MetaComplexity/Helpers/EdgeFnRun4.lean
# The five semantic conditions at a run of four `r4Run G q0 q1 q2 q3 q4 q5`: four distinct inner vertices `q1 .. q4`, each with exactly its two run neighbours, and outer vertices `q0`, `q5` off the inner four. `q0 = q5` is allowed (the 5-cycle through `q0`), and nothing is said about the neighbours of `q0`, `q5`. `r4_stmtG3` is the analog of `stmtG3` (`EdgeFnGraphPlan.lean`): the conditions `DeepHyp` hold for `F G A` on `{q1, q2, q3, q4}`. The proof is the proof of `stmtG3`; only the pair funnel step at the pair `(q1, q4)` changes: `stmtG3` used the witness `q0` there, which needs `q0 ≠ q5`; h

### PEqualNP/MetaComplexity/Helpers/EdgeFnTwo.lean
# Piece C7 of the edge function plan: the two-reader shape (`stmtTwo`) At an AND frontier gate `p` of a least list whose partner `h` has a second reader: exactly one other position reads `h`, and it is an AND gate reading `h`. Proved from piece C5 (`StmtExch`, the strict exchange count) and piece C9 (`StmtWin`, which gives the cover hypothesis of the exchange and that `h` is a gate wire), as in `notes/fullproof/plan.md` (P-TWO). Proof. Leastness and the exchange give `T.card ≤ 2` for every admissible `T`. Three readers of `h` are such a `T`. A second reader `r` holding an OR or a NOT gate is n

### PEqualNP/MetaComplexity/Helpers/EdgeFnWin.lean
# The window at a frontier gate: piece C9 of the edge function plan Piece C9 (`stmtWin`, FULL-PROOF 3.3 in the uniform form of the plan). At a frontier gate `p` reading a literal `l` of `y ∈ D` and a `D`-free wire `h`, in a list where every input of `D` and every NOT gate on one has at most one reader: wherever `h` takes the absorbing value of the gate, `F` is true. Proof: if `F x` were false, then `F` is false with `D` switched off (H4), the window H3 gives `x'` with `y` pivotal, `h` keeps its value at `x'` and at `x'` with `y` on (it is `D`-free), so gate `p` takes the absorbing value at bot

### PEqualNP/MetaComplexity/Helpers/EdgeFnXMove.lean
# Piece C4 of the edge function plan: the exchange as an explicit move `stmtXMove : StmtXMove`. Two AND gates at `p < p'` read `h` (other operands `l`, `q`), and `F` is true wherever `h` is false. Delete gate `p'` (its readers read `q`), then gate `p` (its readers read `l`), and append `not [h]` and `or [out, that]`. On the good set `h = true` both deleted gates equal their redirect targets, so the old output survives the two moves (C1); off it the new top gate is true, and so is `F`. The length is unchanged, so the list is least (`least_of`); the tail grows by two by `tailGE_rdel_app` applied

### PEqualNP/MetaComplexity/Helpers/EdgeUpper.lean
# An upper bound for the edge function of a graph from a vertex cover Helper for `L105`. A function on `n` inputs is built at an arbitrary wire offset `m ≥ n` (`Bld`), so two built functions combine with one more gate. The edge function of a set of edges `E` with a cover `T` is built with `|E| + |T| - 1` gates by induction on `T`: the edges through one cover vertex `t` form a star, the OR of the other endpoints AND `x t`.

### PEqualNP/MetaComplexity/Helpers/EdgeUpperMono.lean
# An upper bound for the edge function of a graph from a vertex cover Helper for `L154`, the NOT-free form of `L105` (`EdgeUpper`), with the circuit exposed. A function on `n` inputs is built at an arbitrary wire offset `m ≥ n` (`Bld`), so two built functions combine with one more gate. The edge function of a set of edges `E` with a cover `T` is built with `|E| + |T| - 1` gates by induction on `T`: the edges through one cover vertex `t` form a star, the OR of the other endpoints AND `x t`.

### PEqualNP/MetaComplexity/Helpers/Elim.lean
# Gate elimination Helper for `L-meta-014`. The last input of a circuit on `n + 1` inputs is fixed to `b`. One pass over the gates gives every old wire a status: a constant, or an alias of a wire of the new circuit on `n` inputs. A gate that reads a constant becomes a constant or an alias and is not emitted, so if some gate reads the fixed input the new circuit is smaller. If no gate reads it, the supports of `Support.lean` show the function does not depend on it.

### PEqualNP/MetaComplexity/Helpers/ExactCycle4.lean
# The edge function of the 4-cycle It is `(x0 OR x2) AND (x1 OR x3)`: three gates. It depends on all four inputs, so three gates are needed.

### PEqualNP/MetaComplexity/Helpers/ExactMaj3.lean
# Majority of three inputs has circuit size exactly four Helper for `L100`. Upper bound: the circuit AND(x0, x1), OR(x0, x1), AND(that, x2), OR of the two. Lower bound: the truth-table search of `Helpers.TableSearch`, run to depth three from the tables of the three inputs (`170`, `204`, `240`), never meets the table of majority (`232`).

### PEqualNP/MetaComplexity/Helpers/ExchangeElim.lean
# The exchange lemma (E1) through the elimination pass Helper for `L-meta-123`, `L-meta-124`. The alternative route of the design notes (`notes/exchange/design.md`, section F6, last paragraph), for E1 only. The gates of `C` up to and including wire `h` are kept; the pass of `Helpers/Elim.lean` runs on the rest with the status of wire `h` set to the constant `true`. Its invariant then holds at every input where wire `h` is true. Every gate that reads `h` simplifies and emits no gate (`elim_count`). The output status decides the circuit: a constant `true` (one gate `AND []`), a constant `false` 

### PEqualNP/MetaComplexity/Helpers/Expand.lean
# Rebuilding the full witness of partial MCSP from one row Helper for "partial MCSP has short witnesses". The full witness of the verifier is the list of the rows of all inputs, in increasing order. Here it is rebuilt from the last row alone and the table of the instance. The state is a string over `Sym`: first the entries not yet used (a run of end symbols), then the rows built so far. One step `gS` removes the last entry `e` of the leading run and puts, in front of the first row, a copy of that row with its input bits decremented and with entry `e`. The step is the concatenation of two finit

### PEqualNP/MetaComplexity/Helpers/ExpReduce.lean
# The exponential-size reduction of hitting set and of SAT to partial MCSP Helper for the open problem `L-meta-013`. Nothing here is new mathematics: it is the known exponential-size deterministic reduction, written on the root definitions. No machine appears. A family `F` of subsets of `n` points becomes the dense partial truth table `tbl n F` on `n` variables: `false` at the zero point, `true` at the indicator of every nonempty set of `F`, undefined elsewhere. Entry `j` of the table is read off the binary digits of `j`. With the bound `s` in unary in front, this is the word `word n F s`, of 

### PEqualNP/MetaComplexity/Helpers/FewNotBase.lean
# The few-NOT conditional: the base case `PBaseG` Unverified, a conjecture on paper until a checker accepts a row. The piece `PBaseG` of `Helpers/FewNotPlan.lean` (no NOT gate left), proved from its own hypotheses L-meta-270 (`H270`), L-meta-669 at the base (`H669at`) and the sub-family statement (`PSub`), which stay hypotheses: nothing here imports or proves them. Route: with no NOT gate the gates are AND/OR of fan-in at most two; `H669at` at the base `y` gives `gates'` (fan-in exactly two, no longer) computing every output that is not constant on the forced cube; each output of a set missing

### PEqualNP/MetaComplexity/Helpers/FewNotBound.lean
# Few NOT gates: the bound function Step 1 of the few-NOT build: the recursive bound `fewNotBound m q s b K`, its two unfolding equations, the two facts about a maximum taken by a right fold over `List.range r`, and two sanity values.

### PEqualNP/MetaComplexity/Helpers/FewNotFamily.lean
# Few NOT gates: re-indexing the sets of a family that miss a given set Step 3 of the few-NOT build plan. The sets of a family `S : Fin m → Finset (Fin n)` that are disjoint from a set `y` are re-indexed by `Fin m'`, with `m'` their number, through an injective map whose image is exactly those indices. Set sizes and pairwise intersection bounds pass to the re-indexed family.

### PEqualNP/MetaComplexity/Helpers/FewNotPlan.lean
# The few-NOT conditional: the plan module Unverified, a conjecture on paper until a checker accepts a row. This file fixes the vocabulary and the interfaces of the build, states one Prop per piece, and proves the assembly: the pieces imply the recorded plane form of the conditional, through a GENERAL family (sets of `d` points, two sharing at most one point, a kill bound `kappa`). Recorded statements appear here verbatim as Props and are only ever hypotheses, never imported or proved: L-meta-270 (`H270`), L-meta-669 (`H669`), L-meta-708 (`PSub`), L-meta-709 (`PSplit`), L-meta-713 (`H713`). Th

### PEqualNP/MetaComplexity/Helpers/FewNotSplit.lean
# Few NOT gates: splitting at the first NOT gate Step 4 of the few-NOT build plan, generalizing `on1_split` (at most one NOT gate) to at most `s` NOT gates, counted by indices: a map `ι : Fin s → Fin gates.length` whose image covers every index holding a NOT gate (the form used by the few-NOT statement, since `GateOp` has no decidable equality). A gate list of AND, OR and NOT gates of fan-in at most two either has no NOT gate, or is `pre ++ NOT ins :: post` with `pre` free of NOT gates; then `1 ≤ s`, and replacing the NOT gate in place by `AND []` or by `OR []` keeps the gate condition and lea

### PEqualNP/MetaComplexity/Helpers/FewNotStep.lean
# The few-NOT conditional: the step `PStepG` Unverified, a conjecture on paper until a checker accepts a row. From the split `PSplitS` (a hypothesis, never proved here), the general claim at `s` NOT gates gives the claim at `s + 1`. Fix `j ≤ K` (no bound by `d` is used). Either the circuit has at most `s` NOT gates (the claim at `s` on the window at `j ≤ K`), or it has a first NOT gate after an AND/OR prefix. If some input of the window at `j` makes the wire read by that NOT true, its true set `y'` is a new base: on the window above `y'` the wire is true (monotone), the NOT is replaced in plac

### PEqualNP/MetaComplexity/Helpers/FlagCore.lean
# The flag rewiring of a one-dirty-AND circuit `Flag` fixes the two operands of `g` on opposite sides, with their one partner vertex each (`zz 0`, `zz 1`) and no AND whose partners hold both. `core`: delete `g`; an AND reading `g` with `zz i` among its partners becomes the star `x (zz i) AND (the other operand of g)`, any other AND reading `g` is zeroed, and an OR reading `g` is fed `Mode i` of its type `i` (its variables lie on the side of the other operand): a star gate, the other operand, or one vertex. Where the modes are valid, keep the edges of `g` off the corner, and the corner is kept,

### PEqualNP/MetaComplexity/Helpers/FlagMode.lean
# The modes of the flag rewiring `mode`: for each operand of `g` there is a valid feed keeping the edges off the corner, and the corner too unless it is one vertex and no AND reading `g` has `zz i` among its partners. `flag_lt`: the flag case.

### PEqualNP/MetaComplexity/Helpers/FoldCircuit.lean
# Redirecting or zeroing operands of an `IsAO2` circuit `ρ i b` is the new source of operand `b` of gate `i` (`srcOf n w` keeps wire `w`, `none` is the constant false). The gates outside `K` are dropped. `redirect_lt`: if at every input where `F` is false some super-solution of the rewired gate equations is false at the output, and at every edge some sub-solution is true there, and some gate is dropped or zeroed, then `F` has a strictly smaller `IsAO2` circuit. `super_of_le`: the old gate values are a super-solution where every new operand is at most the old one. `adj_of_AO`: a circuit computi

### PEqualNP/MetaComplexity/Helpers/FoldProg.lean
# Folding a rewired AND/OR circuit to an `IsAO2` circuit A PROGRAM has gates indexed by a type `ι`, each an AND or an OR of two SOURCES; a source is the constant false (`none`), an input variable or another gate. A `rank` makes it acyclic, `K` is a set of gates closed under operands. The values `v` solve the gate equations on `K` (`Sol`). * `fold_prog`: such a program, true at its output on the all-ones input, is an `IsAO2` circuit with at most one gate per gate of `K` having both operands true at the all-ones input (a gate with a false operand folds). * `sol_exists`: the gate equations have a

### PEqualNP/MetaComplexity/Helpers/ForestBound.lean
# The edge function of a forest with free OR-inputs Helper for `L-meta-104` (proofs only, no statement may use it). For a graph `G` on `Fin n` and a set `A` of inputs, `F G A x` is true when some input of `A` is true or both ends of some edge are true. Claim `Q`: if `G` is acyclic, no edge has an end in `A`, every vertex cover of `G` has at least `k` vertices and `F G A` is not constant, then every circuit has at least `|A| + |E| + k - 1` gates. Induction on the number of edges, at a good leaf of `forest_good_leaf`: fixing the leaf `l` to false deletes the edge `lp`; fixing it to true turns `p

### PEqualNP/MetaComplexity/Helpers/ForestElim.lean
# One-gate elimination at any input, the arity kept Helper for `L-meta-104` (proofs only, no statement may use it). The one-gate elimination `gate_elim` of `Elim.lean` fixes the last input; renaming the inputs by a transposition moves any input to the last place, as `gate_elim_at` of `PermInputs.lean` does for two gates.

### PEqualNP/MetaComplexity/Helpers/ForestGraph.lean
# A good leaf in a finite forest Helper for `L-meta-104` (proofs only, no statement may use it). A finite acyclic graph with an edge has a leaf `l` with neighbour `p` such that either every neighbour of `p` is `l` or one other vertex `q`, or `p` has a second leaf neighbour `l' ≠ l`. Proof: take a longest path `l, p, ...`. Every neighbour of `l` lies on it, so it is `p`. A neighbour `w` of `p` off the path is a leaf: a neighbour `u ≠ p` of `w` would give the longer path `u, w, p, ...`.

### PEqualNP/MetaComplexity/Helpers/Format.lean
# The format of a witness for partial MCSP, checked by finite-state transducers Helper for "partial MCSP is in NP". A witness is a string over `Sym`: a list of rows, each row being input bits (bare `A` for `true`, bare `O` for `false`), then the gates of a circuit with every operand a reference, then the output reference, then a table entry. * `WRow`, `encW`, `encWs`: rows as data and their code, equal to `encState` of `initRow` (`encWs_eq_encState`). * `inc`, `bitsL`: the binary counter on the input bits. * The transducers `neutStr`, `headStr`, `tailStr`, `tabStr`, `gatesStr`, `succStr` on th

### PEqualNP/MetaComplexity/Helpers/Guard965.lean
# The guard lemma (L-meta-965), circuit pieces; conjecture until checked

### PEqualNP/MetaComplexity/Helpers/Guard965Main.lean
# The guard lemma (L-meta-965): the count; conjecture until checked The guard circuit of `Guard965` (the original gates, a copy with every line fixed to the set `Wz`, one AND per product and an OR chain) has line-degree at most 1 and is true only where a point off the lines of `Wz` and an incident line are on. It is pruned (card 07) and transposed (recorded L-meta-738); the coefficient of each line, with the points on lines of `Wz` fixed off (recorded L-meta-669), is counted by the recorded L-meta-782 with `k` the number of points.

### PEqualNP/MetaComplexity/Helpers/Guard985.lean
# The symmetric guard lemma (L-meta-985), conjecture until checked Two copies of one AND/OR circuit with some inputs fixed (the substitution of card 04 of the line-degree-3 chain, gate by gate), the second copy placed after the first with its gate wires renamed, then a tail of `2 J` gates: for each pair an AND of the two chosen wires, one read in each copy, and an OR chain over the pairs. The result is fed to the checked count at line-degree 2 for a circuit below the incidence function.

### PEqualNP/MetaComplexity/Helpers/Hardwire.lean
# Hardwiring inputs Helper for `L-meta-018`. The last `k` inputs of a circuit on `n + k` inputs are fixed to constants, one at a time, by the pass of `Elim.lean`. Fixing one input never adds a gate, except that a restriction that is constantly `true` needs one gate (an AND of nothing).

### PEqualNP/MetaComplexity/Helpers/Hierarchy.lean
# Circuit size hierarchy Helper for `L-meta-004`. Adding one minterm to a function costs `2 * n + 2` gates: one literal gate per input, a chain of AND gates, and one OR gate. Walking from the constant false to a hard function one minterm at a time, the first function that leaves size `s` has size at most `s + 2 * n + 2`.

### PEqualNP/MetaComplexity/Helpers/HittingSet.lean
# Hitting sets and circuits that separate the zero input from indicators Helper for `L-meta-015`. A circuit that is false on the all-false input and true on the indicator of every set of a family reads a hitting set of the family: the support of its output wire. Conversely the OR of the inputs in a hitting set `H` is such a circuit, with `|H| - 1` gates.

### PEqualNP/MetaComplexity/Helpers/HonestFactor.lean
# Honest factor If a point-only monotone function `Λ` AND a list `r` of monotone functions is true only at inputs where an incident point and line are both on, and is true at the input with exactly point `p` and line `w` on, then `r` is nonempty and some member is honest at `p`: false at `p` alone, and true at `p` plus a line `u` only when `I p u`. Proof: if no member is honest, the input with `p` and every line `u` with `¬ I p u` on makes every member true (monotonicity), and `Λ` true (same points as the edge input), yet carries no incident pair.

### PEqualNP/MetaComplexity/Helpers/L559Up.lean
# Upper bound for the edge function with extra variables, in the environment of L-meta-204 Helper (proofs only) for `L559`. The modules `Helpers.OrChain`, `Helpers.EdgeUpper` and the graph part of `Helpers.ForestPassenger` cannot be imported next to `L204`: `Helpers.OrChain` and `Helpers.Parity3` both declare `PEqualNP.MetaComplexity.Helpers.getD_ofFn`. Their proofs are copied here unchanged into a namespace of their own, with that one lemma renamed `orc_getD_ofFn`.

### PEqualNP/MetaComplexity/Helpers/LadderDual.lean
# The ladder, step 4: the De Morgan dual of an AND/OR list Unverified, a conjecture until a checker accepts a row (hub row L-meta-1048, build plan step 4). For a list of AND/OR gates on `n` inputs, the dual is built gate by gate. At gate position `k` the wires `0 .. W - 1` exist, `W = n + k`, and a read at or beyond `W` reads `false`: * an AND gate with a read at or beyond `W` is constant false; its dual is `AND []` (true); * any other AND gate becomes an OR gate with the same reads; * an OR gate becomes an AND gate of its reads below `W` (the dropped reads were `false`). Then every wire below

### PEqualNP/MetaComplexity/Helpers/LadderFreeze.lean
# The ladder, steps 1 and 2: freeze the NOT gates; the pieces are convex Pieces of the build plan of row L-meta-1048 (the ladder), unverified until a checker accepts. A list `gates` of AND, OR, NOT gates, with an index map `ι : Fin t → Fin gates.length` that covers every NOT gate, and a pattern `e : Fin t → Bool`. The piece `P_e` is the set of inputs `x` on which the wire of gate `ι j` carries `e j` for every `j`. Step 1 (`lf_freeze`): replace in place each gate at an index `ι j` by `AND []` if `e j`, else by `OR []` (the first `j` with that index decides). Same length, AND/OR of fan-in at mos

### PEqualNP/MetaComplexity/Helpers/LadderGlue.lean
# The ladder (row L-meta-1049): the glue Unverified, a conjecture until a checker accepts a row. The five Props of the plan module (`lp_PFreeze`, `lp_PConvex`, `lp_PDual`, `lp_PRun`, `lp_PCost`) from the pieces built in `LadderFreeze`, `LadderDual` and `LadderRun`. The gaps are phrasing: `Circuit.eval` is the wire list read at the output, and the wire list does not depend on the output; `Disjoint` against an empty intersection; the run argument's break set is taken from the proof of `lr_runs_le`.

### PEqualNP/MetaComplexity/Helpers/LadderOrd.lean
# The ladder for every plane order: the order conditional for the closed form Unverified, a conjecture until a checker accepts a row. If the recorded statement of L-meta-1358 holds, and the pure arithmetic bound `q * (q * (q + 1 - 2 ^ s) / 2 ^ (s + 1)) ≤ G s 0 N` holds for the recursion `G` of that statement, then every fan-in-two AND/OR/NOT list with at most `s` NOT gates computing all line-ORs of a projective plane of order `q ≥ 2` has at least `q * (q * (q + 1 - 2 ^ s) / 2 ^ (s + 1))` gates. The recursion is built by `Nat.rec`, so its two equations hold by `rfl`.

### PEqualNP/MetaComplexity/Helpers/LadderPlan.lean
# The ladder (row L-meta-1048): the plan module Unverified, a conjecture until a checker accepts a row. The build plan (the build plan) splits the proof into seven steps. This file states steps 1, 2 (`lp_PFreeze`, `lp_PConvex`), 4 (`lp_PDual`), 3 and 6 (`lp_PRun`, `lp_PCost`) as Props, proves step 5 (`lp_interval`, from the checked rows L-meta-1041 and L-meta-681) and step 7 (`lp_assembly`) from them. Every Prop is written with no local definitions, so a proof of it may restate it verbatim.

### PEqualNP/MetaComplexity/Helpers/LadderRun.lean
# Ladder, steps 3 and 6 (hub row L-meta-1048): the run argument and the chain costs Conjecture until checked. Mathlib only. * `lr_runs_le` (step 3): a map from the levels `0 .. M-1` to `Fin t → Bool` whose fibres are intervals bounds the minimum over cuts (written exactly as in the row's term) by any bound that holds on every pair of levels with the same image. * `lr_chain_cost` (step 6): for the plane and chain of the row, levels `u ≤ v < h + 3` (`lr_level`: 0 the empty set, `1 .. h+1` the chain sets, `h + 2` all points), the sum over lines missing level `u` and meeting level `v` in at least 

### PEqualNP/MetaComplexity/Helpers/LeafBound.lean
# Helpers for L-meta-3145: the leaf bound of a core For a core `j` of an `IsAO2` circuit, the input wires read by the gates of the cone of `j` give a vertex set holding both ends of every edge `j` accepts, of size at most the number of gates of the cone. The count: the `2m` operand slots of the `m` cone gates name every cone gate but `j` and every read input, so at most `m + 1` inputs are read, with `m + 1` only if no wire is named by two slots; in that case two operands of a cone gate never reach a common wire, every count vector at cap 1 has entries at most 1, and `j` is READ-1 on each pair 

### PEqualNP/MetaComplexity/Helpers/LgpEncode.lean
# Sanity lemmas for the encoding of last-gate instances About `PEqualNP.Defs.MetaComplexityLgp`: the encoding `encodeLgp` is injective and at least as long as the number of inputs plus the number of gates; the two sides of the promise are disjoint and both inhabited; a test as in `LgpInP` decides minimality on near-minimal circuits.

### PEqualNP/MetaComplexity/Helpers/LgpSanity.lean
# Sanity of the last-gate problem: helpers Helpers for `L-meta-095` to `L-meta-098`: the dead gate (an OR of no wires, the constant `false`) appended to a minimal circuit gives a no instance with no side condition, since a wire that does not exist reads `false` as well; and the AND of two inputs has minimal size `1`.

### PEqualNP/MetaComplexity/Helpers/Lift.lean
# Helpers for L-meta-2604 (the implicant lift) The fold inside `Circuit.wires`, run from an arbitrary wire list: it only appends, one value per gate, so a wire that already exists keeps its value.

### PEqualNP/MetaComplexity/Helpers/LiftFix.lean
# Helpers for L-meta-2715 (the implicant lift iterated to a fixed point) * `foldl_set_equiv`: replacing a gate by one with the same value on every wire list keeps the wires. * `del n k u E`: delete gate `k` of `E`, redirecting every read of wire `n + k` to `u` and shifting every wire above it down by one. If gate `k` always equals wire `u` (`u < n + k`), the function is kept (`del_fun`).

### PEqualNP/MetaComplexity/Helpers/LiftFixMain.lean
# Helpers for L-meta-2715: one lift step and the iteration `lift_step`: an OR gate `k` outside a closed OR set `T` reading a satisfiable wire `t` that implies the output is removed: gate `k` is set to `OR [u, t]`, the lift L2604 makes it `OR [u]` and adds the output `OR [old output, t]`, and the copy `OR [u]` is deleted. Same size, same function, and `T` (renamed) plus the new output is again closed, one larger. `main` iterates on `2 * size - |T|`.

### PEqualNP/MetaComplexity/Helpers/LineDeg3All.lean
# The combined line-degree-3 bound from the diagonal lemma (helper for L-meta-1341) Normal form (L1017), then each incident pair at its one-point-one-line input is counted by one of L963 (the lower part `r`), L965 and L985 (guard lemmas at the empty line set), or the diagonal hypothesis; then the arithmetic.

### PEqualNP/MetaComplexity/Helpers/LineDeg3Below.lean
# The line-degree-3 bound for a circuit only below the incidence function (helper for L-meta-1380) The checked proof of L-meta-1341 (`Ld3c.ld3c_main`) with the iff weakened to its forward half; the backward use (D is true at the pair's two-hot input) is the new acceptance clause of the count.

### PEqualNP/MetaComplexity/Helpers/LineDegTest.lean
# The test lemma for line-degree (helper for L-meta-629) An AND/OR circuit of line-degree at most `D` that is true on every edge input and false on every input "a set `S` of at most `D` lines plus all points adjacent to no line of `S`" computes the edge function. Proof: monotonicity of the wires, and the invariant that a true wire of degree `d` at `x` stays true at `x` with all but at most `d` of its true lines switched off.

### PEqualNP/MetaComplexity/Helpers/LiveSize.lean
# Helpers for L-meta-3312: a circuit with its dead gates deleted has the live size * `cone_iff`: `InCone n C i j` is the transitive closure of the one-step read relation `RR`. * `unread_last`: the last gate outside `liveGates` is read by no gate and is not the output. * `delU`: deleting such a gate (set it to `AND [0, 0]`, then `LiftFix.del`); it keeps `IsAO2`, the output value, and the live size, and drops the size by one.

### PEqualNP/MetaComplexity/Helpers/LocalClose.lean
# The asymptotic form of the local reduction chain Helper for `L-meta-033`. With `q ^ b ≤ n ^ a`, `2 a < b`, lengths at most `n ^ c + c` and `B = q (log n + 1) ^ c`, the inequality of the finite form (`LocalFinite.finite`) fails for large `n`. The arithmetic is crude: with `l = log n + 1`, the right side is at most `2 ^ (4 (c + 3) l B)`, and `(16 c + 55) q ^ 2 l ^ (c + 1) ≤ n` puts the exponent on the left above that.

### PEqualNP/MetaComplexity/Helpers/LocalConstruct.lean
# A local reduction of parity to partial MCSP Helper for `L-meta-035`. With `m + 1` blocks of at most `q` input bits each and `y i` the parity of block `i`, the reduction writes a hitting set instance on `2 * (m + 1)` points. The point `pt m i b` reads "the parity of `y 0, ..., y i` is `b`". The family `fam m y` has * the pair `{pt m i false, pt m i true}` for every `i ≤ m`; * the singleton `{pt m m true}`; * the singleton `{pt m 0 (y 0)}`; * for `i < m` and a bit `b`, the pair `{pt m i b, pt m (i + 1) (xor (!b) (y (i + 1)))}`. A hitting set with at most `m + 1` points takes one point of each 

### PEqualNP/MetaComplexity/Helpers/LocalCore.lean
# The core of the local reduction chain Helper for `L-meta-030`. A `q`-local map that reduces parity on `n` bits to partial MCSP sends the all-false input to a well-formed instance that is not a member and whose size field is large. The proof is conditional on two statements, taken here as hypotheses: the depth-3 parity bound (`L-meta-028`) and well-formedness at the all-false input (`L-meta-029`). The argument: fix to `false` the at most `3 q` input positions that certify the length of the output and its separator bit on the all-false input. On that subcube every output has the same length an

### PEqualNP/MetaComplexity/Helpers/LocalCoreWf.lean
# The core of the local reduction chain, with well-formedness given Helper for `L-meta-036`. The argument of `LocalCore.core_of`, started from any decomposition of the image of the all-false input as an instance instead of from the lemma that produces one. The only numeric hypothesis left is `3 q < n`: after fixing at most `3 q` input positions the subcube still has a free position.

### PEqualNP/MetaComplexity/Helpers/LocalFinite.lean
# The finite form of the local reduction chain Helper for `L-meta-032`. If the table on the all-false input has a consistent circuit of size `B`, the size field there is below `B`, and the bound of the core lemma becomes an inequality in `n`, `q`, `M`, `B` alone.

### PEqualNP/MetaComplexity/Helpers/LocalFormat.lean
# The instance format of partial MCSP is a local condition Helper for the local reduction chain. An instance of partial MCSP is `replicate s true ++ false :: encodePartial T`. For a fixed separator position `s`, being of this shape is a conjunction of conditions each on at most two positions of the word (`formed_iff`), so its failure is witnessed by two positions (`not_formed_witness`). For a `QueryLocal` map this turns into certificates on the input side: * `cert_bit`, `cert_two`: one or two output positions are fixed by `q` or `2 * q` inputs; * `cert_false`: "output position `j` is `false`" 

### PEqualNP/MetaComplexity/Helpers/LocalHard.lean
# Hard tables from local reductions of parity Corollaries of `LocalCoreWf.core_wf` (`L-meta-036`). * `translate`: the conclusion of `core_wf` holds at every input of even weight, not only at the all-false input. Apply `core_wf` to the map `x ↦ w (x xor z)`. * `size_bound`, `size_bound_even`, `linear_bound`: the counting inequality solved for the size bound `s`, in closed form: `(n - 3 q) / (4 q) < (2 s + 3) (log2 M + 3) + log2 q`. The patching lemma (partial circuit size is Lipschitz in the number of changed entries) is in `LocalHardPatch`; it uses no locality.

### PEqualNP/MetaComplexity/Helpers/LocalHardIdx.lean
# The patching lemma, with the changed entries counted by position `LocalHardPatch.lipschitz` counts the changed entries over the inputs. Here they are counted over the positions below `2 ^ n'` of the two tables. It is a separate file because it needs `Columns` (`tableIndex` is injective and below `2 ^ n'`).

### PEqualNP/MetaComplexity/Helpers/LocalHardPatch.lean
# Patching a circuit at a few points Helper for the hard-table corollaries of the local reduction chain. Changing the value of a function at one point costs at most `2 n + 2` gates on `n` inputs: a chain of `2 n + 1` gates computes the indicator of the point (or its complement) from the input wires, and one more gate combines it with the old output. Hence the least size of a circuit consistent with a partial truth table changes by at most `2 n + 2` per changed entry. No locality is involved. The constant `2 n` would be false at `n = 0`: the constant `true` costs one gate.

### PEqualNP/MetaComplexity/Helpers/LocalLinear.lean
# A 1-local reduction of parity to partial MCSP has a table about as long as its input, or a small size bound Helper for `L-meta-049`. In a 1-local reduction of parity on `n` bits to partial MCSP of fixed format (size bound `s`, tables of length `N = 2 ^ n'`): `n ≤ N`, and `s < 1 + (N - n + 1) * (n' + 3)`. A table entry, as a function of the input, is constant or follows exactly one input position (`entry_all`, `entry_one`). Every input position is followed by some entry, or flipping it would not change the instance (`reads`). Take an input `x0` whose table has the fewest entries `some true`. 

### PEqualNP/MetaComplexity/Helpers/LocalMajority.lean
# Every table of a 1-local reduction of parity to partial MCSP is easy Helper for `L-meta-041`. In a 1-local reduction of parity to partial MCSP of fixed format, on at least three input bits, EVERY input (odd or even) has a function of circuit size at most `3 * s + 4` consistent with its table. An odd input has a witness of size `s` (the reduction). For an even input `x`, flip one of three positions: the three neighbours are odd and have witnesses of size `s`. A table entry that is defined at `x` keeps its value at two of the three neighbours at least (`two_change`: an entry cannot change alon

### PEqualNP/MetaComplexity/Helpers/LocalMajorityQ.lean
# Every table of a q-local reduction of parity to partial MCSP is easy Helper for `L-meta-043`. In a `q`-local reduction of parity to partial MCSP of fixed format, on at least `m = 4 * q + 1` input bits, EVERY input (odd or even) has a function of circuit size at most `m * s + 3 * m ^ 2` consistent with its table. An odd input has a witness of size `s` (the reduction). For an even input `x`, flip one of the first `m` positions: the `m` neighbours are odd and have witnesses of size `s`. A table entry defined at `x` is written with two output positions, each fixed by at most `q` input positions;

### PEqualNP/MetaComplexity/Helpers/LocalPrice.lean
# The price of a local reduction of parity: an explicit hard function Helper module (proofs only, no statement may use it). Built on `LocalCoreWf.core_wf` (L-meta-036) and on the zero completion of `ZeroCompletion`. A `q`-local map that reduces parity on `n` bits to partial MCSP, with outputs of length at most `M`, sends the all-false input to an instance `(s, T)`. Three forms of the same fact: * `zero_table_hard`: the completion of `T` by `false` (a total function on `n'` variables) has no circuit of size `s`, and `s` obeys the closed inequality `(n - 3 q) / (4 q) < (2 s + 3) (log2 M + 3) + l

### PEqualNP/MetaComplexity/Helpers/LocalPriceBit.lean
# The bit language of a polynomial-time table producer Helper module (proofs only, no statement may use it). The machine half of the uniform price of a local reduction (`LocalPrice.price_uniform` takes the statement proved here as a hypothesis; the two modules sit on the two sides of the `Counting` / `Columns` import clash). For a polynomial-time map `r` and an exponent `k`, one language in EXP answers, on the input `i ++ c` with `c` a code of `x` of length `2 |x| + 1`, whether entry `i` of the partial table written by `r` on the exponentially padded input `1 ^ (2 ^ (|x| ^ k) + k) 0 x` is defi

### PEqualNP/MetaComplexity/Helpers/LocalPriceU.lean
# The price of a uniform local reduction of parity, in one statement `LocalPrice.price_uniform` applied to `LocalPriceBit.bit_language`.

### PEqualNP/MetaComplexity/Helpers/LocalPrivate.lean
# Private witnesses in a 1-local reduction of parity to partial MCSP Helper for `L-meta-038`. A map of fixed format every output position of which has certificate complexity at most one, and which reduces parity to partial MCSP, gives every odd input a function of small circuit size consistent with its own table and with the table of no other input. The point that needs care: a table entry is written with two output positions (a "defined" bit and a value bit), and the two could follow different input bits. Because every output is a code, the pair `false, true` occurs at no input, and with cert

### PEqualNP/MetaComplexity/Helpers/LocalPrivate2.lean
# Private witnesses, sharpened Sharpenings of `L-meta-038` (private witnesses in a 1-local reduction of parity to partial MCSP of fixed format). * `private_var`: the format may vary with the input. Every odd input has a small function consistent with its own table and with the table of no other input of the same format. `private_witness` (the statement of `L-meta-038`) is the case of a constant format. * `count`, `count_explicit`: a 1-local reduction of parity on `n` bits of fixed format needs `2 ^ (n - 1)` functions of circuit size at most `s` on `n'` inputs. * `not_private_two`: the statemen

### PEqualNP/MetaComplexity/Helpers/LocalWitness.lean
# The hypotheses of the lemmas on local reductions are satisfiable Witness lemmas for `L-meta-036`, `L-meta-038` and `L-meta-044`. The construction of `L-meta-035` (`LocalConstruct.main`) is restated with its instance format exposed, and its instances are packaged in the shape of the hypotheses of those lemmas. * `fixed_format` (W1): for `0 < n` and `0 < q` there is a `q`-local reduction of parity on `n` bits to partial MCSP all of whose outputs are instances of ONE format: size bound `(n + q - 1) / q - 1` and a partial table on `2 * ((n + q - 1) / q)` variables. * `local_one_witness` (W2): th

### PEqualNP/MetaComplexity/Helpers/LocAssemble.lean
# The row of `L-meta-115` from its last two pieces Every piece of `LocPlan` except `PLast` and `PFC` is proved in the `Loc*` modules; this module feeds them to the assembly, so the row follows from those two.

### PEqualNP/MetaComplexity/Helpers/LocCellA.lean
# Cell A of the case table (`L-meta-115`): the reader of `x_s` is an OR gate `PCellA_proof`: in a counterexample at a run, the single reader `qs` of the input `s` is an OR gate. If it were `AND(s, w)`: `w` is true at `e_a` and `e_t` (A0), so `w` is a gate; if `qs` is its only reader, three gates go at `x_s := 0` (A1); else a second reader `R'` of `w` and the reader `qt` of `t` give four aliases at `x_t := 1` (A2), unless `qt` is `w`; then `w = OR(t, w')` and either four aliases at `x_a := 1` or `w' = a` and the circuit ignores `x_a` on `{x_t = 1}` (A3). Paper: `routes/lifting/lgp/FO1-monotone-

### PEqualNP/MetaComplexity/Helpers/LocClean.lean
# Local class: cleaning tools that keep NOT-freeness Builder file of `L-meta-115` for the pieces `ToolOfClean`, `ToolLeast`, `ToolRestrict` and `ToolSnoc` of `LocPlan.lean`. The simplifier `elim` of `Elim.lean` emits an AND gate only from an AND gate and an OR gate only from an OR gate (`simplify_op`), so the pass of a list with no NOT gate has no NOT gate (`elim_mono`). The checked lemmas `Parity3.clean_of`, `Readers.save` and `PermInputs.relabel_size` hide the circuit behind an existential, so their proofs are restated here with NOT-freeness carried along.

### PEqualNP/MetaComplexity/Helpers/LocDrop5.lean
# Local class: the drop at `x_v := 1` beside a vertex with two further neighbours Sibling of `ToolDrop1` (plan `LocPlan.lean`, proof `LocRes.lean`): `v` has neighbours exactly `u1`, `u2`; `u1` has at most two further neighbours, `u2` at most one. Then at most five edges meet `{v, u1, u2}`, the free set grows by `|{u1, u2}|`, and the cover number falls by at most `|{u1, u2}|`, so the potential `Phi1` drops by at most 5. No hypothesis `u1 ≠ u2` is needed. Paper: the direct form of the run-of-four argument, its drop tool (P1).

### PEqualNP/MetaComplexity/Helpers/LocFan.lean
# Local class, fan-out cells (`L-meta-115`): PFanLow, PFanTwo, ToolCons, PReadFew, PReadTwo Builder b7 of the plan `LocPlan.lean`. Each piece is proved from the tools it needs, taken as explicit hypotheses (their statements are fixed in `LocPlan.lean`). Every death counted here is an ALIAS on the subcube: a gate reading a wire that is constant `c` on the subcube is equal there to that wire or to its other operand. No orphan is used. The removal is `ToolRemoval`; the count is refuted by `ToolPay0` or `ToolPay1`. Paper: `routes/lifting/lgp/FO1-monotone-direct.md` sections 3 and 5; planner's note

### PEqualNP/MetaComplexity/Helpers/LocFinal.lean
# The row of `L-meta-115` All sixteen pieces of `LocPlan` are proved; this module applies the assembly.

### PEqualNP/MetaComplexity/Helpers/LocFree.lean
# Monotone local-class bound (`L-meta-115`): base, free steps, and the pay tools Builder file of the plan `LocPlan.lean`. Proves the pieces `PBase`, `PS1`, `PTwin`, `PLeafLow` and the tools `ToolPay0`, `ToolPay1`, `ToolPayPair`, each from the first-wave tools it needs (taken as explicit hypotheses, statements fixed in `LocPlan.lean`). The free steps follow `ForestBound.claimQ` with `HasMonoSize` in place of `HasCircuitSize`: instead of the full-basis gate elimination, a reader of the fixed input is an alias of an earlier wire on the subcube, so `ToolRemoval` drops it, `ToolRestrict` gives a ci

### PEqualNP/MetaComplexity/Helpers/LocGraph.lean
# Local class, graph layer: the class, covers, the potential, deep vertices, runs Shared definitions of the last-gate line on graphs with long threads (`L-meta-115` and the full-basis bound on the same graphs). Proofs only use them; no statement of a row does. The function is `Forest.F G A` of `ForestBound.lean` (some input of `A` is true, or both ends of some edge are true) and covers are `Forest.Cov`. The arity is fixed: a restriction deletes edges (`delV`), never vertices.

### PEqualNP/MetaComplexity/Helpers/LocLast.lean
# Monotone local-class bound (`L-meta-115`): the last cell and Theorem FC Pieces `PLast` and `PFC` of `LocPlan.lean`. Tools of other builders are taken as explicit hypotheses. Paper: `routes/lifting/lgp/FO1-monotone-direct.md` section 5 (LAST CELL) and section 6.

### PEqualNP/MetaComplexity/Helpers/LocModel.lean
# Local class, model layer: circuits without NOT gates, least circuits, readers, removal Shared definitions of the last-gate line on graphs with long threads (`L-meta-115` and the full-basis bound on the same graphs). Proofs only use them; no statement of a row does. Each notion is basis-neutral where it can be: the condition "no NOT gate" is the separate predicate `NotFree`, and `LeastIn Q` is a least clean gate list inside any class `Q` of gate lists (`Q = NotFree` for monotone circuits, `Q = fun _ => True` for the full basis). Wires, values and clean lists are those of `Parity3.lean` and `P

### PEqualNP/MetaComplexity/Helpers/LocPlan.lean
# Monotone local-class bound (`L-meta-115`): the plan, reduced to named pieces Plan module of the last-gate line. Every piece below is a closed `Prop` (NOT proved here); the assemblies `fan_of_pieces`, `step_of_pieces`, `main_of_pieces` and `loc_of_pieces` are proved. Target: `RowStmt`, the statement of `L-meta-115`. Paper: `routes/lifting/lgp/g97-local-class.md` (Theorem LOC) and the proof sheet `routes/lifting/lgp/FO1-monotone-direct.md` (sections 0 to 7, holes H1 to H9 of section 9), with `gadv32-class.md` (free steps), `gadv33-fanout2.md` (FO2), `gadv31-direct.md` (case table), `gadv27-FC.

### PEqualNP/MetaComplexity/Helpers/LocReadOne.lean
# Local class: the cells B1-AND and B1-OR (a single reader of `e_t`) Proofs of the pieces `PReadOneAnd` and `PReadOneOr` of `LocPlan.lean`, from the tools `ToolProp`, `ToolMono`, `ToolCons`, `ToolPay1`, `ToolRemoval`, `ToolLive` and `ToolNoAlias` (taken as hypotheses). Paper: `routes/lifting/lgp/FO1-monotone-direct.md`, section 5, cells B1, B1-AND, B1-OR and the SHORTCUT. Route. Both cells reach an AND gate `q = AND(c, y)` through which alone `x_t` reaches the output (`q = r` in B1-AND; `q` the reader of `r = OR(e_t, z)` in B1-OR, the other shapes paying at `x_t := 1`). Then `flip` gives `y(e_

### PEqualNP/MetaComplexity/Helpers/LocRemoval.lean
# Local class: the removal lemma and its two consequences Pieces `ToolRemoval`, `ToolNoAlias` and `ToolLive` of `LocPlan.lean` (row `L-meta-115`). The removal of a set `S` of aliases and orphans is done in one pass. The wire map `rmap` sends an input to itself, an alias to the image of its target, and a kept gate `p` to `m + cnt p`, where `cnt p` is the number of kept gates below `p`. The new list `build` holds the kept gates in order, each with its inputs mapped by `rmap`. Every kept gate reads only wires that are not orphans (an orphan is read only inside `S`), and the target of an alias is 

### PEqualNP/MetaComplexity/Helpers/LocRes.lean
# Local class: residuals of `F` and the drops of the potential (`L-meta-115`, builder B4) Proofs of the plan pieces `ToolRes0`, `ToolRes1`, `ToolResA`, `ToolResPair` (the function `F G A` with inputs fixed is again of the class) and `ToolDrop0`, `ToolDrop1`, `ToolDropPair` (the potential `Phi1` drops by at most 3, 4, 5 under those residuals, and the edge count drops). Paper: `routes/lifting/lgp/FO1-monotone-direct.md` E0 to E2, `gadv32-class.md` S1.

### PEqualNP/MetaComplexity/Helpers/LocStruct.lean
# Local class, graph pieces: closure under subgraphs and the structure lemma Proofs of `PClosure` and `PStructure` of `LocPlan.lean`. Paper: `routes/lifting/lgp/g97-local-class.md` sections 1 and 3. The structure lemma walks from a branch vertex `u` (or, if there is no branch vertex, from an end of an edge) through vertices with exactly two neighbours. A thread is a path `x ... u` whose vertices other than `u` have exactly two neighbours; a longest thread has length at least six, since the other neighbour of its first vertex is `u` (a cycle, length at least 9), a branch vertex (distance at lea

### PEqualNP/MetaComplexity/Helpers/LocWires.lean
# Local class, wire tools: monotone values, propagation, Lemma U, Lemma 2 (first half), Lemma 1(a) Proofs of the tier 2 pieces `ToolMono`, `ToolZero`, `ToolProp`, `ToolU`, `ToolLower` and `ToolLemma1a` of `LocPlan.lean` (row `L-meta-115`). None needs another piece.

### PEqualNP/MetaComplexity/Helpers/LogicRows.lean
# Logic rows of the last-gate reduction Proofs of rows L-meta-352, L-meta-376 and L-meta-388. Each is conditional: the circuit lower bound and the cover upper bound come in as hypotheses, so the proofs are logic over the root definitions of `SAT`, `HasCircuitSize`, `IsMinimalCircuit`, `NearMinimal`, `LgpYes` and `LgpNo`.

### PEqualNP/MetaComplexity/Helpers/LowerPart.lean
# The structure of a normal-form circuit with one dirty AND `OneDirty G C g` bundles the hypotheses of the one-dirty-AND case rows: `C` is an `IsAO2` circuit for the edge function `F`, lift-fixed, no AND reads a wire below `F`, every gate lies in the output's cone, and `g` is its one AND not below `F`. A wire is LOW when it is not below `F`. * `val_low`: a low wire is an OR of variables, or that OR `g`. `opnd_val`: an operand of `g` is an OR of variables. `reach_le`: `g` is below every wire that reaches it. * `low_opnd`: operands of low gates are low. `low_and`: the only low AND is `g`. `below

### PEqualNP/MetaComplexity/Helpers/LowerPart2.lean
# More on normal-form circuits with one dirty AND `reach_trans`, `above_and` (every low gate is under an operand of an AND, through ORs), `dup_lt` (a gate with the function of an earlier wire can go), `PZ` (partner vertices) and its adjacency facts.

### PEqualNP/MetaComplexity/Helpers/LowMergeCases.lean
# One wire: a low wire's alive set carries one label, or it is a low merge and carries two The case analysis of the paper's facts F1 to F3 on the kinds of wire.

### PEqualNP/MetaComplexity/Helpers/LowMergeFacts.lean
# Facts F1 to F3 on the restricted inputs at one line `V C w g pts` is the value of wire `g` on the restricted input at line `w` with points `pts`.

### PEqualNP/MetaComplexity/Helpers/LowMergeLabels.lean
# Class labels along the wires `lab t p` is the class label of point `p` after the wires below `t`: at each low wire `t` every point whose label is a label of the alive set of `t` gets the largest such label. The number of labels on the points of the line drops at wire `t` by at most (number of labels on its alive set) minus one.

### PEqualNP/MetaComplexity/Helpers/LowMergeMain.lean
# The low-merge inequality The number of labels on the points of the line starts at the number of points and drops by at most one at each low merge; at the end the line is the alive set of the output, so it has one label.

### PEqualNP/MetaComplexity/Helpers/LowMergeWires.lean
# Wire lemmas for the low-merge inequality The fold inside `Circuit.wires`: prefix, length, the value of a gate wire from the wires it reads (a read at or above the gate's own index is `false`), and monotonicity of AND/OR folds.

### PEqualNP/MetaComplexity/Helpers/LupanovCount.lean
# The Lupanov size count The two-level Lupanov circuit (library of all functions on `k = Nat.log 2 n - 1` bits, then a multiplexer) has size at most `2^(2^k) * (5 * 2^k) + 4 * 2^(n-k)`; times `n` it is at most `56 * 2^n`.

### PEqualNP/MetaComplexity/Helpers/LupanovLibrary.lean
# The library of all functions of the first `k` wires Helper 1 for `L-meta-003`. One Shannon circuit for each of the `2 ^ 2 ^ k` functions of the first `k` wires, appended one after another at an arbitrary wire offset `m ≥ k`; `idx g` is the output wire of the circuit for `g`.

### PEqualNP/MetaComplexity/Helpers/LupanovMux.lean
# The multiplexer level of the two-level construction Helper for `L-meta-003`. Given library wires `idx g` that carry every function `g` of the first `k` variables, a function of `k + j` variables is computed by Shannon expansion on the last `j` variables. The base case (`j = 0`) costs no gate: its output is a library wire.

### PEqualNP/MetaComplexity/Helpers/LupanovTwoLevel.lean
# The two-level construction: a library of all functions of `k` variables, then a multiplexer Helper for `L-meta-003`. Every function of `n` variables, for any split `k ≤ n`, has a circuit with at most `2 ^ 2 ^ k * (5 * 2 ^ k) + 4 * 2 ^ (n - k)` gates.

### PEqualNP/MetaComplexity/Helpers/MachineOwn.lean
# Helper module (proofs only): the owner lists in rounds are polynomial-time computable The input code is `encL t ++ encodeCNF ψ`: the code of `ψ` is `dropL` of it, `E` and `k` are the first two entries of `takeL` of it. The rounds are a loop over the clauses `i`, inside it a loop over the items `j ≤ w i`, each writing `blkO` (`ICtx.blk`); then the fixed tail. The whole list is written as `flatS (ownO E k ψ) ++ [false]`, its code.

### PEqualNP/MetaComplexity/Helpers/MachineOwnBlk.lean
# Helper module (proofs only): the lists written for one item `(i, j)` Parts A to E of `blkO`, each a string machine on any context carrying the code of `ψ` and the unary numbers `E`, `k`, `i`, `j` with `i < |ψ|` and `j ≤ w i`. Every filtered range of the statement is read as a range with a guard (`filter_flatMap`, `encNs_filter_map`). Facts about the literal `(i, j)` are used only under the guard `j < w i` (selections with refined domains).

### PEqualNP/MetaComplexity/Helpers/MachineOwnCnf.lean
# Helper module (proofs only): reading a CNF code inside a context The code of a formula is the sequence of its items (each literal, and an end item closing each clause). Item `q` is `headI (dropI^[q] x)` (library item functions), and a loop over `q` below the code length visits every item once. From this, as string machines on any context that carries the code of `ψ` and unary indices: the number of clauses, the widths (one loop), the width of clause `i` (lookup), the item index `offO ψ i` (a loop sum), the first positive literal `fO ψ i` (leading run of a per-item sign string), the code of l

### PEqualNP/MetaComplexity/Helpers/MachineOwnDefs.lean
# Helper module (proofs only): the function of row L-meta-499, with its parts named The names follow the statement: `offO` (item index of the first item of a clause), `posO`, `XO` (the slot vertices), `litO`, `wO`, `fO` (first positive literal, or the width), `innerO` (the slot triples of one subdivided edge), `blkO` (the lists written for the item `(i, j)`), `tailO` (the lists of the two hub edges and their owners) and `ownO`, the whole list. `ownO` unfolds to the function of the statement (checked by `rfl` in `MachineOwn.lean`).

### PEqualNP/MetaComplexity/Helpers/MachineOwnGeneric.lean
# Helper module (proofs only): string machines on a context, and the loop with a shared context `SP D ea F`: some polynomial-time machine on bit strings sends the code `ea a` to `F a` for every `a` with `D a`. Every closure below is one combinator of the library on bit strings: * constants, appends (`cpt_app2`), selection (`cpt_sel`), post-composition (`cpt_comp`), unary products (`cpt_mulU2`), the equality flag (`TwoSat.cpt_eqF`), the length comparison (`LenCmp.lenLE_polyTime`); * the context extended by a loop index, `ext ea (a, i) = pairB (un i) (ea a)`: lifting (`cpt_unpairB2`) and the ind

### PEqualNP/MetaComplexity/Helpers/MachineOwnInner.lean
# Helper module (proofs only): the slot vertices and the slot triples of one subdivided edge `XO E k u v t` is `3 E + 2 + 2 k (u (3 E + 3) + v) + t` (the subtraction never truncates), a fixed polynomial of unary numbers. The parity filter of `innerO` keeps, for `m < k`, exactly `s = 2 m + [inT]`, so `innerO` is a loop over `m < k` writing one triple each.

### PEqualNP/MetaComplexity/Helpers/MachinePair.lean
# Pairing two polynomial-time outputs, and the length of a code in unary Helper module (proofs only, no statement may use it). `ComputableInPolyTime ea eb f` mentions the input encoding only through `ea a` and the output only through `eb (f a)`, so a machine for one function serves any other function whose encoded input and output are the same strings (`cpt_transport`). With it, pairing is a chain of machines on one and the same element `a`, re-encoded at each stage: `ea a` to `(ea a, ea a)` (two passes), to `(eb (f a), ea a)` (run the machine of `f` on the first component), to `(ea a, eb (f a

### PEqualNP/MetaComplexity/Helpers/MachinePoly.lean
# Helper module (proofs only): polynomials on unary tuples, and a context loop * `l507`: a fixed list of polynomials with natural coefficients, evaluated on a tuple of unary numbers (missing entries read 0), is polynomial time. Constants, sums (append of unary strings) and products by a variable (unary multiplication by a projection), by induction on the polynomial; then the outputs are concatenated by a fixed list of appends.

### PEqualNP/MetaComplexity/Helpers/MachinePrint.lean
# The printer of the cover circuit is polynomial time Helper module (proofs only, no statement may use it). The input code is read into tokens (`tok1`), every segment is mirrored twice (`Mir`), and the printing transducer `δF` writes the code of the input of D02 for `relGates true` of the tuples. D02 (the checked row `L503`) prints the circuit code with absolute wires, and the repair transducer (`fixf`) corrects the output wire when there is no gate. The result is `encodeLgp (n, coverCircuitB n owners)` (`fixf_d02f`).

### PEqualNP/MetaComplexity/Helpers/MachinePrintBin.lean
# The binary code of a length, by iterated increment Helper module (proofs only, no statement may use it). The self-delimiting binary code `encodeNat m` (bits least significant first, each preceded by `true`, then `false`) is incremented by a finite-state transducer (`incT`): a carry runs over the bits, and a final new bit is written if the carry survives. Iterating the increment `|x|` times from `encodeNat 0 = [false]` gives `encodeNat |x|`, and the bounded iteration of the library makes this polynomial time. Composed with any polynomial-time `f`, the binary code of `|f s|` is polynomial time

### PEqualNP/MetaComplexity/Helpers/MachinePrintFix.lean
# The repair of the output wire of a circuit code with no gate Helper module (proofs only, no statement may use it). On the code `encodeLgp (n, C)` a finite-state transducer copies the unary `n`; if the gate list is empty (the next symbol is `false`) and `n` is positive it increments the binary output index that follows; otherwise it copies. So `fixf` is polynomial time on codes.

### PEqualNP/MetaComplexity/Helpers/MachinePrintFlat.lean
# Transducers that write a bounded list of symbols per step Helper module (proofs only, no statement may use it). `flatMap h` over a finite alphabet is polynomial time for any `h` (the lengths of the lists `h c` are bounded since the alphabet is finite): when every list has length at most `2 ^ K`, replace each symbol by two tagged copies and halve the lists, `K` times, and end with a transducer writing at most one symbol. A transducer that writes a list per step (`lrun`) is a one-symbol transducer writing the pair (state, symbol read), followed by such a `flatMap`.

### PEqualNP/MetaComplexity/Helpers/MachinePrintMirror.lean
# A machine that mirrors every segment of a string Helper module (proofs only, no statement may use it). The alphabet `Γ` is any finite type, with a predicate `sep` naming the separators and a symbol `m` (the middle mark). The string is cut at the separators; every segment `s` (separator free, the last one possibly not followed by a separator) is replaced by `s.reverse ++ m :: s`, the separators stay. Four stacks: input `I`, reversed input `R`, store `S`, output `O`. 1. `mv`: move the input onto `R` (now the last symbol is on top). 2. `rd`: pop `R`; a non-separator is pushed on `S` and on `O`;

### PEqualNP/MetaComplexity/Helpers/MachinePrintOut.lean
# Writing the relative gates from the mirrored tokens Helper module (proofs only, no statement may use it). After two segment mirrors every tuple segment `s` reads `s.reverse, M, s, M, s.reverse, M, s` and then its separator. A list-writing transducer (`δF`) reads the four copies: 1. `s.reverse`: count the entries (up to three); 2. `s`: with one entry or none, nothing; with two, the AND of the owner and the entry; with more, the OR chain over the list; 3. `s.reverse`: with three entries or more, the AND of the owner (read last here) and the previous gate; 4. `s`: unless this is the leading blo

### PEqualNP/MetaComplexity/Helpers/MachinePrintOut2.lean
# Writing the relative gates: the four copies of a tuple segment Helper module (proofs only, no statement may use it). Continues `MachinePrintOut`.

### PEqualNP/MetaComplexity/Helpers/MachinePrintRel.lean
# The cover circuit as a list of relative gates Helper module (proofs only, no statement may use it). A relative gate is a bit (OR if true, AND if false) and two references, each an absolute wire `inl a` or a backward distance `inr d`. Every block of `coverCircuitB` reads only inputs and backward distances: the OR chain reads the previous gate (distance 1), the AND reads the owner and the previous gate (or the first entry when the list has one entry), the joining OR reads the last gate of the blocks before (distance: the number of gates of the block plus one, which is the number of entries of 

### PEqualNP/MetaComplexity/Helpers/MachinePrintTok.lean
# Reading the input into tokens Helper module (proofs only, no statement may use it). The input is a tuple of unary numbers (only its head `n` is used) and a list of tuples of unary numbers, each written with `encodeList`. A finite-state transducer (`tok1`) turns it into tokens: `H` for each unit of `n`, then the separator `HE`; per tuple `TS`, then per entry a start, its units and an end, each marked with the role of the entry (owner, first entry of the list, later entry), then the separator `TE`; at the very end `LE`.

### PEqualNP/MetaComplexity/Helpers/MachineReloc.lean
# Writing the circuit code of a gate list with relative wire references Helper module (proofs only, no statement may use it). The input is `n` in unary, then a list of relative gates: an operation bit and two references, each a tag bit (`false`: absolute wire `a`, `true`: backward distance `d`) and the number in unary. The output is the code `encodeLgp` of the instance with `n` inputs whose gate `j` reads wire `a` or wire `n + j - d`, and whose output is wire `n + (number of gates) - 1`. The machine is a composition of string functions (`Universal` toolbox): * `rlBin u = encodeNat u.length`: t

### PEqualNP/MetaComplexity/Helpers/MachineRen.lean
# Helper module (proofs only): the renaming by earliest occurrence is polynomial-time computable The statement of row L-meta-500, from the string machines of `MachineOwnGeneric` and the item reading of `MachineOwnCnf`. A loop over the item indices `q` below the code length writes `bodyR` of item `q`; for a literal item the new variable is the count `cntR` (a loop over `p` with an inner loop over `p' ≤ p` comparing variable codes), written in binary by the iterated increment, as in `sp_vcode`. Old variables are never made unary: only their codes are compared.

### PEqualNP/MetaComplexity/Helpers/MachineRenDefs.lean
# Helper module (proofs only): the renaming by earliest occurrence, and its machine body `renF` is the function of row L-meta-500 (the new variable of a literal is the index, among the items of the formula, of the earliest literal item with the same variable). The machine writes the output item by item: for item `it` of the input code, `bodyR` gives the end pair for an end item and, for a literal, its sign and the binary code of the count `cntR` (the number of item indices `p` with no earlier or equal item carrying the same variable code).

### PEqualNP/MetaComplexity/Helpers/MachineShell.lean
# The outer shell of a polynomial-time map on CNF codes Helper module (proofs only, no statement may use it). A polynomial-time map `R` on CNF formulas (input written by `encodeCNF`) extends to every bit string: on a code of `φ` it is `R φ`, on any other string it is the instance `(0, empty circuit with output 0)`. The machine first tests whether the string is a code (the checked well-formedness test `wfB` of the SAT verifier, machine `cpt_wfF`), normalizes the input to the code of a formula (the string itself, or the empty string, which codes the empty formula), runs the machine of `R` on it,

### PEqualNP/MetaComplexity/Helpers/McspReduce.lean
# Helper module (proofs only): MCSP reduces to partial MCSP A truth table is a partial truth table with every entry defined. The reduction copies the instance up to and including the first `false` (the unary size bound and the separator) and then writes every table bit `b` as the two bits `true, b`, the code of the defined entry `some b`. This is one finite-state transducer with a Boolean state, so it is polynomial-time computable. A string is in `MCSP` exactly when its image is in `PartialMCSP`, and since partial MCSP is in NP, so is MCSP.

### PEqualNP/MetaComplexity/Helpers/N8bInst1.lean
Instances of the leaf step, part 1 of 4. Generated by `notes/data/table2/eight/gen_n8b_lean.py`.

### PEqualNP/MetaComplexity/Helpers/N8bInst2.lean
Instances of the leaf step, part 2 of 4. Generated by `notes/data/table2/eight/gen_n8b_lean.py`.

### PEqualNP/MetaComplexity/Helpers/N8bInst3.lean
Instances of the leaf step, part 3 of 4. Generated by `notes/data/table2/eight/gen_n8b_lean.py`.

### PEqualNP/MetaComplexity/Helpers/N8bInst4.lean
Instances of the leaf step, part 4 of 4. Generated by `notes/data/table2/eight/gen_n8b_lean.py`.

### PEqualNP/MetaComplexity/Helpers/N8bStep.lean
The leaf step: fixing one input of an 8-input function to false costs a gate, and the 7-input function that remains is read through a renaming of the inputs.

### PEqualNP/MetaComplexity/Helpers/Natural.lean
# If MCSP is in P there is a natural property against circuits of size `n ^ k` Helper for `L-meta-008` (proofs only, no statement may use it). The property, for a fixed `k` and a threshold `B`, holds the tables of length at most `B` together with the tables `T` whose instance `inst k T` is not in MCSP. The instance is the table with the size bound `(Nat.size T.length) ^ k` in unary in front; on a table of length `2 ^ n` the bound is `(n + 1) ^ k`. * Polynomial time: the instance map is polynomial-time computable (the binary length of the length by counting halvings, then a polynomial clock), s

### PEqualNP/MetaComplexity/Helpers/NaturalAll.lean
# If MCSP is in P, one natural property is useful against every polynomial size Helper for `L-meta-034` (proofs only, no statement may use it). The property, for a threshold `B`, holds the tables of length at most `B` together with the tables `T` whose instance `instA T` is not in MCSP. The instance is the table with the size bound `T.length / 2 ^ (Nat.size T.length / 2)` in unary in front; on a table of length `2 ^ n` the bound is `2 ^ (n / 2)`, which is above every polynomial in `n` and still far below the `2 ^ n / (4 * n)` up to which the count of small circuits leaves half of all tables ha

### PEqualNP/MetaComplexity/Helpers/NormalForm.lean
# Helpers for L-meta-2925: a least `IsAO2` circuit has no AND gate reading a wire below `F` * `wires_set_lt`: setting gate `g` keeps every wire below `n + g`. * `gateAt_set`, `isAO2_set`: setting one gate. * `swap_all`: with the swap move (L-meta-2772 as a hypothesis), every read of wire `n + h` is moved to a wire `t` with `n + h <= t <= f`, one read at a time. * `fold_agree`, `set_unread_fun`: an unread gate that is not the output may be set to anything. * `wires_and_copy`, `del_AO`: a gate `AND [t, t]` is a copy of `t` and is deleted by `del`.

### PEqualNP/MetaComplexity/Helpers/NormalForm3.lean
# Normal form at line-degree 3 (row L-meta-964): setup Conjecture until the checker accepts it. The kept gates are those of line-degree at most 2; the gates of line-degree at least 3 are pruned, then the contexts are rebuilt (see `NormalForm3b`).

### PEqualNP/MetaComplexity/Helpers/NormalForm3b.lean
# Normal form at line-degree 3 (row L-meta-964): the loop Conjecture until the checker accepts it. The step on one gate lifted to a global invariant and the loop over the gates from the last to the first.

### PEqualNP/MetaComplexity/Helpers/NormalForm3c.lean
# Normal form at line-degree 3 (row L-meta-964): the start and the end of the loop Conjecture until the checker accepts it.

### PEqualNP/MetaComplexity/Helpers/NormalForm3d.lean
# Normal form at line-degree 3 with the two extra facts (row L-meta-1017) Conjecture until the checker accepts it. The same construction as `NormalForm3c`, with two extra invariants: the number of products is at most the number of extra gates, and the accumulated OR has line-degree at most 3.

### PEqualNP/MetaComplexity/Helpers/NormalFormLift.lean
# Helpers for L-meta-2925: the lift step of L-meta-2715 inside the model `IsAO2` `lift_step_AO` is `LiftFix.lift_step` (same proof) with one more conclusion: if every gate of `D` reads exactly two wires, so does every gate of the new circuit (the copy `OR [u]` is the deleted gate, the new output `OR [old output, t]` reads two). `main_AO` iterates it inside `IsAO2`, keeping the size.

### PEqualNP/MetaComplexity/Helpers/NotFreeCor.lean
# A NOT-free circuit for the edge function from a vertex cover (copy for `L113`) A copy of the construction in `EdgeUpperMono` (the proof of `L154`), with names prefixed `nfc_`. It is copied because `EdgeUpperMono` imports `OrChain`, whose `getD_ofFn` clashes with the lemma of the same name in `Parity3`, which `L204` imports; the only use of `OrChain` is replaced by `simp`.

### PEqualNP/MetaComplexity/Helpers/OneNotEval.lean
# One NOT gate: evaluation basics Step 1 of the build plan. The fold inside `Circuit.wires` is `Helpers.wiresFrom` (from `Shannon.lean`); this file restates its basic facts for `Circuit.wires` with the output field free, so later files can rewrite with them.

### PEqualNP/MetaComplexity/Helpers/OneNotPiece.lean
# One NOT gate: the two pieces Steps 3, 4 and 5 of the build plan, and the cheap U piece asked for by the seat: S-PIECE-H (the value the NOT gate reads is monotone when the gates before it are AND/OR gates), S-PIECE-D (where it reads false, the NOT gate can be replaced in place by AND of nothing), the cheap U piece (where it reads true, replaced in place by OR of nothing), and S-PIECE-U (where it reads true, deleted, with a renumbering).

### PEqualNP/MetaComplexity/Helpers/OneNotRelabel.lean
# One NOT gate: relabel simulation Step 2 of the build plan (and step 5, the deletion piece S-PIECE-U, which is an instance). One generic lemma: a gate list whose wire references are mapped by `r`, run on start wires `v`, has at `r i` the value the original list, run on start wires `w`, has at `i`, provided `r` is right on the start wires, sends the `k`-th gate's wire to the `k`-th new gate's wire, and sends every other index to a wire that is either already present or never exists. Then the three instances: S-RESTRICT-DOWN, S-RESTRICT-UP, S-PIECE-U.

### PEqualNP/MetaComplexity/Helpers/OneNotSplit.lean
# One NOT gate: splitting around the NOT gate S-SPLIT (step 6 of the build plan): a gate list of AND, OR and NOT gates with at most one NOT gate (stated by indices, since `GateOp` has no decidable equality) is NOT-free, or is (AND/OR gates) ++ one NOT gate :: (AND/OR gates).

### PEqualNP/MetaComplexity/Helpers/OrChain.lean
# The OR of `n` inputs Helper for `L-meta-012`: a chain of `n - 1` OR gates, built at an arbitrary wire offset, and the matching lower bound from `dep_lower`.

### PEqualNP/MetaComplexity/Helpers/OwnerLinkA.lean
# The owner link, clause (a): building blocks (conjecture until checked) The heads of one `innerF E k u v b` block are exactly the thread indices `3(E+1) + 2k(u * 3(E+1) + v) + i`, `i < 2k`, of parity `i % 2 = 1 ↔ b`, without repeats (`innerF_heads`, `innerF_heads_nodup`), and blocks of distinct pairs `(u, v)` below `3(E+1)` have disjoint heads (`innerF_heads_disjoint`). This is the thread half of `F` in G-OWN, with `b` in the role of `u ∈ T`. The vertex half and the identification of the pairs with `H` are the open part, stated as `PlacedEdges` below.

### PEqualNP/MetaComplexity/Helpers/OwnerLinkA2.lean
# The owner link, clause (a), step A2: the heads of `OWN'` (conjecture until checked) The leading entries of `OWN' E k ψ` are, up to order, the heads of every `innerF` call (`callsF`) followed by the vertex heads `vtxF` (`heads_perm`).

### PEqualNP/MetaComplexity/Helpers/OwnerLinkA3.lean
# The owner link, clause (a), step A3: vertex heads, and `gOwnA` (conjecture until checked) The vertex heads `vtxF E (REN φ)` have no repeats (`vtx_nodup`) and are exactly the numbers of the vertices of `cvcCover φ` (`vtx_mem`). With `heads_perm`, the `innerF` lemmas and `placedEdges` this gives clause (a) of G-OWN (`gOwnA`).

### PEqualNP/MetaComplexity/Helpers/OwnerLinkB.lean
# The owner link, clause (b): every owner list has at least two entries, all below the count Conjecture until a seat's checker accepts a row. `OWN` is restated through named pieces (`OWN_eq`, by `rfl`), then the two facts are proved for any formula whose positions fit below `E` and whose literal variables are at most `E` (`own_len_bound`), and those two conditions are proved for `REN φ` with `E` the code length (`gOwnB`).

### PEqualNP/MetaComplexity/Helpers/OwnerLinkC.lean
# The owner link, clause (c): `PlacedEdges` gives `GOwnC` Conjecture until a seat's checker accepts a row. Under `PlacedEdges`, the edges of `S` are the thread edges of the calls, so (c1) is `ownC_c1_vals` (part 1). For (c2) a squeeze: every edge is owned, so the edge count is at most the tail sum; the tail sum is at most `(2k + 1)` per call (`ownC_tl_le`, part 2); and the calls times the `2k + 1` thread positions inject into the edges (`ownC_edge_inj`), the call pairs being distinct by `PlacedEdges`.

### PEqualNP/MetaComplexity/Helpers/OwnerLinkC1.lean
# The owner link, clause (c), part 1: owned pairs are the thread edges of the calls Conjecture until a seat's checker accepts a row. For any formula `ψ` whose variables have first occurrences at their own position (`ownC_First`, proved for `REN φ` by `ownC_first_ren`), a pair is owned by a list of `OWN' E k ψ` (in either order) exactly when it is a thread edge of some call of `callsF E ψ` (`ownC_c1_vals`). Assembled with `PlacedEdges` in `OwnerLinkC.lean`.

### PEqualNP/MetaComplexity/Helpers/OwnerLinkC2.lean
# The owner link, clause (c), part 2: the tails number at most `2k + 1` per call Conjecture until a seat's checker accepts a row. For every formula `ψ`, the tail lengths of `OWN' E k ψ` sum to at most `(2k + 1)` times the number of calls `callsF E ψ` (`ownC_tl_le`): each inner block has `k` triples with two neighbours each, and the vertex lists own at most one end per call (the pair calls of a clause are owned by its hub lists, each positive occurrence by the single variable list at the first occurrence of its variable).

### PEqualNP/MetaComplexity/Helpers/OwnerLinkDefs.lean
# The owner link (G-OWN of the import map of L-meta-444): exact statements Conjecture until a seat's checker accepts a row. `OWN` and `REN` are the terms of the import map, section 4, verbatim (the functions inside L-meta-499 and L-meta-500). `GOwn` is the import map's G-OWN term with `OWN`, `REN` named; `GOwnA`, `GOwnB`, `GOwnC` are its three clauses under the same hypotheses prefix: (a) the leading entries have no repeats and their set is the forward cover `F`; (b) every list has at least two entries, and every entry is below the vertex count; (c) the owned pairs are exactly the edges of `S`

### PEqualNP/MetaComplexity/Helpers/OwnerLinkP1.lean
# The owner link, step P1: item positions and the renaming (conjecture until checked) Items of a formula are the pairs `(i, j)`, `i < length`, `j ≤ wF i` (the literals of clause `i` and one separator); item `(i, j)` sits at index `offF i + j` of the flattened list `itemL`. Here: item indices are injective (`item_inj`), the value of `itemL` at an item index (`itemL_get`), every index is an item index (`itemL_decode`), the variable of a literal of `REN φ` is `eF φ` of the old variable (`ren_lit`), and `eF φ z` is the index of an item carrying `z`, at most the index of every item carrying `z` (`e

### PEqualNP/MetaComplexity/Helpers/OwnerLinkP2.lean
# The owner link, step P2: the call pairs have no repeats (conjecture until checked) First conjunct of `PlacedEdges`. Every call of item `(i, j)` carries the item index `offF i + j` in a decodable place (`keyF`), the two closing calls carry `E`, and item indices are injective (`item_inj`).

### PEqualNP/MetaComplexity/Helpers/OwnerLinkP3.lean
# The owner link, step P3: the calls are the placed edges (conjecture until checked) Third conjunct of `PlacedEdges`: for `a < b`, `H.Adj a b` iff `(a, b, t)` is a call for some flag `t`. Proved from the two directions `edge_call` (an edge of `cvcGraph φ` with its ends numbered in increasing order is a call) and `call_edge` (every call is the numbered image of an edge), under the numbering hypotheses of G-OWN with `e = eF φ` and `off = offF φ`.

### PEqualNP/MetaComplexity/Helpers/OwnerLinkP4.lean
# The owner link, step P4: the flag of a call, and `PlacedEdges` (conjecture until checked) The flag of a call says whether its lower end is the number of a vertex of `cvcCover φ` (`call_flag`). With P2 and P3 this gives `placedEdges : PlacedEdges`.

### PEqualNP/MetaComplexity/Helpers/PadOr.lean
# Padding by a fresh OR variable costs exactly one gate Helper for `L-meta-128` (proofs only, no statement may use it). For a non-constant `f` on `n` inputs, `g x = x last || f (first n of x)` has a circuit with at most `s + 1` gates exactly when `f` has one with at most `s`. * Upward: rename the inputs of a circuit for `f` along `Fin.castSucc` (`relabel_size`), then add one OR gate reading the new input and the old output. * Downward: one-gate elimination at the last input with value `false` (`one_gate_at`), then drop the unread last input by renaming along a map `Fin (n + 1) → Fin n` (`relab

### PEqualNP/MetaComplexity/Helpers/Parity.lean
# Parity needs `2 (n - 1)` gates Helper for `L-meta-020`. The pass of `Elim.lean` fixes the last input of a circuit to a constant `b`. Here it is shown to save two gates for a suitable `b`, when the function depends on the last input and both restrictions are non-constant. Either two gates read the fixed input, or the only gate reading it becomes a constant for a suitable `b` and a later gate reads that constant, or the output does not depend on the last input. Parity and its complement satisfy the hypotheses, and their restrictions are again parity or its complement.

### PEqualNP/MetaComplexity/Helpers/Parity3.lean
# Parity needs `3 (n - 1)` gates Helper for `L-meta-025`. The pass of `Elim.lean` is run from other starting statuses: with no input fixed it only cleans a circuit (every emitted gate is a NOT of one earlier wire or an AND or OR of two earlier wires), and with input `i` fixed to `b` it restricts the circuit. In a clean circuit the first gate `g0` reads only inputs. Let `x` be one of them. Three gates disappear when `x` is fixed to a suitable constant. Some gate `g2` other than `g0` reads `x` or `g0`, because the output depends on `x`. If `g2` becomes a constant for a suitable value of `x`, a t

### PEqualNP/MetaComplexity/Helpers/Parity4.lean
# Parity needs `4 (n - 1)` gates Helper for `L-meta-031`. Take a clean circuit of least size for parity or its complement on at least two inputs. Least size gives two facts: no gate computes a constant, and no gate computes the same function as an earlier wire, because such a gate can be dropped. Fix one input to a constant and run the pass of `Elim.lean`. A gate is touched when it reads a wire of constant status; touched gates are not emitted. It is shown that for some input and some constant either four gates are touched, or three are touched and the restricted circuit has a gate equal to an

### PEqualNP/MetaComplexity/Helpers/PathSizeLower.lean
# The path function: the lower bound Helper for `L-meta-102`. The class `G N k`: on `N` inputs, the OR of the first `k` inputs (the free inputs) OR the OR, over the edges `(i, i + 1)` of the path on the inputs `k .. N - 1`, of `x i AND x (i + 1)`. With `d = N - k` path vertices, `d ≥ 2`, a circuit for `G N k` has at least `N + d / 2 - 2` gates. Proof: two-gate elimination at the first path vertex `k`. Fixing it to `false` deletes it (the class at `d - 1`); fixing it to `true` makes its neighbour a free input and absorbs the next edge (the class at `d - 2`, with `k + 1` free inputs). Both after

### PEqualNP/MetaComplexity/Helpers/PathSizeUpper.lean
# The path function: the upper bound, and the exact size Helper for `L-meta-102`. A gate list at an arbitrary wire offset computes the path function on the first `n` wires with `n + n / 2 - 2` gates (`n ≥ 2`): one AND gate for `n = 2`, two gates for `n = 3`, and three more gates from `n` to `n + 2`: `path (n + 2) = path n OR (x n AND (x (n - 1) OR x (n + 1)))`.

### PEqualNP/MetaComplexity/Helpers/PermInputs.lean
# Relabelling the inputs of a circuit, and fixing many inputs with two-gate savings Helper module (proofs only, no statement may use it). * `relabel_size`: if `h` on `n` inputs has a circuit with at most `s` gates, then for every map `π : Fin n → Fin m` the function `x ↦ h (x ∘ π)` on `m` inputs has one too. The input wires of the circuit are renamed along `π` and the gate wires are shifted by `m - n`; a wire that does not exist stays one that does not exist, so every wire keeps its value. * `dep_lower_set`: a function that depends on every input of a set `T` has no circuit with fewer than `|T

### PEqualNP/MetaComplexity/Helpers/PlaneAsmLight.lean
# The plane of order 2 with at most one NOT gate needs 14 gates, conditional (seat-pcx-2, leg asm) Hypotheses, verbatim in this order: the recorded terms of L-meta-529, 1046, 1330, 1332, 1333, 1346, 1347, 1350, 1351, 1352 and 1354. Conjecture until checked.

### PEqualNP/MetaComplexity/Helpers/PlaneAsmLightHyps.lean
Recorded terms of the pieces, verbatim, as named propositions (conjecture until checked).

### PEqualNP/MetaComplexity/Helpers/PlaneAsmLightSteps.lean
# The conditional assembly for the plane of order 2 with at most one NOT gate: the steps Conjecture until checked. `restrict_step`: a list for the plane less a point (any point, with the point still an input) has at least 11 two-wire AND/OR gates (renaming, L-meta-1351, 1352; restriction, L-meta-1354; L-meta-1046). `good_step`: a reduced list for the plane loses at least two two-wire gates when its good input is set false (L-meta-1350, then 1332, 1333 or 1347). Bridges proved here from the definitions: an output of the restricted list is a gate wire; an AND gate reading an input is no output; 

### PEqualNP/MetaComplexity/Helpers/PlaneAsmLightWires.lean
# Wire lemmas for the conditional assembly of the plane of order 2 (seat-pcx-2, leg light) Facts about `Circuit.wires` used at the joints of the assembly: input wires read the input, a wire past the list reads false, a gate wire is its operation on the wires before it, replacing a gate by one computing the same function of the wires keeps every wire, and counts of two-wire AND/OR gates. A copy of PlaneAsmWires that imports the definitions only, not the whole library, so that its closure checks in less memory. Conjecture until checked.

### PEqualNP/MetaComplexity/Helpers/Readers.lean
# Reader patterns of an input in a least circuit: definitions and the least circuit Helper for `L-meta-107`. Layer A of the reader-pattern tool, on the names of `Parity3.lean` and `Parity4.lean` (`CleanL`, `vl`, `stF`, `passG`, `IsC`, `RC`). A least circuit is a clean gate list of least length for a function; it has no constant gate, no gate equal to an earlier wire, and no dead gate. Fixing an input to a constant saves every gate that reads a wire of constant status (`save`), and a gate of constant status is read by a later gate (`Least.next`).

### PEqualNP/MetaComplexity/Helpers/ReadersExport.lean
# Reader patterns of an input in a least circuit: the exports Helper for `L-meta-107`. Statements about `HasCircuitSize` only. Take a least circuit. An input with two readers pays (`Least.two_readers`), a NOT gate on an input with two readers pays (`Least.not_two_readers`), and otherwise the first binary gate is a pair funnel (`Least.funnel`).

### PEqualNP/MetaComplexity/Helpers/ReadersFunnel.lean
# Reader patterns of an input in a least circuit: the first binary gate Helper for `L-meta-107`. In a least circuit every gate before the first AND or OR gate `t` is a NOT gate on an input (a NOT of a NOT gate would equal an earlier wire). So the two operands of `t` are literals of inputs `p`, `q`. If every input and every NOT gate on an input has at most one reader, then `p ≠ q`, the only gate outside `{p, q, operands}` that reads one of them is `t`, and the function sees `x p`, `x q` only through `t`: three of the four restrictions to the values of `(p, q)` coincide.

### PEqualNP/MetaComplexity/Helpers/ReadersPat.lean
# Reader patterns of an input in a least circuit: two readers Helper for `L-meta-107`. If gate `p` reads wire `a` and gate `q` reads both `a` and gate `p`, then gate `q` is a constant or equal to `a` or to gate `p`, which a least circuit forbids (`Least.no_tri`). With it, two distinct readers of an input pay `(3, 3)`, `(4, 2)` or `(2, 4)`, and a NOT gate on an input with two readers pays `(3, 3)`.

### PEqualNP/MetaComplexity/Helpers/ReadTwoBridge.lean
## Folds that append one entry per gate

### PEqualNP/MetaComplexity/Helpers/ReductionClosing.lean
# The closing form of the reduction, from the owner link alone With the checked row L-meta-499 imported, the only in-house hypothesis left is the owner link `OwnerLink.GOwn`. The stated type is the closing statement: the thirteen rows checked by the outside runner as hypotheses, the statement of L-meta-444 as conclusion.

### PEqualNP/MetaComplexity/Helpers/ReductionFinal.lean
# L-meta-444 from its pieces Part 4 of the assembly. The outer shell L-meta-498 extends the map of record `R` (computable by G-MACH) to strings; the glue L-meta-352, with the checked injectivity of the CNF code (L-lib-026), G-FUN on codes and the empty circuit (a YES instance) on non-codes, gives the statement of L-meta-444 verbatim. The pieces checked in-house (L-meta-352, 376, 388, 507, 508) are imported and applied; every hypothesis is the recorded statement of a row checked only by the outside runner or not yet checked (`Stmt<id>`), or the gap G-OWN (`GOwn`).

### PEqualNP/MetaComplexity/Helpers/ReductionFun.lean
# G-FUN: the map of record is correct at the level of functions Part 2 of the assembly of L-meta-444. From the placement rows (473, 474, 475, 478, 479, 489, 307 on the checked 103), the subdivision rows (285, 286, 290, 492 and the checked 288), the circuit rows (395, 398, 402), the logic rows (376, 388 on the checked 204 and the checked cover circuit of 221) and the gap G-OWN: an unsatisfiable formula goes to a YES instance, a satisfiable one to a NO instance. Bridges B1 (cycle form), B2 (number of inputs, by `ring`), B3 (edge count) and B4 (the three facts on the circuit) are written out belo

### PEqualNP/MetaComplexity/Helpers/ReductionMach.lean
# G-MACH: the map of record is computable in polynomial time Part 3 of the assembly of L-meta-444. L-lib-007 compositions of the checked 506 (E in unary), 507 (polynomials on unary tuples: [E, k] and [n]), 500 (renaming), 501 (the renamed formula lies in the input subtype of 499), 499 (owner lists), the checked 504 (pairing) and 508 (printer), with bridge B5 (`retype`) at each change of description.

### PEqualNP/MetaComplexity/Helpers/ReductionPieces.lean
# Pieces of the assembly of L-meta-444 (the reduction of the complement of SAT to the last-gate problem) Part 1 of the assembly. For every row the assembly imports that is not yet checked, `Stmt<id>` is its recorded statement, verbatim, so that the theorems of the assembly take it as a readable hypothesis and a checked row later discharges it by `exact L<id>`. Then the map of record (E, N, n, the renaming, the owner lists, `R`, `r`) and the placement objects (e, off, num, H, T_H, the subdivision S and the forward cover F), each defined so that the rows apply by unfolding. Then bridge B5 (retyp

### PEqualNP/MetaComplexity/Helpers/RepInduced.lean
# Switching lines off: the excess of an induced subgraph is at most that of the graph Switch a set `Z` of inputs off. A gate reading a wire that is off disappears (an AND is off, an OR is its other wire). Every live wire that is off is read by a live gate that disappears, so at least as many gates disappear as there are live inputs in `Z`, unless the output is off (`kill`).

### PEqualNP/MetaComplexity/Helpers/RepPath.lean
# A four-vertex path on non-full lines costs one more gate Going backwards through the gates, the output is a function of the wires still needed. Each gate replaces one needed wire by at most two. If every gate adds exactly one needed wire, the function stays path-free: among wires it does not accept alone, accepted pairs have no induced path.

### PEqualNP/MetaComplexity/Helpers/RepReads.lean
# A circuit representing a bipartite graph must read its vertices A circuit of `k` gates of fan-in at most two depends on at most `k + 1` inputs (`needed`), and a circuit of AND and OR gates is monotone (`mono`). In a representing circuit, a left vertex with an edge into a column that is not full, and a right vertex with an edge from a row that is not full, must be read. So their number is at most the size plus one (`reads_le`).

### PEqualNP/MetaComplexity/Helpers/RigidAnd.lean
# A rigid AND term: `(x AND y) OR g` costs exactly two gates more than `g` Helper for `L-meta-153` (proofs only, no statement may use it). For a non-constant `g` on `k` inputs, `(x 0 && x 1) || g (inputs 2 ..)` on `2 + k` inputs has a circuit with at most `s + 2` gates exactly when `g` has one with at most `s`. * Upward: rename the inputs of a circuit for `g` along `Fin.natAdd 2`, then add an AND gate on wires `0, 1` and an OR gate on that AND and the old output. * Downward: rename to arity `k + 1 + 1`, one-gate elimination at input `0` with value `true` (`one_gate_at`), rename down to `x last

### PEqualNP/MetaComplexity/Helpers/RootOnlyBridge.lean
# Root-only forms of walks, cycles and degrees The definitions root imports only `Mathlib.Combinatorics.SimpleGraph.Basic` from the graph part of the library, so `SimpleGraph.Walk`, `Walk.IsCycle`, `SimpleGraph.degree` and `SimpleGraph.edgeFinset` do not exist under it. A recorded statement that needs them is written with inline forms instead: * a cycle of length `L` is a map `c : ℕ → V` with `3 ≤ L`, injective below `L`, and `G.Adj (c i) (c ((i + 1) % L))` for every `i < L`; * a walk of length `L` from `u` to `v` is a map `w : ℕ → V` with `w 0 = u`, `w L = v` and `G.Adj (w i) (w (i + 1))` for

### PEqualNP/MetaComplexity/Helpers/RowCode.lean
# Rows as strings, and one evaluation step as a finite-state transducer Helper for "MCSP is in NP". A row (`List Cell × Arg`, see `Columns`) together with a table entry is written as a string over the alphabet `Sym`; a state is the concatenation of its rows. * `encArg`, `encCell`, `encRow`, `encState`: the encoders. * `δstep`, `finStep`, `StepQ.start`: a transducer whose run on an encoded state is the encoded state after one `rowStep` on every row (`step_encState`, `step_iterate_encState`), and which never lengthens any string (`step_length_le`). * `δout`, `finOut`, `OutQ.init`: a transducer t

### PEqualNP/MetaComplexity/Helpers/RunAsm.lean
# Run-of-four assembly (row L-meta-658), part 1: the graph side, the free step, the induction Paper: the run-of-four argument in direct form, section 2 and its list of owed lemmas section 2 (Lemmas FS, FI) and its local form. * `asmCls`: every degree at most 3 and the dichotomy "good leaf or run of four" at every `delVerts G X` with an edge (the cycle bound of the row is not read by the proof). * `asm_hered`: closed under `delV`. * `asm_dich`: a graph of the class with an edge has a good leaf or an `r4Run` whose two outer vertices have at most three neighbours each, named. * `asm_free` (Lemma 

### PEqualNP/MetaComplexity/Helpers/RunAsm2.lean
# Run-of-four assembly, part 2: relabelling a least list along an involution of the inputs The checked rows L-meta-588 and L-meta-596 name one input `Fin.last n`. A least list for `F` is moved along an involution `σ` of the inputs (a swap): gate positions and gate wires stay, input wire `i` becomes `σ i`. The list stays clean and least for `x ↦ F (x ∘ σ)`, and the reader relation moves with the wires. Also: a least list is a minimal circuit in the root sense.

### PEqualNP/MetaComplexity/Helpers/RunAsm3.lean
# Run-of-four assembly, part 3: the NOT state at a run end drops five gates (given the chain law) Paper: the run-of-four argument in direct form, section 4 case II.3 and section 5 ENTRY "II.3 -> (P-NA) -> either Drop 5 or NA -> (P-NL) -> Drop 5". (P-NA) is `RunPNA.pna_main`; the NA state goes to the checked row L-meta-588 after the inputs are relabelled by the swap of `q0` and `Fin.last n`.

### PEqualNP/MetaComplexity/Helpers/RunAsm4.lean
# Run-of-four assembly, part 4: the closing rule (CL) at each leaf, and the end-state statement Paper: the run-of-four argument in direct form, section 1 (CL) and section 6 (the table). Each closer takes a drop of the least list (a smaller circuit of a restriction), names the restricted pair (a `delV` with fewer edges), and applies `IHV`. `AsmEndOO` is the owed statement at a run end in state OO (`x_e` read by exactly two distinct OR gates): one of the four closing outcomes. It is (P-OO), (P-Q2) and Theorem QA together.

### PEqualNP/MetaComplexity/Helpers/RunAsm5.lean
# Run-of-four assembly, part 5: the run step and the class bound, given the end statement Paper: the run-of-four argument in direct form, section 4 (cases I, II), section 6. `StmtExt` gives a least list `gs`; split on `OneReader D gs`: * I: two readers of a NOT gate on `y` (Drop 3 at false); two readers of `y`: Drop 3 at false, or both OR; at an inner `q2`, `q3` the drop table closes, at an end a third reader gives Drop 3 at false (`save3`), else state OO and `AsmEndOO`. * II: an AND gate on a literal of `y` and a private gate: `stmtAnd` gives Drop 3 at false or Drop 4 at true; at an end the N

### PEqualNP/MetaComplexity/Helpers/RunAsm6.lean
# Run-of-four assembly, part 6: the end statement split into (P-OO) and (P-Q2) Paper: the run-of-four argument in direct form, section 5, (P-OO) and (P-Q2)/(P-QA). * `AsmShapeI`: shape (i) at the end `e`, in the form the checked row L-meta-596 reads (two distinct AND gates, each the only reader of one OR reader of `x_e`; each `u_k` an input or a wire with a second reader). * `AsmPOO` (Lemma OO4 in direct form; a pure circuit statement): state OO at an input `e` of a least list with `x_e := 1` not constant gives Drop 5 at `x_e := 1` or shape (i). * `AsmPQ2` (the q2 side with Theorem QA): at a r

### PEqualNP/MetaComplexity/Helpers/RunNL.lean
# Theorem NL, part 1: wire values of a raw gate list Helper layer for the NOT-state row (`L588.lean`). Everything here is on raw gate lists in the root's convention: a gate may list any wire; a wire that does not exist yet when the gate is evaluated reads `false`; a NOT gate looks at its first listed wire only. No cleanliness is assumed anywhere. `nlV gs x j` is the value of wire `j` when the gates `gs` run on the input list `x`; it is the value `Circuit.eval` reads. `nlRel g a` says that gate `g` reads wire `a` in the sense of the free-input-chain statement: a NOT gate reads its first listed 

### PEqualNP/MetaComplexity/Helpers/RunNL2.lean
# Theorem NL, part 2: removing the NOT state at `x_e := 1` A gate list `gs` on `n + 1` inputs with the NOT state at input `e`: gate `pn` a NOT reading `e`, gate `pm` an AND listing `pn`, gate `pS` an OR listing `pm`, with the reader conditions. A set `R` of gates is removed (`pn`, `pm`, `pS` and possibly a gate read only by `pm`). Each kept gate `p` keeps its operation; a listed wire `a` is mapped by `nlRho p a`: * an input to itself; * a kept earlier gate to its new place `n + 1 + nlCnt R j`; * the wire of `pS` to the image of its other operand `s` when `s` is an earlier wire other than `pm` 

### PEqualNP/MetaComplexity/Helpers/RunNL3.lean
# Theorem NL, part 3: the removed list computes the restriction `nlState` collects the NOT state at input `ev` (gates `pn`, `pm`, `pS`), `nlRSpec` the removal set. At every input list `X'` with `x_ev = 1`, the NOT gate and the AND gate are `false` and the OR gate `pS` equals its other operand (or `false`). A kept gate of the new list has the value of its old gate at `X'`, read on any input list `X` agreeing with `X'` off `ev`.

### PEqualNP/MetaComplexity/Helpers/RunNL4.lean
# Theorem NL, part 4: what reaches the NOT state, and the shape forced by two points `nlE gs N a b`: wire `b` is a gate that reads the earlier wire `a`. Everything reached from input `ev` is the NOT gate, the AND gate, the OR gate or reached from the OR gate. At two input lists `X0`, `X1` that differ only at `ev`, where the output is `false` at `X0` and `true` at `X1`: the output is reached from `ev`, the OR gate reads the AND gate as an earlier wire, and the AND gate is `true` at `X0` (so it reads only earlier wires).

### PEqualNP/MetaComplexity/Helpers/RunNL5.lean
# Theorem NL, part 5: the wire map backwards, and paths through it `nl_pre`: the only wires a kept gate `p` sends to the new place of an input or kept gate `b` are `b` itself and the OR gate `pS` (when `b` is its other operand). `nl_path`: a path of reads from the OR gate to a wire maps to a path of reads in the new list from the image of the other operand. `nlFR` is the read relation of the free-input-chain statement.

### PEqualNP/MetaComplexity/Helpers/RunNL6.lean
# Theorem NL, part 6: the chain of the new list lifts, and the two points contradict it `nlChain` is the conclusion of the free-input-chain statement on the new list, indexed by naturals. Each chain gate is a kept gate `γ i` of the old list. Case A: the other operand `s` of the OR gate is no chain predecessor; then the chain is literal in the old list and the output is `true` at the point `X0` (only `x_q` set). Case B: `s` is a chain predecessor; then a chain gate that is `true` at `X1` (`x_q`, `x_e` set) is `true` at `X0`. Both contradict the two points.

### PEqualNP/MetaComplexity/Helpers/RunNL7.lean
# Theorem NL, part 7: the count, and the statement of the row The removed list `L` has `|C| - |R|` gates and computes `F` with `x_e := 1`. If no circuit of one gate fewer computes that function, `L` is minimal, the free-input-chain statement gives its chain at the last input, and `nl_lift` contradicts the two points. So the restriction has a circuit of `|C| - |R| - 1` gates; `R` is the three gates of the NOT state, or four with the private operand.

### PEqualNP/MetaComplexity/Helpers/RunPNA.lean
# Run of four, (P-NA): the NOT state at an end either drops five gates or is the NA state Paper: the run-of-four argument in direct form, section 4 case II.3 and section 5 (P-NA). Let `gs` be a least list for `F` on `n + 1` inputs, in the NOT state at input `e`: `x_e` is read only by the NOT gate `pn`, that gate only by the AND gate `pm = AND(pn, ph)`, the gate `ph` only by `pm`, and `pm` is not the output. If `F` at `x_e := 1` is not constant, then either the restriction has a circuit five gates smaller, or `pm` has exactly one reader and it is an OR gate `OR(pm, s)` with `s ≠ pm`. Proof: the

### PEqualNP/MetaComplexity/Helpers/RunPOO.lean
# Run-of-four assembly, (P-OO) part 1: tools * `poo_out_ne`: a wire that some gate reads is not the output of a least list. * `poo_swap`: replace gate `a` (its value may change) and its only reader `s` (its value is kept), and a gate `d` loses all readers: not least.

### PEqualNP/MetaComplexity/Helpers/RunPOO2.lean
# Run-of-four assembly, (P-OO) part 2: a dead gate counted `poo_dead`: if the operand `u_1 = G_j` of the OR gate `p1` is read by `p1` only, then at `e := 1` the gates `p1, p2, R1, R2` and the dead `j` are five: delete gate `j` (readers redirected to `e`, `rdel`), the list is shorter by one and agrees at `e = 1`; `save` counts four in it.

### PEqualNP/MetaComplexity/Helpers/RunPOO3.lean
# Run-of-four assembly, (P-OO) part 3: the u-condition and `poo_main`

### PEqualNP/MetaComplexity/Helpers/RunPQ2.lean
# Run-of-four assembly, the q2 side (`AsmPQ2`), stage 1: two readers of `x_q2` Paper: the run-of-four argument in direct form, section 5, (P-Q2), outcomes (q-a), (q-b). Conjecture until the checker accepts. Stage 1 only: if two distinct gates read `x_q2` in the least list, `Least.two_readers` gives Drop 3 at false or Drop 4 at true, i.e. one of the first two outcomes of `AsmPQ2`. The single reader case is the open remainder (proved in the later files of this family).

### PEqualNP/MetaComplexity/Helpers/RunPQ2b.lean
# The q2 side, stage 2: tracking `passG` against the source list Conjecture until the checker accepts. For the pass `elim` of `Elim.lean` (the cleaning at one fixed input), a gate position `p` of the source list that emits a gate lands at position `pq2E p` (the number of gates emitted by the earlier positions) of the emitted list, with its operation kept and its operands mapped through the final statuses; and every emitted gate comes from such a position.

### PEqualNP/MetaComplexity/Helpers/RunPQ2c.lean
# The q2 side, stage 3: the two-fixing save Conjecture until the checker accepts. Fix input `i` to `b` (the pass `passG`), then the input `e = i.succAbove j` to `c` in the emitted list: the gates counted at the first fixing and the gates of `passG` that read a constant at the second are both saved, arity kept.

### PEqualNP/MetaComplexity/Helpers/RunPQ2d.lean
# The q2 side, stage 4b: which gates survive the cleaning at `x_e := 1` Conjecture until the checker accepts. With no drop of five, the set of positions that read a constant at `x_e := 1` has at most four members; so once four are named (shape (i)), every other gate has only wire operands, is emitted, and its status is a new wire of `passG`.

### PEqualNP/MetaComplexity/Helpers/RunPQ2e.lean
# The q2 side, item E: outcome (q-d) of `AsmPQ2` through the checked row L-meta-596 Conjecture until the checker accepts. Row L-meta-596 is stated with the free input at `Fin.last`. The least list `gs` for `F G ∅` is relabelled along the swap of `q3` and `Fin.last n` (`asm_least`, `asmG`, `asmW` of `RunAsm2`), so `q3` is last, `e = q1`, `q4 = q4`; the hypotheses of the row are supplied from the (q-d) facts about `gs`, and the size bound for `x_last OR H` is moved back to the double restriction `x_q2 := 1, x_q1 := 0` by `relabel_size`.

### PEqualNP/MetaComplexity/Helpers/RunPQ2f.lean
# The q2 side, item F: no repeated operand, and the chain on the cleaned list (item A) Conjecture until the checker accepts.

### PEqualNP/MetaComplexity/Helpers/RunPQ2g.lean
# The q2 side, items B and C: the reader of `x_q2` back in `C`, and Lemma AP at `q2` Conjecture until the checker accepts. * `pq2g_ap` (item C, Lemma AP, direct form (q-a)): in a least list, an AND gate `R` reading the input `e` and a gate `G_j` that has no other reader gives `Drop f e false 3`: at `x_e := 0`, `R` and its reader read a constant, and `G_j` is dead (`rdel` deletes it, as in `poo_dead`).

### PEqualNP/MetaComplexity/Helpers/RunPQ2h.lean
# The q2 side, item D and the final assembly: `AsmPQ2` from one named remainder Conjecture until the checker accepts. `pq2h_main_of_beta` proves `AsmPQ2` from `Pq2hBeta`, the single statement left: the reader `o2` of `x_q2` in `C` is an OR gate `OR(x_q2, W2)` (the only reader of `x_q2`), and `o2` is NOT read by exactly one AND gate (that case, the state Q2-AND, is `pq2e_qd`). The assembly done here: * two distinct readers of `x_q2`: (q-a)/(q-b) by `pq2_two_readers`; * case Q1 (the reader comes from `A_k` with a partner `w_k = x_q2`): (q-a) by `pq2g_ap_q2`; * case R, a single reader `o2`, an OR

### PEqualNP/MetaComplexity/Helpers/RunPQ2i.lean
# The q2 side, stage I (part 1): the two-point lemma and status computations Conjecture until the checker accepts. `pq2i_diff`: values of a clean list at two points differ only on a set `T` closed under the readers (paper (1) of the q2-side argument, "values equal off a cone"). `pq2i_st_*`: what the cleaning at one fixed input makes of an OR, NOT or AND gate whose operands have a given status.

### PEqualNP/MetaComplexity/Helpers/RunPQ2j.lean
# The q2 side, stage I (part 2): the fates at `x_q2 := 1` Conjecture until the checker accepts. With no drop of four at `x_q2 := 1`, at most three positions of the least list read a constant there. The three gates `o2`, `r1`, `r2` are named; the fates of the two OR gates of shape (i) (paper the q2-side argument (2), (a) to (g)) are settled by counting positions that read a constant at `x_q2 := 1` or, once emitted, read the input `x_q1` in the cleaned list.

### PEqualNP/MetaComplexity/Helpers/RunQAB1.lean
# Theorem QA, cases B1 and B2: the freedom tool * `qa_free`: a wire that is neither the input `v` nor above `v` (in the read relation of the recorded statement) takes the same value at two points that differ only at `v`. This is the root form of the paper's FREEDOM step (case B2: `W2`, `Omega`, `B` free of `x_q3`). No leastness is used.

### PEqualNP/MetaComplexity/Helpers/RunQAB2.lean
# Theorem QA, cases B1 and B2: bricks on the removed circuit and on the chain * `qa_L_len`, `qa_L_get`: the length of `qaL` and its gate at the new position of a kept gate. * `qa_next`: in a circuit with an OR chain whose gates are the sole readers of the previous chain wire (the clauses of the free-input chain statement), a gate reading an earlier wire that is `x_n` or a chain wire is the next chain gate; nothing reads the last chain wire.

### PEqualNP/MetaComplexity/Helpers/RunQAB3.lean
# Theorem QA, cases B1 and B2: agreement and kept-gate bricks * `qa_agreeF`, `qa_gate_agree`: agreement of two points outside a bad set of wires, gate by gate (a gate whose earlier read wires are all good agrees). * `qa_kept_read`: a kept gate of `C` reading an earlier wire `a` becomes, in `qaL`, a gate with the same operation reading the image of `a`. * `qa_H_const`: `x_last OR H` is not constantly true when `H` is not constant.

### PEqualNP/MetaComplexity/Helpers/RunQAB4.lean
# Theorem QA, cases B1 and B2 together: `qaGapB` The route (one argument for B1 and B2, by values; leastness of `C` is not used beyond the row): `t` is the image of `M` in `qaL`, a wire of the free-input chain `T`. `Rm` is the read relation of `C` restricted to reads of earlier wires and to paths that do not pass through `M`. * LIFT: every wire `w != M` reached from `x_q3` by an `Rm` path is not `o2` and its image is a wire of `T` at most `t`. (Through `o2` would put `W2` above `x_q3`: `W2` is false at `1_q3` with `x_q2` on (tool W) but its image is true there (OR chain). Past `t` would need t

### PEqualNP/MetaComplexity/Helpers/RunQACases.lean
# Theorem QA, step C3 (started): bricks for the cases * `qa_or_chain_ge`: along a chain of OR gates, each listing the previous one (the first listing a wire `w`), every chain gate is true wherever `w` is true. Case A of the paper: a literal chain from `x_q3` to the output makes the output at least `x_q3`. * `qa_L_gate`: every gate of `qaL` is a kept gate of `C` with its listed wires normalized and mapped by `qaRho`, at the position `cnt S q`.

### PEqualNP/MetaComplexity/Helpers/RunQARemove.lean
# Theorem QA, step C1: the removal of o2, M, g1, g2 at x_q2 := 1, x_e := 0 Root circuits. From the shape hypotheses of the row (no leastness used), the gates `o2` (constant `1` there), `M` (alias of `z`), `g1`, `g2` (aliases of `u1`, `u2`) are removed and the circuit `qaL` that is left, with `|C| - 4` gates, computes the double restriction on all inputs. The wire map `qaRho` sends an input to itself, a kept gate `p` to `N + cnt p`, an alias to the image of its target, and the orphan `o2` (and an alias of a later wire) to the first wire past the new list, which reads `false`. Before the map, ev

### PEqualNP/MetaComplexity/Helpers/RunQASqueeze.lean
# Theorem QA, step C2: the squeeze, and the reduction of the row to the fifth gate C2: if the double restriction has no circuit with five gates fewer than `C`, the circuit `qaL` of step C1 (four gates fewer) is a minimal circuit. So the row statement (pasted verbatim as the conclusion of `qa_core_of_gap`) follows from `qaGapC3`: under every hypothesis of the row, `qaL` is not a minimal circuit. `qaGapC3` is the paper's Step 1 and cases A, B1, B2 (the FP chain of `qaL` lifted back into `C`); it is NOT proved here.

### PEqualNP/MetaComplexity/Helpers/RunQATools.lean
# Tools for Theorem QA in circuit form (row L-meta-596): Fact E and tool W Stated on root circuits (`Circuit.wires`, `circuitFun`), since the later steps apply them to the least circuit `C` of the row itself, whose reader clauses are written on root gates. The read relation is the one of the recorded statement: a NOT gate reads the head of its list, any other gate reads every listed wire. * `qa_val_gate`: the value of gate `j` is its operation on the earlier wires (a listed wire at or after its own position reads `false`). * `qa_agree`: two inputs agree on every wire outside a bad set, as soon

### PEqualNP/MetaComplexity/Helpers/SBase.lean
# Theorem S-BASE (row L-meta-1032) Sets `S i` of `q + 1` points meeting pairwise in exactly one point, a base `y`, and a list of AND/OR gates of fan-in at most two whose outputs equal the set-ANDs on every input containing `y` with at most `K` more points. The proof is the descent of specific gates: for each output it runs a descent on a finite set of wires (always the largest), keeping a set `P` of points whose growth is controlled by the exactly-one intersections.

### PEqualNP/MetaComplexity/Helpers/Shannon.lean
# Shannon expansion as a straight-line program Helper for `L-meta-001`. The construction is made at an arbitrary wire offset: the function reads the first `k` wires of a wire list of length `m`, and the new gates are appended after wire `m - 1`. So two subcircuits are put one after the other without renumbering any gate.

### PEqualNP/MetaComplexity/Helpers/SparseCore.lean
# Helper module (proofs only): the combinatorial core of "SAT reduces to sparse partial MCSP" No machine appears here. For a CNF formula `φ` with `N` literal occurrences in all, the instance `sparseOfCnf φ` has `2 * N` circuit inputs. Occurrence number `j` owns the two inputs `2 * j` (its variable is false) and `2 * j + 1` (its variable is true); a variable is represented by its FIRST occurrence (`List.idxOf`), so no renaming or counting of distinct variables is needed, and the inputs of later occurrences are padding. The rows are: the all-false point with value `false`; for every `j < N` the 

### PEqualNP/MetaComplexity/Helpers/SubdivBridge.lean
# Bridge: the inline subdivision of the filed rows L-meta-281 .. 291 is `Subdiv.subdiv` The filed rows (L-meta-281, 285, 286, 288, 289, 290, 291) state the 2k-fold subdivision inline as `SimpleGraph.fromRel` of a relation `FRel` (written out below verbatim): `x` is the thread index `m + 2k (u m + v) + i` of a live slot and `y` is its neighbour towards `u` (only for `i = 0`) or towards `v`. L-meta-281 states the label as a triple sum. Proved here, for `k ≥ 1`: * `graph_eq`: `SimpleGraph.fromRel (FRel k H) = subdiv k H` (same type `Fin (nS m k)`, `nS m k = m + 2 * k * m * m`, literally the filed

### PEqualNP/MetaComplexity/Helpers/SubdivDefs.lean
# The 2k-fold subdivision of a graph on `Fin m` (chain link L5, gap G3) Numbering of SUBDIVISION-FOR-BUILDER.md section 1.2 (slot placement, no edge enumeration). For `H : SimpleGraph (Fin m)` and `k`, the subdivision lives on `Fin (nS m k)`, `nS m k = m + 2k m^2`: * the HUBS are the indices `0, .., m - 1` (the vertices of `H`, same index); * a SLOT is a pair `(u, v)` of vertices of `H`; it is LIVE iff `u < v` and `H.Adj u v`; the slot `(u, v)` owns the `2k` indices `m + 2k (u m + v) + i`, `i < 2k` (paper position `t = i + 1`); * the thread of a live slot is `u, m + 2k (u m + v), .., m + 2k (u

### PEqualNP/MetaComplexity/Helpers/SubdivFwd.lean
# The forward cover map and its private edges (pieces S5 and S8; rows L-meta-288, L-meta-291) For a vertex cover `T` of `H`, `fwd k H T` (the hubs of `T`, and on each live slot `(u, v)` the positions `t = i + 1` with `t` even iff `u ∈ T`) is a vertex cover of `subdiv k H` with `|T| + k |E(H)|` vertices (`stmtS5_proof`), and if every member of `T` has a private edge, so does every member of `fwd k H T` (`stmtS8_proof`). The filed rows follow through the bridge (`rowL288_proof`, `rowL291_proof`).

### PEqualNP/MetaComplexity/Helpers/SubdivPlan.lean
# Plan of the subdivision link (chain links L5 and L9, gaps G3 and G5) Pieces in the order of SUBDIVISION-FOR-BUILDER.md section 5 (S1 to S8), on the definitions of `SubdivDefs.lean`, plus the hub-distance half of the class (`StmtHub`, the half of L-meta-204's class not covered by a filed row) and the class itself (S9). THE PIECES ARE THE FILED ROWS. `RowL280` .. `RowL291` are the statements of L-meta-280, 281, 285, 286, 288, 289, 290, 291, verbatim (scratch-sub/filed-rows/); `stmtSn_of_L...` turns each into the plan piece through `SubdivBridge` (`graph_eq`, `pos_eq`). `rowL280_proof` PROVES L

### PEqualNP/MetaComplexity/Helpers/Support.lean
# Supports of wires Helper for `L-meta-011`. Every wire gets a support: the set of inputs it can depend on, read off the gates. Two facts: the value of a wire depends only on the inputs in its support, and any set `W` of wires has a joint support of size at most (number of gates) + `|W|`, because a gate of fan-in two replaces itself by at most two earlier wires.

### PEqualNP/MetaComplexity/Helpers/TableSearch.lean
# Circuits as truth tables, and a bounded search over tables A truth table on `n` inputs is a natural number read as a bitmask: bit `p` is the value at the point `p`. `M` is the table that is true everywhere (`2 ^ (2 ^ n) - 1` for `n` inputs; any `M` with bit `p` set works at the point `p`). * `gt M op l`: the table of one gate whose inputs have the tables `l`; * `tabs M T0 gs`: the tables of all wires, mirroring `Circuit.wires`; * `wires_tabs` (the abstraction lemma): at a point `p` where `M` is true, the wire values are the bits `p` of the wire tables, for circuits of AND, OR and NOT gates o

### PEqualNP/MetaComplexity/Helpers/Threshold.lean
# The representing threshold, rebuilt: a family above (4 + 1/d) 2^k with an NP edge language puts NP outside P/poly, given the sharp conversion (as a hypothesis, the statement of a checked row).

### PEqualNP/MetaComplexity/Helpers/TotalConstruct.lean
# A local reduction of parity to total MCSP, with four blocks A witness for the hypotheses of `L-meta-040`. The input is cut into four blocks of at most `q` bits, `y 0, ..., y 3` are the block parities, and the map writes the size bound `4` and the table of a function of three variables that takes the same value at a point and at its complement: entry `p` and entry `7 - p` hold `y 0`, `y 1`, `y 2`, `! y 3` for `p = 0, 1, 2, 3`. Each entry reads one block, so the map is `q`-local, and `3 q < n ≤ 4 q` is possible. * If the parity of `y` is odd, the table has an even number of the four pairs set:

### PEqualNP/MetaComplexity/Helpers/TotalLocal.lean
# The local reduction chain for total MCSP Helper for `L-meta-039`. The chain of `LocalFormat`, `LocalCoreWf`, `LocalFinite` and `LocalClose`, redone for the format of total instances: `replicate s true ++ false :: T` with a table `T` of length `2 ^ n'`, one bit per entry. * `formed`: a `q`-local map that sends the odd inputs into MCSP sends the all-false input to a word of the instance format, as soon as `2 q (log M + 2) < n`. * `core`: from any decomposition of the image of the all-false input as an instance with size field `s`, that instance is not a member and the bound of the partial case

### PEqualNP/MetaComplexity/Helpers/UndecidableUnary.lean
# A length-defined language that no machine decides Helper module (proofs only, no statement may use it). * `lenLang A`: the binary strings whose length lies in the set `A` of natural numbers. * `lenLang_mem_PPoly`: every such language is in P/poly. At each length the slice is constant: one AND gate with no inputs gives `true`, and a missing output wire gives `false`. * `codeLang c`: the language accepted by a micro-instruction code `c`. * `exists_code_of_mem_DTIME`: every language in some `DTIME t` is `codeLang c` for a code `c` (through `compileBool`). * `code_countable`: codes form a counta

### PEqualNP/MetaComplexity/Helpers/Verifier.lean
# A verifier for partial MCSP made of finite-state transducers Helper for "partial MCSP is in NP". The verifier `verify x u` reads an instance `x` and a witness `u` over `Sym`. It is a conjunction of checks, each of which is a comparison of the outputs of finite-state transducers (`Format`, `WellFormed`, `RowCode`): equality of two strings, comparison of two lengths, or "every flag is true". * `normCircuit`: a circuit rewritten so that no gate has an empty operand list and every wire index is bounded, with the same values (`eval_normCircuit`). * `verify`, `witnessBound`. * `verify_complete`, `

### PEqualNP/MetaComplexity/Helpers/WellFormed.lean
# The well-formedness transducer, and unique reading of a witness Helper for "partial MCSP is in NP". * `δwf`, `finWf`, `WfQ.start true true`, `wfFlags`: a transducer whose flags are all true exactly on the codes of nonempty lists of rows with good circuits, whose first row has only zero input bits, and in which every row but the last has a zero input bit (`wfFlags_encWs` and `wf_sound`). * `encWs_inj`: two lists of rows with good circuits and the same code are equal.

### PEqualNP/MetaComplexity/Helpers/XorChain.lean
# The parity of `n` inputs with `4 (n - 1)` gates Helper for `L-meta-026`: a chain of exclusive ors, each written as `(a or b) and not (a and b)`, built at an arbitrary wire offset.

### PEqualNP/MetaComplexity/Helpers/XorChainAlt.lean
# The parity upper bound, importable together with the lower bound `Helpers/OrChain.lean` and `Helpers/Parity3.lean` both declare `Helpers.getD_ofFn`, so `L-meta-026` (upper bound) and `L-meta-031` (lower bound) cannot be imported in one module, and neither helper may be edited (checked lemmas rest on them). This file proves the upper bound again on the `Parity3` side under new names; nothing here changes an existing declaration.

### PEqualNP/MetaComplexity/Helpers/ZeroCompletion.lean
# Completing a table through a small language Helper for `L-meta-024`. If a language with small circuits answers, on inputs `i ++ c` with `i` of length `n`, whether a partial table reads `some true` at the position coded by `i`, then the completion of the table by `false` has a small circuit: take the circuit of the language at length `n + c.length` and hardwire the last inputs to `c`.

### PEqualNP/MetaComplexity/Helpers/LgpB/Codec.lean
# Helper module (proofs only): symbol strings written in bits Helper for "MCSP is in NP". A string over the alphabet `Sym` is written in bits, four bits per symbol (`enc4`), and read back by a finite-state transducer (`dec4`). Both directions are polynomial-time computable, so a finite-state transducer on symbol strings lifts to a polynomial-time function on bit strings, and so does its bounded iteration. * `symBits`, `enc4`, `dec4`, `dec4_enc4`, `length_enc4`, `length_dec4_le`, `enc4_injective`. * `cpt_dec4`, `cpt_enc4`: the two polynomial-time lemmas. * `cpt_fstRun2`, `cpt_fstRun`, `cpt_fstR

### PEqualNP/MetaComplexity/Helpers/LgpB/Columns.lean
# Evaluating a circuit on all inputs at once Helper for "MCSP is in NP". A circuit on `n` inputs is evaluated on all `2 ^ n` inputs together: every wire carries its whole column of values, one entry per input, the entry of the input `x` at position `tableIndex x`. One gate adds one column, computed pointwise from the columns it reads. The column of the output wire is then the truth table of the circuit. Contents: * `tableIndex` is a bijection onto the numbers below `2 ^ n`, with inverse `bitsOf`; * `inputColumn`, `gateColumn`, `columns` and their correctness against `Circuit.wires`; * `outputC

### PEqualNP/MetaComplexity/Helpers/LgpB/Glue.lean
# Helper module (proofs only): decisions on a pair, assembled from string functions Helper for "MCSP is in NP". Functions of a pair `(x, w)` of bit strings whose value is a bit string, a symbol string or a bit are combined here: pairing, equality, length comparison, "all bits true", concatenation, conjunction, transducers, bounded iteration. The last two lemmas turn a polynomial-time verifier into membership in NP. The pairing of two functions of the pair goes through a bit string: `packRaw` writes a raw list over `Bool ⊕ Bool` with two bits per symbol, `unpack` reads the two strings back, so 

### PEqualNP/MetaComplexity/Helpers/LgpB/LgpInP.lean
# Helper module (proofs only): if P = NP then the last-gate problem is in P Inside the promise, `C` on `n` inputs is not minimal exactly when some fan-in-two circuit `D` with fewer gates computes the same function on `n` inputs. That is a statement with an existential block (the code of `D`) over a universal block (the inputs of length `n`, and `n` is written in unary in the instance). Under P = NP both blocks collapse. * `lgpDec`, `lgpVal`: decoding a string as an instance `(n, C)` and the value of the decoded circuit on a string of length `n` (`false` on every other string). * `EvalPoly`: `l

### PEqualNP/MetaComplexity/Helpers/LgpB/Lookup.lean
# Helper module (proofs only): reading the bit of a string at a binary index The index is written in binary, least significant bit first. Reading position `2 * a + b` of a string is reading position `a` of the string of its entries at the positions of parity `b`. So the index bits are consumed from the head, the string is halved each time, and at the end the head of what is left is read. The state of the iteration is one bit string: the packed raw list of the pair (remaining index, current string), index first. One round is a finite-state transducer pass. * `half`, `getD_half`: the pure fact. 

### PEqualNP/MetaComplexity/Helpers/LgpB/OrChain.lean
# The OR of `n` inputs Helper for `L-meta-012`: a chain of `n - 1` OR gates, built at an arbitrary wire offset, and the matching lower bound from `dep_lower`.

### PEqualNP/MetaComplexity/Helpers/LgpB/RowCode.lean
# Rows as strings, and one evaluation step as a finite-state transducer Helper for "MCSP is in NP". A row (`List Cell × Arg`, see `Columns`) together with a table entry is written as a string over the alphabet `Sym`; a state is the concatenation of its rows. * `encArg`, `encCell`, `encRow`, `encState`: the encoders. * `δstep`, `finStep`, `StepQ.start`: a transducer whose run on an encoded state is the encoded state after one `rowStep` on every row (`step_encState`, `step_iterate_encState`), and which never lengthens any string (`step_length_le`). * `δout`, `finOut`, `OutQ.init`: a transducer t

### PEqualNP/MetaComplexity/Helpers/Machines/Codec.lean
# Helper module (proofs only): symbol strings written in bits Helper for "MCSP is in NP". A string over the alphabet `Sym` is written in bits, four bits per symbol (`enc4`), and read back by a finite-state transducer (`dec4`). Both directions are polynomial-time computable, so a finite-state transducer on symbol strings lifts to a polynomial-time function on bit strings, and so does its bounded iteration. * `symBits`, `enc4`, `dec4`, `dec4_enc4`, `length_enc4`, `length_dec4_le`, `enc4_injective`. * `cpt_dec4`, `cpt_enc4`: the two polynomial-time lemmas. * `cpt_fstRun2`, `cpt_fstRun`, `cpt_fstR

### PEqualNP/MetaComplexity/Helpers/Machines/ExpandPoly.lean
# The short-witness verifier of partial MCSP runs in polynomial time Helper for "partial MCSP has short witnesses". The witness is the bit code of the last row alone; `expand` rebuilds the full witness from it and from the table of the instance, and the verifier of `Verifier` is run on the result. * `expand`, `expand_polyTime`: the rebuilding is polynomial-time computable. The step `gS` is two transducer runs and one concatenation; it is iterated with the measure "length of the first row", which the step never increases. * `verify_polyTime_of`: the verifier is polynomial time on any polynomial

### PEqualNP/MetaComplexity/Helpers/Machines/Glue.lean
# Helper module (proofs only): decisions on a pair, assembled from string functions Helper for "MCSP is in NP". Functions of a pair `(x, w)` of bit strings whose value is a bit string, a symbol string or a bit are combined here: pairing, equality, length comparison, "all bits true", concatenation, conjunction, transducers, bounded iteration. The last two lemmas turn a polynomial-time verifier into membership in NP. The pairing of two functions of the pair goes through a bit string: `packRaw` writes a raw list over `Bool ⊕ Bool` with two bits per symbol, `unpack` reads the two strings back, so 

### PEqualNP/MetaComplexity/Helpers/Machines/Lookup.lean
# Helper module (proofs only): reading the bit of a string at a binary index The index is written in binary, least significant bit first. Reading position `2 * a + b` of a string is reading position `a` of the string of its entries at the positions of parity `b`. So the index bits are consumed from the head, the string is halved each time, and at the end the head of what is left is read. The state of the iteration is one bit string: the packed raw list of the pair (remaining index, current string), index first. One round is a finite-state transducer pass. * `half`, `getD_half`: the pure fact. 

### PEqualNP/MetaComplexity/Helpers/Machines/StrEq.lean
# A machine that decides whether the two strings of a pair are equal Helper module (proofs only, no statement may use it). The alphabet `A` is any finite type with decidable equality; the input is the generic pair over `A ⊕ A`. Four stacks: the input, one store for each component and the output (one bit). The first loop moves the input onto the two stores, by tag; this reverses both components, which does not change whether they are equal. The second loop pops one symbol from each store, and keeps a flag that stays true as long as the two popped symbols agree (a symbol against an empty store d

### PEqualNP/MetaComplexity/Helpers/Machines/VerifierPoly.lean
# The partial MCSP verifier runs in polynomial time Assembly for `L-meta-021`: each conjunct of `verify` is a transducer output, an equality or a length comparison of transducer outputs, or the output transducer after the iterated step, so the glue lemmas make the whole verifier a polynomial-time decision on the pair.

### PEqualNP/MetaComplexity/Helpers/Machines/Zip.lean
# A machine that zips the two strings of a pair, padding the shorter one Helper module (proofs only, no statement may use it). The input is the generic pair over `A ⊕ B`; the output is the list of pairs of optional symbols, where a missing symbol marks the end of the shorter string. Seven stacks: the input, a store for each component, a second store for each component, a stack of pairs and the output. 1. `split`: empty the input; first components go to one store, second components to the other (both reversed). 2. `revA`, `revB`: move each store onto its second store (order restored). 3. `zip`:

### PEqualNP/MetaComplexity/LGP/ExchangeDraft.lean
# DRAFT: the exchange lemma for any Boolean function, on the root names DRAFT statements for builders and readers. Nothing here is a result: the statements `Stmt*` are `Prop`s, NOT proved. Only the sanity lemmas at the end are proved. The statements use root names only (`Circuit`, `Gate`, `GateOp`, `Circuit.wires`, `Circuit.size`, `FanInTwo`, `circuitFun`, `IsMinimalCircuit`); the helper import serves the sanity lemmas only. Paper source: FULL-PROOF Lemma 4.3 and Corollary 4.4 (lgp assembly). Design notes, with the tests and the build plan: `notes/exchange/design.md`. The reader count, written

### PEqualNP/ProofComplexity/Helpers/Assembly.lean
# Helpers: the final assembly of the bit pigeonhole lower bound for Res(⊕) * `pcRefutable_of_blockSystem_zero`: a refutation of a block system with no blocks is a refutation of the base system; * `isRowLinear_one`: the constant `1` is row-linear; * the arithmetic of the parameter choice (`pow_bound`, `log_bound`, the natural number side conditions); * `assembly`: the three links of the chain give the exponential lower bound.

### PEqualNP/ProofComplexity/Helpers/BitPHP.lean
# Helpers: the rank of Res(⊕) refutations of the bit pigeonhole principle Every Res(⊕) refutation of the bit pigeonhole formula with `2 ^ l` holes has a line whose set of linear forms has rank at least `2 ^ l / 4`. This is Theorem 5.5 of Efremenko, Garlik and Itsykson, "Lower bounds for regular resolution over parities" (STOC 2024, ECCC TR23-187). The proof follows the plan of that paper (walk from the empty clause towards the axioms and keep the negation of the current line "locally consistent"), with the closure of a set of linear forms replaced by a lighter notion that needs no uniqueness s

### PEqualNP/ProofComplexity/Helpers/BlockRemoval.lean
# Helpers: block removal (Lemma 7.7 of arXiv:2609.23015) From a degree `D` refutation of the system extended by blocks of new variables, the weighted replay `pcDerivable_replay` with multiplier `f` and a substitution of degree at most `k` gives a derivation of `f` from the original system in degree `k * (D + 1)`. For each block the substitution comes from one of three cases: the low-rank substitution (hypothesis `H2`), constants that make the product of the block vanish (when `1` is in the span), or the cofactors of `f` (otherwise). The images of the axioms vanish at every Boolean point, so th

### PEqualNP/ProofComplexity/Helpers/BoolVanish.lean
# Helpers: polynomials vanishing on the Boolean cube are derivable Over `ZMod 2`, if `F` contains the Boolean axiom `X v * X v + X v` for every variable `v`, then every polynomial of total degree at most `d` that vanishes at every point of `σ → ZMod 2` is derivable from `F` in polynomial calculus of degree `d` (Lemma 3.2 of arXiv:2609.23015). * `mlin a`: the exponent vector `a` with every exponent clamped to at most `1`; * `boolDerivable_monomial`: `monomial a 1 + monomial (mlin a) 1` is derivable from the Boolean axioms in degree `d` when `a` has degree at most `d`; * `eq_zero_of_multilinear`

### PEqualNP/ProofComplexity/Helpers/ChainA.lean
# Helpers: from the bit pigeonhole system to the functional pigeonhole system `chainA`: for `l ≥ 2`, the bit decoder turns a polynomial calculus derivation of degree `B` from `bitPHPSystem m l` into a derivation of degree `B` from `funPHPSystem m (2 ^ l)`. The proof replays the derivation under the decoder. The image of a Boolean axiom is handled by the Boolean and row axioms in degree 2. The image of a pair axiom has degree `l`; its partial product over the first `k` bits is shown, for `2 ≤ k`, to agree in degree `k` with the sum of `X (i, j) * X (i', j')` over the pairs of holes that agree o

### PEqualNP/ProofComplexity/Helpers/ChainB.lean
# Helpers: no nonzero row-linear polynomial of small degree is derivable from bit pigeonhole The second link of the chain of Section 5 of arXiv:2609.23015 (unrefereed), on our own definitions. Let `f` be a nonzero row-linear polynomial of degree at most `k` in the bit variables, and suppose `f` is derivable from `bitPHPSystem m l` in degree `B`. 1. By the decoder lemma (a hypothesis of `chainB_of_decoder`, proved elsewhere), the decoded polynomial `bitDecoder m l f` is derivable in degree `B` from the functional pigeonhole system with `2 ^ l` holes. 2. Take a monomial `u0` of `f` of largest de

### PEqualNP/ProofComplexity/Helpers/ChainC.lean
# Helpers: from a Res(⊕) refutation of bit pigeonhole to a polynomial calculus refutation of a block extension `chainC`: a Res(⊕) refutation `π` of `BPHP m l` gives, for every `h ≥ 1`, a family of `π.length` blocks with affine inputs and a polynomial calculus refutation of the block extension of `bitPHPSystem m l`, of degree `max (2 * h + l) (4 * h + 1)`. Block `j` belongs to line `j` of `π`. All blocks have one input slot for every linear equation on the variables; the slot of an equation that is not in the line holds the zero input. The invariant: the block product of every line is derivable

### PEqualNP/ProofComplexity/Helpers/ChainC1.lean
# Helpers: from Res(⊕) lines to block products, the rule lemmas Every linear clause `C` gets a block whose inputs are the affine forms `eqPoly q`, `q ∈ C`, where `eqPoly q` is `1` exactly at the points that satisfy the equation `q`. The product of the block then stands for "the clause `C` is false", and the invariant of the simulation is: the block product of every line of the Res(⊕) derivation is derivable in low degree. * `pcDerivable_prod_absorb`: if `a u * Q` is derivable for every `u`, then so is `(∏ u, (1 + a u)) * Q + Q` (the telescoping identity, in derivation form); * `block_transfer`

### PEqualNP/ProofComplexity/Helpers/ChainC2.lean
# Helpers: the linear algebra behind semantic weakening If every Boolean point that satisfies the linear equation `q` satisfies some equation of the linear clause `D`, then the affine system "`q` holds and every equation of `D` fails" has no solution, so a combination of its equations is the contradiction `1 = 0`. In terms of the affine forms `eqPoly`: some equations of `D` have affine forms that sum to `1` or to the affine form of `q` (`lin_alternative`).

### PEqualNP/ProofComplexity/Helpers/ChainD.lean
# Helpers: a nonzero row-linear polynomial from a refutation with blocks This file checks the last step of Section 6 of arXiv:2609.23015 (unrefereed) on our definitions: a polynomial calculus refutation of degree `D` of the bit pigeonhole system extended by `M` blocks of accuracy `3 * l` with affine inputs gives a derivation, from the bit pigeonhole system alone and in degree `k * (D + 1)`, of a nonzero row-linear polynomial of degree at most `k` (`chainD`). The removal of the blocks with a multiplier `f` is the checked statement `L038`. This file supplies the multiplier: * `exists_param`: a s

### PEqualNP/ProofComplexity/Helpers/Completeness.lean
# Helpers: completeness of resolution with the exponential length bound The induction is on the set `S` of variables still free. Given an assignment `a` such that every assignment agreeing with `a` outside `S` falsifies a clause of `F`, there is a derivation of at most `2 ^ (|S| + 1) - 1` lines holding a clause falsified by `a` that mentions no variable of `S`.

### PEqualNP/ProofComplexity/Helpers/CookReckhow.lean
# Helpers: NP languages are the ranges of polynomially bounded proof systems Cook and Reckhow, J. Symb. Logic 44(1), 1979. A nonempty language is in NP exactly when it is the range of a polynomial-time function under which every member has a proof of polynomial length. * `cr_range_np`: the range of such a function is in NP; the verifier tests `f c = x`. * `cr_decode_cpt`: reading a self-delimiting pair `(x, w)` and answering `x` when the verifier accepts, a fixed string otherwise, is polynomial time. * `cr_code_length`: the length of the self-delimiting pair is polynomial in `|x|`. * `cr_np_ra

### PEqualNP/ProofComplexity/Helpers/Critical.lean
# Helpers: critical assignments of the pigeonhole formula and the wide clause lemma The argument is the simplified proof of Haken's theorem by Beame and Pitassi (FOCS 1996), arranged so that no refutation is ever restricted: everything is said about the one given refutation, relative to a partial matching `ρ` of pigeons to holes. * A critical assignment is an equivalence `e : Fin (n + 1) ≃ Option (Fin n)`: pigeon `i` sits in hole `j` when `e i = some j`, and the one pigeon with `e i = none` is left out. * `Imp ρ S C`: every critical assignment extending `ρ` that seats all pigeons of `S` satisf

### PEqualNP/ProofComplexity/Helpers/CrossRefutation.lean
# The 11-line Res(2, ⊕) refutation of the cross formula The formula on the variables `x, y, z, w` (`0, 1, 2, 3`) with the clauses `x ∨ y`, `z ∨ w` and the four clauses `¬a ∨ ¬b` for `a` in `{x, y}`, `b` in `{z, w}`. The refutation: six axioms, two and-introductions making the term `z = 0 ∧ w = 0`, two cuts on one-equation terms and one cut on the two-equation term.

### PEqualNP/ProofComplexity/Helpers/DegreeBound.lean
# Helpers: the polynomial calculus degree bound for functional pigeonhole over the two-element field, assembled from the reduction to matching moments and the extension theorem.

### PEqualNP/ProofComplexity/Helpers/DegSizeArith.lean
# Helpers: the closing links of the degree to size theorem for Res(⊕) Three statements of the plan `DegSizePlan`, proved here. * `complete_deg`: an unsatisfiable CNF formula of width at most `w` has a polynomial calculus refutation in every degree `D` with `w ≤ D` and `card V ≤ D`. The indicator polynomial of an assignment `a` is a multiple of the polynomial of a clause that `a` falsifies, of degree at most `card V`; one plus the sum of all indicators vanishes on the cube. * `eta_ge`: the binomial estimate `K / (2 (n + 1)) ≤ eta n K` for `1 ≤ K ≤ n + 1`. * `final_of_assembly_256`, `final_of_as

### PEqualNP/ProofComplexity/Helpers/DegSizeArithK.lean
# Helpers: the arithmetic of the degree to size theorem for inputs of degree `k` The degree `k` twin of the arithmetic of `DegSizeArith`. Everything here is about numbers: the proof system enters only through the assembly inequality, which is a hypothesis, with the number of lines replaced by a real number `S`. * `numMono_ratio_iter`, `eta_k_ge`: the binomial estimate `(1 / 2) * ((K - k + 1) / (n + 1)) ^ k ≤ eta_k n K k` for `k ≤ K ≤ n + 1`. It fails at `K = n + 2` (for `k = 1`: `numMono` is constant from `n` on, so `eta_k = 1 / 2`). * `eta_k_le_half`, `eta_k_le_one`, `eta_k_nonneg`, `one_sub_

### PEqualNP/ProofComplexity/Helpers/DegSizeAssembly.lean
# Assembly of L-pcx-042 (degree to size for Res(⊕)) The common multiplier (Theorem 4.3 (b)) and the simulation (Proposition 5.1) give the size criterion with `η` explicit; the arithmetic then gives the recorded bound.

### PEqualNP/ProofComplexity/Helpers/DegSizeGain.lean
# Approximation gain, greedy approximators and the common multiplier (links of L-pcx-042) Three links of the degree to size chain for Res(⊕), on the statements of `DegSizePlan`: * `gain` (Lemma 4.2 at `p = 2`): one more affine factor removes half of the rank one degree lower; * `greedy` (Theorem 4.3 (a)): `t` greedy factors bring the rank below `h_K * (1 - η) ^ t`; * `common` (Theorem 4.3 (b)): the common multiplier. Two upstream links are taken as explicit hypotheses, each quantified exactly as its statement in `DegSizePlan`: `Stmt41` (Lemma 4.1 as used) and `Stmt35` (Corollary 3.5 at `p = 2`

### PEqualNP/ProofComplexity/Helpers/DegSizeGainK.lean
# The counting core of degree to size, for inputs of degree at most `k` `DegSizeRank` and `DegSizeGain` prove the abstract counting core of L-pcx-042 for inputs `G` of degree at most one. This file proves the same chain for inputs of degree at most `k` (the input polynomial of a conjunction of at most `k` parity equations is a product of at most `k` affine polynomials). Nothing here depends on a proof system: only `DegClosed C D`. * `idem_k`: every polynomial `g` of degree at most `k` is idempotent modulo the closure, `g * g + g ∈ C`, in budget `2 * k ≤ D`. * `monoRank_mul`: Lemma 4.1 for ANY 

### PEqualNP/ProofComplexity/Helpers/DegSizePlan.lean
# Plan statements for L-pcx-042 (degree to size, Res(⊕), characteristic two, affine inputs) Scratch file of the planning leg. Nothing here is proved except two small glue facts (`pcClosure` is a submodule; it is `DegClosed`). Every `example : Prop` is a STATEMENT to be proved by a later leg, written on our definitions. Source of the mathematics: the unrefereed preprint arXiv:2610.00837 (Sections 3 to 6, with p = 2, r = 1), re-derived for our rules. Conventions. * `C` is the degree-`D` closure. All lemmas before the simulation use only the abstract property `DegClosed C D`, so they are formula-

### PEqualNP/ProofComplexity/Helpers/DegSizeRank.lean
# Two links of L-pcx-042: monotone normalised rank and rank retention, on `errRank` Both statements are copied from `Helpers/DegSizePlan.lean`. * `monoRank_used` (Lemma 4.1 as used) is `MonoRank.rank_ratio_monotone` applied to the space `annih C (zMul P G)` of all `f` with `m * f ∈ C` for every multiplier `m`, iterated from one step to `k ≤ k'`. * `rankRetention_used` (Corollary 3.5 at `p = 2`, affine inputs) is `rank_retention_closure` applied to the inputs indexed by the subtype of `G` and the multipliers indexed by the subtype of `H`. Glue proved here: absorption (`absorb`, Lemma A of the p

### PEqualNP/ProofComplexity/Helpers/DegSizeSim.lean
# Helpers for L-pcx-042: the simulation links (degree to size for Res(⊕)) The statements are the `example : Prop` items of `DegSizePlan` named Lemma A, Lemma A', the transfer step, Proposition 5.1 on our rules and its consequence for a refutation. Source of the mathematics: the unrefereed preprint arXiv:2610.00837, Section 5, at `p = 2`, re-derived for our rules (semantic weakening of one line, resolution on a linear form). * `absorb`: a member of a degree-closed space may be multiplied by any polynomial inside the degree cap. * `affine_idem`: `g * g + g` is in the space for every `g` of degre

### PEqualNP/ProofComplexity/Helpers/EchelonNF.lean
# Helpers: echelon normal form modulo a subspace Generic linear algebra on the monomial basis of `MvPolynomial σ (ZMod 2)`, used by the route to L-pcx-046 (helper H2). * `monoKey`, `MonoLt`: a well-founded linear order on exponent vectors that refines degree (key `a ↦ (a.degree, code a)` in `ℕ ×ₗ ℕ` with `code` an injection into `ℕ`). * `IsStd U a`: the monomial `a` is standard for the subspace `U`, i.e. `monomial a 1 ∉ U ⊔ span {monomial b 1 : MonoLt b a}`. * `nf U`: the projection onto the span of the standard monomials along `U`. It is the unique polynomial supported on standard monomials c

### PEqualNP/ProofComplexity/Helpers/ExpanderArith.lean
# Helpers: the arithmetic of the expander union bound (for L-pcx-043) `ArithStmt` holds with `s₀ = 100000` and `n₀ = 0`. With `N = n + 1` and `1 ≤ t ≤ n / s₀`: `C(N, r) ≤ (3 N / r)^r` (from `N^r / r!` and `r^r / r! ≤ e^r < 3^r`), the falling factorial ratio is at most `(10 t / N)^t`, so each term is at most `(23328000 t^2 / N^2)^t ≤ (1/4)^t`, and the geometric sum from `1` is at most `1/3`.

### PEqualNP/ProofComplexity/Helpers/ExpanderAssembly.lean
# Helpers: assembling L-pcx-043 from its parts The counting union bound. With `b = 8` permutations, a choice `σ` is bad when some left set `T` of at most `n / s₀` pigeons has fewer than `2 |T|` unique neighbours. The deterministic lemma (hypothesis `hT`) traps all 8 images of such a `T` in a set `Y` of `5 |T|` points; the permutation count (`PermCountStmt`) bounds the choices trapping `T` in `Y`, and the arithmetic (`ArithStmt`) shows the union bound is below the number of all choices. So some choice is good.

### PEqualNP/ProofComplexity/Helpers/ExpanderDet.lean
# Helpers: deterministic facts about the permutation graph (for L-pcx-043) * `permGraph_leftDegLe`, `permGraph_rightDegLe`: the graph of `b` permutations has left and right degree at most `b`. * `permGraph_trap`: if a left set `T` (with `5 |T| ≤ n + 1`) of the graph of 8 permutations has fewer than `2 |T|` unique neighbours, then all 8 images of `T` lie in one set of exactly `5 |T|` points. Counting edges by holes: `|unique| ≥ 2 |N| - 8 |T|` for the neighbourhood `N`, so `|N| < 5 |T|`, and the images lie in `N` together with the dropped point.

### PEqualNP/ProofComplexity/Helpers/ExpanderGraph.lean
# Helpers: the permutation model of a bounded-degree bipartite graph (for L-pcx-043) `b` permutations of `Fin (n+1)` give a bipartite graph with `n+1` pigeons and `n` holes: pigeon `i` is joined to hole `j` when some permutation sends `i` to `j` (the extra point `Fin.last n` is dropped). Every pigeon then has at most `b` holes and every hole at most `b` pigeons. L-pcx-043 shows by counting that some choice of `b = 8` permutations is a boundary expander. The interface statements of the counting proof are recorded here as `Prop` definitions so that the parts can be proved separately and assemble

### PEqualNP/ProofComplexity/Helpers/ExpanderPerm.lean
# Counting permutations that map a set into a set `permCount` proves `PermCountStmt`: the number of permutations of a finite type sending every point of `T` into `Y` is at most `Y.card.descFactorial T.card * (card α - T.card)!`. Proof: restrict each such permutation to `T`; the restriction is an injection `T → Y`, of which there are `Y.card.descFactorial T.card`. Two permutations with the same restriction differ by a permutation fixing `T` pointwise, and those are the permutations of the complement of `T`.

### PEqualNP/ProofComplexity/Helpers/ExpanderSupp.lean
# Helpers: the expansion closure of a set of holes, and peeling (for L-pcx-046) For a bipartite graph `G` (pigeons on the left, holes on the right) and a set of holes `H`: * a pigeon set `T` is contained in `H` (`ContainedIn G s H T`) when `T.card ≤ s` and every unique neighbour of `T` is in `H`; * `supp G s H` is the union of all pigeon sets contained in `H`; * `SuppClosed G s K S`: every `T ⊋ S` with `T.card ≤ s` has a unique neighbour outside `K ∪ N(S)`, where `N(S) = S.biUnion G`. On an `(s, 2)` boundary expander and with `H.card ≤ s`: `supp G s H` is itself contained in `H`, `2 * (supp G 

### PEqualNP/ProofComplexity/Helpers/FunGraphPHPReduction.lean
# Helpers: the pseudo reduction operator of functional graph pigeonhole (helper module, proofs only) Helper F6 of the route to L-pcx-049 (`notes/pcx-fun-graph-php-route.md`), the assembly, and the functional twin of `GraphPHPReduction`. For a bipartite graph `G` and a size bound `s`: * `funPseudoR G s`: the linear operator sending a monomial `a` to its echelon normal form modulo the functional local ideal of the support of the footprint `monoNbrs G a` (the holes adjacent to a pigeon of `a`); * `funPseudoR_monomial_eq_nf`, `funPseudoR_eq_nf`: on a polynomial whose monomials have a small footpri

### PEqualNP/ProofComplexity/Helpers/FunLocalNF.lean
# Helpers: the local normal form facts of functional pigeonhole (helper module, proofs only) Helper F5 of the route to the functional graph pigeonhole bound (`notes/pcx-fun-graph-php-route.md`, section 2.2), the functional twin of `LocalNF`. With `nf (funLocIdeal G S)` the echelon normal form modulo the polynomials vanishing on the functional points that respect every hole and seat every pigeon of `S`: * `nf_funLocIdeal_pigeons` (pigeon locality): the monomials of the normal form of a monomial `a` have their pigeons among the pigeons of `a` and `S`; * `nf_funLocIdeal_insert` (peel one pigeon):

### PEqualNP/ProofComplexity/Helpers/FunLocalSat.lean
# Helpers: functional local satisfiability on a pigeonhole graph (helper module, proofs only) Helper F4 of the route to the functional graph pigeonhole bound (`notes/pcx-fun-graph-php-route.md`), the functional twin of `LocalSat`. For a bipartite graph `G` and a set `S` of pigeons: * `funLocalSat G S α`: the point `α` satisfies `localSat G S` and no pigeon (of `S` or not) has two edges at different holes both with value `1`; * `funLocIdeal G S`: the polynomials vanishing at every such point. It contains `locIdeal G S`, the functional products, is closed under multiplication by a variable, grow

### PEqualNP/ProofComplexity/Helpers/General.lean
# Helpers: the general criterion linking Res(⊕) length to polynomial calculus degree The chain checked for bit pigeonhole, restated for an arbitrary CNF formula `F` of width at most `w` on finitely many variables. * `block_ax_cnf`: the axiom rule of the line simulation for `cnfSystem F`. The block of the linear clause of a clause `A` has the affine forms of the literals of `A` as inputs, and the polynomial of `A` is the product of `1 + (affine form)` over the literals, so telescoping over the literals and one multiple of the clause axiom give the block product. * `chainC_cnf`: a Res(⊕) refutat

### PEqualNP/ProofComplexity/Helpers/GraphPHPReduction.lean
# Helpers: the pseudo reduction operator of graph pigeonhole (helper module, proofs only) Helper H6 of the route to L-pcx-046 (`notes/pcx-046-route.md`), the assembly. For a bipartite graph `G` and a size bound `s`: * `pseudoR G s`: the linear operator sending a monomial `a` to its echelon normal form modulo the local ideal of the support of the holes of `a`; * `pseudoR_eq_nf`: on a polynomial of small degree whose monomials have their holes in `K ∪ N(supp K)`, the operator is the normal form modulo the local ideal of `supp K`; * `pseudoR_mul`, `pseudoR_axiom`, `pseudoR_one`: the three propert

### PEqualNP/ProofComplexity/Helpers/Greedy.lean
# Helpers: the greedy argument for Haken's theorem A refutation of the pigeonhole formula is fixed. For a partial matching `ρ` the clauses of the refutation that avoid `ρ` and are still wide on the free pigeons and free holes are the surviving clauses. A free pair that lies in the monotone image of a constant fraction of the surviving clauses is added to the matching; each such step multiplies the number of surviving clauses by at most `73 / 81`. After `(n + 1) / 3` steps a surviving clause still exists by the wide clause lemma, so the refutation has at least `(81 / 73) ^ ((n + 1) / 3)` clause

### PEqualNP/ProofComplexity/Helpers/LiftClassCount.lean
# The counting piece of the plan for L-pcx-074 `stmtCount : LiftClass.StmtCount`. A choice misses an entry when its pair at every block of the entry lies in the set of the entry. The choices missing one entry are at most a `(4/5)^w` fraction of all choices, so a short list leaves a choice that misses no entry.

### PEqualNP/ProofComplexity/Helpers/LiftClassL2.lean
# The piece `StmtL2` of the plan for L-pcx-074 A semantic refutation of `F` all of whose sets depend on at most `k` variables gives a resolution refutation of `F`, with no weakening rule, of width at most `3 * k`. A set `A` depending on `U` is represented by the full clauses on `U` (`cl U x`, one literal for each variable of `U`, false at `x`) for the points `x` of `A`. Since the system has no weakening rule, the invariant carried along the semantic derivation is subsumption: for every point `x` of `A`, some subclause of `cl U x` has a derivation of width `3 * k`. The inference case and the la

### PEqualNP/ProofComplexity/Helpers/LiftClassPlan.lean
# Plan for L-pcx-073 (a size against cross-incidence bound for Res(⊕) on a lifted formula) Nothing here is a recorded lemma. This file fixes the definitions and the interface statements so that the parts of the proof can be written independently, and proves the final assembly (`assembly`, the recorded statement of L-pcx-073 word for word) from those statements. The method has no probability and no affine substitution. The gadget `ipGadget` has ten zeros and six ones, listed as `zeroPt` and `onePt`. A choice `c : V → Fin 10 × Fin 6` picks one zero and one one for every block. An assignment `x :

### PEqualNP/ProofComplexity/Helpers/LiftQuadAsm.lean
Small facts, the round and the assembly for L-pcx-072, on the definitions and interface statements of `LiftQuadDefs`.

### PEqualNP/ProofComplexity/Helpers/LiftQuadChain.lean
# L-pcx-072, legs A1 and A2: the subspace chain lemma and the step relation Conjecture until the checker accepts it. Proves `StmtChain` and `StmtStep` of `Helpers.LiftQuadDefs`. The chain lemma is proved on the reversed list, with the target space generalised: along `z :: r` (each space inside the NEXT one plus a vector, some entry `⊥`), for every space `W` and `1 ≤ k ≤ dim (E z ⊓ W)`, a nonzero vector of `E z ⊓ W` lies in `k` entries. The next entry `z'` has `dim (E z' ⊓ (E z ⊓ W)) ≥ dim (E z ⊓ W) - 1`, so induction on `r` with `W := E z ⊓ W` and `k - 1` gives the rest.

### PEqualNP/ProofComplexity/Helpers/LiftQuadDefs.lean
# Plan for L-pcx-072 (quadratic size at constant F2 degree) Nothing here is a recorded lemma: everything below is conjecture until the checker accepts it. This file fixes the definitions and the interface statements for the quadratic size bound on the lifted systems of `Helpers.LiftRankPlan`, and proves the induction and the final assembly from those statements. The argument (a reading of the printed proof, rebuilt for our rules). Fix a lifted system on an `(s, δ)` boundary expander. A frozen system also fixes the gadget values of a set `K₀` of blocks to `β`. A generalised derivation (`GDeriv`

### PEqualNP/ProofComplexity/Helpers/LiftQuadGood.lean
# Leg D of L-pcx-072: keeping local consistency (`StmtGoodStep`) Conjecture until the checker accepts it. Let `K' = insert j K₀`. A set `T` of at most `s` equations with unique neighbours in `K'` has `δ * |T| ≤ |K'| ≤ |K₀| + 1`, so `2 * |T| ≤ s`. Take such a set `A` of largest size. For any other such `T`, `T ∪ A` has at most `s` equations and its unique neighbours lie in `K'` (`uniqueNbrs_ustar`), so by maximality `T ⊆ A`. `Good` solves `A` by some `x₀` agreeing with `β` on `K₀`; put `b = x₀ j`. For any `U` of at most `s` equations, `peel` relative to `K'` from `x₀` gives a solution agreeing 

### PEqualNP/ProofComplexity/Helpers/LiftQuadPath.lean
# L-pcx-072, leg B: the walk to a medium line (`StmtPath`) Conjecture until the checker accepts it. A port of `Helpers.LiftRankWidth` to frozen covers (`FCovers`) and generalised derivations (`GDeriv`), with a walk along `Step` added. * `QSmall`: a line with a frozen cover of at most `s / 3` equations. Semantic axioms are small. * `walk_of_gderiv`: by induction on the derivation, every entry that is not small starts a walk (a `Sublist` of the derivation, `Step` at each link) ending at a falsifiable line with a cover of at most `s` equations and no cover of at most `s / 3`. * `not_small_empty`:

### PEqualNP/ProofComplexity/Helpers/LiftQuadSubst.lean
# Leg C of L-pcx-072: substitution and pruning (`StmtSubst`) Conjecture until the checker accepts it. The substitution `σ` fixes the three bits of block `j` other than `u` to constants that force gadget value `b` (`ip2_stifled`) and sets bit `(j, u)` to the affine form that makes `f = a` false. On vectors over the two-element field it is an affine map `x ↦ lin x + kk`, so the image of an equation is again an equation (`sEq`, obtained by duality), with `LinEqSat y (sEq q) ↔ LinEqSat (σ y) q`. The pruning (`prune_deriv`) is stated for any map of assignments with such an equation image that turns

### PEqualNP/ProofComplexity/Helpers/LiftRankPlan.lean
# Plan for L-pcx-065 (low F2 degree does not bound the rank of Res(⊕) refutations) Nothing here is a recorded lemma. This file fixes the definitions and the interface statements so that the parts of the proof can be written independently, and proves the final assembly from those statements. The family. A linear system over the two-element field: equations `i : Fin m`, variables `j : Fin N`, the support of equation `i` is `G i` for a `BipGraph m N`, the right side is `c i`. It is lifted by the inner product gadget on two pairs of bits: the variable `j` becomes the four Boolean variables `(j, 0)

### PEqualNP/ProofComplexity/Helpers/LiftRankSmall.lean
# Small parts of L-pcx-065 Proofs of four interface statements of `Helpers.LiftRankPlan`: * `rename_rank`: pulling a line back along a renaming keeps its rank (the indicator vectors are moved by the linear equivalence of precomposition with the renaming); * `rename_pc`: renaming the variables keeps polynomial calculus refutations; * `dependency`: more equations than variables give a nonempty set of supports that cancel; * `formula_pc`: a set of equations whose supports cancel and whose right sides sum to one gives a polynomial calculus refutation of the lifted formula in degree `4 * b`.

### PEqualNP/ProofComplexity/Helpers/LiftRankWidth.lean
# L-pcx-065, the width part: `StmtWidth` from the closure theorem Every Res(⊕) refutation of the lifted linear system on an `(s, δ)` boundary expander has a line `C` with `δ * s < 3 * linRank C`. The argument works with `Covers` directly. * Axioms are covered by one equation, a resolvent by the union of the covers of its premises, a weakening by the cover of its premise. * No set of at most `s` equations covers the empty line: such a set is satisfiable in the gadget values (peel unique neighbours), and the gadget is onto. * So some line `C` has a cover `U` of at most `s` equations and no cover

### PEqualNP/ProofComplexity/Helpers/Lin.lean
# Helpers: resolution over linear equations Soundness of Res(⊕), and the critical complexity of its lines on the pigeonhole formula.

### PEqualNP/ProofComplexity/Helpers/LinBridge.lean
# Helpers: the list-based Res(lin) of `Defs/Search.lean` inside the finite-set Res(⊕) Each list line becomes its finite set of equations. A list resolvent `C ++ D` is a weakening of the finite-set resolvent, so one line costs at most two.

### PEqualNP/ProofComplexity/Helpers/LinKAssembly.lean
# Middle assembly for L-pcx-054 (degree to size for Res(k, ⊕)) The assembly inequality and the general theorem of `LinKPlan`, with the upstream statements of the plan (the simulation of a refutation, the arithmetic) taken as hypotheses in the exact form of the plan's `example`s. Nothing here is a recorded lemma.

### PEqualNP/ProofComplexity/Helpers/LinKAssemblyK.lean
# Degree to size for Res(k,+), with one hypothesis left The general theorem of `LinKAssembly.lean` with the arithmetic statement discharged; only the simulation of a refutation stays a hypothesis.

### PEqualNP/ProofComplexity/Helpers/LinKBit.lean
# L-pcx-061: Res(k, ⊕) (termwise weakening) is not polynomially bounded on bit pigeonhole The chain: * `clause_derivable`: the polynomial of every clause of `BPHP m l` is derivable from `bitPHPSystem m l` in degree `3 * l`. With `P` the clause polynomial of pigeons `i`, `i'` and hole `α`, and `A` the axiom `∏ t, (1 + X (i, t) + X (i', t))`: `P = P * A + P * (1 + A)`, the first summand is a multiple of an axiom and the second vanishes on the cube. * `transfer`: a degree `D` derivation from `cnfSystem (BPHP m l)` replays from `bitPHPSystem m l` in degree `D + 3 * l`. * `bphp_not_refutable`: with

### PEqualNP/ProofComplexity/Helpers/LinKFinal.lean
# Final assembly of L-pcx-054 (Res(k, ⊕) is not polynomially bounded on functional pigeonhole) The general degree to size theorem for Res(k, ⊕) (the plan `LinKPlan`) enters as a hypothesis, `StmtLinK`. From it, the expanders of L-pcx-043 and the degree bound L-pcx-049 on the functional pigeonhole formula: * `fun_exp`: for every `k ≥ 1` an explicit bound `exp (c * n) ≤ π.length` for all large `n`; * `fun_not_poly`: the statement of L-pcx-054. With `b`, `s₀`, `n₀` the constants of L-pcx-043, `w = max b 2` and the degree `D = (n / s₀) / w`, the constant is `c = ρ ^ k / (32 k s₀ w)` with `ρ = 1 / 

### PEqualNP/ProofComplexity/Helpers/LinKGrow.lean
# Res(k, ⊕) with growing k on functional pigeonhole (L-pcx-059) The assembly of L-pcx-054 with `k` not fixed. With `b`, `s₀` the constants of L-pcx-043, `w = max b 2` and `B = 16 * s₀ * w ^ 2`, one expander `G` on `n + 1` pigeons and `n` holes serves every `k ≥ 1` with `B ^ (2 * k) ≤ n` at once: * `graph_bound`: the bound `exp (ρ ^ k / (32 k s₀ w) * n) ≤ π.length` on a given expander, with `ρ = 1 / B` and the threshold on `n` explicit in `k`; * `root_arith`: when `B ^ (2 * k) ≤ n`, the fourth power of `n / (B ^ k * k)` is at least `n` (so the exponent is at least the fourth root of `n` over `3

### PEqualNP/ProofComplexity/Helpers/LinKOne.lean
# Helpers: Res(1, ⊕) with termwise weakening is Res(⊕) A linear clause goes up to the line of its one-equation terms; a line whose terms have at most one equation goes down to the linear clause of its equations, except that a line holding the empty term (which is true) goes down to the equation `0 = 0`. Each rule of one system maps to one step of the other, so lengths are kept.

### PEqualNP/ProofComplexity/Helpers/LinKPlan.lean
# Plan for L-pcx-054: degree to size for Res(k, ⊕), and the weakening step proved Part 1 (PROVED here). The one new mathematical fact of the extension of L-pcx-042 from Res(⊕) to Res(k, ⊕) is the weakening step of the simulation for a term. With `termPoly T = ∏ e ∈ T, eqPoly e` (the indicator of the term `T`, of degree at most `T.card`): * `vanish_mem`: a degree-closed space holds every polynomial of degree at most `D` that vanishes on the Boolean cube. Everything below is this lemma plus a semantic check; * `weak_term_mul`, `weak_term`: case (a) of `IsLinKWeakening`. If `T` implies `S` then `

### PEqualNP/ProofComplexity/Helpers/LinKSim.lean
# The simulation of a Res(k, ⊕) refutation in polynomial calculus Helper module (proofs only, no statement may use it). The composition of the rule steps (transfer, axiom and cut in `LinKSimA`, and-introduction in `LinKSimAnd`, termwise weakening in `LinKSimWeak`) with the induction over a derivation (`LinKSimDrv`): the statement of the plan for a derivation and for a refutation.

### PEqualNP/ProofComplexity/Helpers/LinKSimA.lean
# Helpers for L-pcx-054: the transfer step, the axiom rule and the cut rule of Res(k, ⊕) Three of the link statements of `LinKPlan`, each proved exactly as stated there: * `transfer_k`: the transfer step for inputs of degree at most `k`, budget `K + t * k + r`; * `step_ax_k`: the axiom rule, budget `K + t * k + w` with `1 ≤ k`; * `step_cut_k`: the cut rule, budget `K + 2 * t * k + 2 * k`. They are the degree `k` twins of `DegSizeSim.transfer`, `DegSizeSim.step_ax` and `DegSizeSim.step_res`. The reusable pieces are exported for the other rules: `totalDegree_one_add_le_k`, `totalDegree_prod_le_k

### PEqualNP/ProofComplexity/Helpers/LinKSimAnd.lean
# Helper for L-pcx-054: the and-introduction step of the Res(k, ⊕) simulation Helper module, proofs only. The statement proved is the `example : Prop` of `LinKPlan` whose docstring begins "The and-introduction rule", with the transfer step of `LinKPlan` taken as a hypothesis (`step_andIntro_of`). With `P = ∏ j, (1 + qM j)`, `g₁ = termPoly T₁`, `g₂ = termPoly T₂`: * `and_half`: `(1 + g₀) * P * f` is in the space, by transfer through a premise `L` all of whose terms other than `T₀` are in the conclusion. Budget `K + deg P + 2 * k ≤ D` beside the budget of the transfer itself; * `step_andIntro_of

### PEqualNP/ProofComplexity/Helpers/LinKSimDrv.lean
# Helpers for L-pcx-054: the simulation of a Res(k, ⊕) derivation from the four rule steps Helper module, proofs only. The statements are the `example : Prop` items of `LinKPlan` named "The simulation of a derivation" and "Its consequence for a refutation". The four rule steps (axiom, cut, and-introduction, termwise weakening) are taken as hypotheses, with the bodies of the corresponding `example : Prop` items of `LinKPlan` copied verbatim into the local names `AxRule`, `CutRule`, `AndRule`, `WeakRule`; the two statements proved are `SimDrv` and `SimRef`, also verbatim copies. * `drv_card_le`:

### PEqualNP/ProofComplexity/Helpers/LinKSimWeak.lean
# Helper module: the termwise weakening step of the Res(k, ⊕) simulation Proofs only, no definitions. The statement proved is the "termwise weakening rule" of `LinKPlan`, from the transfer step of `LinKPlan` taken as a hypothesis. * `weak_span_degree_le`: a member of the span of polynomials of degree at most `k` has degree at most `k`; * `weak_lineInputs_degree_le`: the inputs of a line whose terms have at most `k` equations have degree at most `k`; * `weak_appr_degree_le`: the approximator `∏ j, (1 + qs j)` over `Fin t`, each `qs j` of degree at most `k`, has degree at most `t * k`; * `weak_c

### PEqualNP/ProofComplexity/Helpers/LinKSplit.lean
# Helpers: the case split in Res(k, ⊕) with termwise weakening Termwise weakening lets a term imply ONE term of the conclusion (or the disjunction of its one-equation terms). The case split, a term `T` implying a disjunction of several terms of more than one equation, is not a primitive. This file shows what it costs. * `taut_line`: the tautology `{f = 0} ∨ {f = 1}` is one weakening away from any line. * `rewrite_term`: a term is rewritten into any term it implies in one line. * `split_one`: a term `T` with `T.card + 1 ≤ k` splits on one linear form in five lines. * `split_tree`: a decision tr

### PEqualNP/ProofComplexity/Helpers/LinKStrength.lean
# Helpers: what Res(k, ⊕) with termwise weakening contains Three checks that the definition is not accidentally weak. A derivation with terms of at most `k` equations is one with terms of at most `k'` equations for `k ≤ k'`, so Res(⊕) sits inside every Res(k, ⊕) with `1 ≤ k`. The `k`-DNF resolution Res(k) maps line by line into Res(k, ⊕): a literal `(v, s)` goes to the equation `v = s`, weakening and and-elimination become termwise weakening, and-introduction and cut go to the rules of the same name. And termwise weakening contains both syntactic weakenings: adding terms, and shrinking one ter

### PEqualNP/ProofComplexity/Helpers/LinKTrivial.lean
# Helpers: Res(k, ⊕) with full semantic weakening is trivial Once `k` reaches the clause width, an unsatisfiable formula with `m` clauses has a derivation of the empty line with at most `2 * m + 1` lines: the axioms, the tautology whose terms say "clause `C` is false", and one cut against each axiom.

### PEqualNP/ProofComplexity/Helpers/LinKWire.lean
# Wiring of L-pcx-054 (Res(k, ⊕) on functional pigeonhole) Everything except the simulation of a refutation is proved: the counting core (`DegSizeGainK`), the arithmetic and soundness (`DegSizeArithK`), the assembly inequality and the general theorem (`LinKAssembly`), and the final assembly on the expander (`LinKFinal`). This file composes them, with the simulation of a refutation as the one hypothesis.

### PEqualNP/ProofComplexity/Helpers/LinKWitness.lean
# Helpers for L-pcx-055: a Res(k, ⊕) refutation of the functional pigeonhole formula exists Monotonicity of Res(k, ⊕) derivations in `k`, and the chain: unsatisfiable, so resolution refutes it (L-pcx-005), so Res(⊕) does (L-pcx-013), so Res(1, ⊕) does (L-pcx-052), so Res(k, ⊕) does for every `k ≥ 1`.

### PEqualNP/ProofComplexity/Helpers/LinSim.lean
# Helpers: Res(⊕) simulates resolution line by line

### PEqualNP/ProofComplexity/Helpers/LocalNF.lean
# Helpers: the local normal form facts on a pigeonhole graph (helper module, proofs only) Helper H5 of the route to L-pcx-046 (`notes/pcx-046-route.md`, section 1.5). With `nf (locIdeal G S)` the echelon normal form modulo the polynomials vanishing on the points that respect every hole and seat every pigeon of `S`: * `nf_locIdeal_holes` (locality): the monomials of the normal form of a monomial `a` have their holes among the holes of `a` and the neighbours of `S`; * `nf_locIdeal_insert` (peel one pigeon): adding a pigeon `p` with a neighbour `j` that is neither a neighbour of `S` nor a hole of

### PEqualNP/ProofComplexity/Helpers/LocalSat.lean
# Helpers: local satisfiability on a pigeonhole graph (helper module, proofs only) Helper H4 of the route to L-pcx-046 (`notes/pcx-046-route.md`). For a bipartite graph `G` and a set `S` of pigeons: * `localSat G S α`: the point `α` respects every hole and seats every pigeon of `S`; * `locIdeal G S`: the polynomials vanishing at every such point. It contains the Boolean axioms, the hole products and the pigeon clauses of `S`, is closed under multiplication by a variable, grows with `S`, and does not contain `1` when `S = ∅`; * `monoHoles G a`: the holes of the edges of a monomial; * `pigeonCla

### PEqualNP/ProofComplexity/Helpers/LowRankBlock.lean
# Helpers: low rank block products (Lemma 7.6 of arXiv:2609.23015) For affine polynomials `g 1, ..., g s` over `ZMod 2` whose span has dimension `r ≤ h (k + 1)`, there are coefficient polynomials `c u i` of degree at most `k` such that each `g i * ∏ u, (1 + ∑ i', c u i' * g i')` has degree at most `h (k + 1) + 1` and vanishes on the Boolean cube. Proof: take a basis `F` of the span, split it into `h` blocks of size `k + 1`, and use the telescoping identity `∏ a < n, (1 + G a) = 1 + ∑ a < n, G a * ∏ b < a, (1 + G b)`.

### PEqualNP/ProofComplexity/Helpers/Matching.lean
# Helpers: partial matchings of pigeons to holes The empty matching is valid, a valid matching stays valid when a free pigeon is seated in a free hole, and the wide clause lemma relative to a valid matching.

### PEqualNP/ProofComplexity/Helpers/MomentExt.lean
# Helpers: extending consistent moment families on partial matchings Rows `ι`, columns `κ`. A partial matching is a finite set of cells with distinct rows and distinct columns. This file proves, with no topology, the filling statement behind the extension of `k`-consistent families of `ZMod 2` values on partial matchings. Plan (all sums are over `ZMod 2`): * `bd c T = ∑ v ∉ T, c (insert v T)` for any function `c` on finite sets, `bd_bd`; * `Exact K k`: every function supported on the `k`-element members of `K` with `bd c = 0` is `bd g` for a `g` supported on the `(k+1)`-element members of `K`;

### PEqualNP/ProofComplexity/Helpers/MomentReduction.lean
# Helpers: reduction of the polynomial calculus degree bound for the functional pigeonhole principle to a statement about moments of partial matchings The file reduces the statement "the functional pigeonhole system has no polynomial calculus refutation of degree `B` over `ZMod 2`" to a purely combinatorial statement, `MomentExt`, about families of values in `ZMod 2` indexed by partial matchings. * `staticSpan F k`: the linear span of the monomial multiples of the polynomials of `F` of total degree at most `k` (the static, Nullstellensatz style, closure in degree `k`). * `pcDerivable_mem_stati

### PEqualNP/ProofComplexity/Helpers/MonoRank.lean
# Monotonicity of a normalised rank for subspaces closed under variable multiplication Source of the statement: arXiv:2610.00837 (unrefereed), Lemma 4.1. The proofs here are ours. Let `Z` be a linear subspace of the polynomial ring in finitely many variables over a field, and let `c k` be the dimension of the image of the polynomials of total degree at most `k` in the quotient by `Z` (equivalently the codimension of `Z ∩ V_k` in `V_k`). Suppose that, up to a degree bound `K`, * multiplying a member of `Z` of degree below `K` by a variable stays in `Z`, and * every multiple `x^d * (X i ^ 2 - X 

### PEqualNP/ProofComplexity/Helpers/ParityLine.lean
# Helpers: the parity line of a set of pigeons For a set `S` of pigeons, the linear equation "the sum of all variables of the pigeons of `S` equals `|S|` modulo two" is implied by seating all of `S`, and every set of pigeons whose seating implies it contains `S`.

### PEqualNP/ProofComplexity/Helpers/PCToolkit.lean
# Helpers: a toolkit for polynomial calculus over the two-element field Basic facts about `PCDerivable`: * `pcDerivable_mono`: more axioms and a larger degree bound keep derivations; * `pcDerivable_mul_left`: a derived line may be multiplied by any polynomial `q`, at the cost of raising the degree bound to `q.totalDegree + g.totalDegree`; * `pcDerivable_eval_eq_zero`, `pcRefutable_no_common_zero`: soundness; * `pcDerivable_replay`: a substitution of polynomials of degree at most `T` for the variables, together with a multiplier `w` of degree at most `s`, turns a derivation of degree `D` into o

### PEqualNP/ProofComplexity/Helpers/PhpFinal.lean
# Final assembly of L-pcx-017 (Res(⊕) refutations of the pigeonhole formula are long) Two links of the chain enter as hypotheses, stated here as propositions: * `Stmt046`: the pigeonhole formula on a boundary expander has no polynomial calculus refutation of low degree; * `Stmt047`: a Res(⊕) refutation of `PHP m N` restricts to one of `graphPHP G` of at most twice the length. From them, the expanders of L-pcx-043 and the degree to size theorem of L-pcx-042: * `php_exp`: an explicit bound `exp (c * n) ≤ π.length` for all large `n`; * `php_not_poly`: no polynomial bounds the length. With `b`, `s

### PEqualNP/ProofComplexity/Helpers/PseudoReduction.lean
# Helpers: the pseudo-reduction criterion for polynomial calculus degree lower bounds `not_pcRefutable_of_pseudoReduction`: Razborov's criterion (1998). A linear operator `R` on polynomials over `ZMod 2` that kills every axiom of degree at most `D`, that satisfies `R (X v * m) = R (X v * R m)` for every monomial `m` of degree less than `D`, and that does not kill `1`, witnesses that the system has no polynomial calculus refutation of degree `D`.

### PEqualNP/ProofComplexity/Helpers/RankRetention.lean
# Helpers: rank retention for families of linear maps with the three-term property Let `Φ` be an additive family of linear maps `U → W` indexed by a group `G` in which every element is its own negative (for instance `G = (ι → ZMod 2)` and `Φ c = ∑ i, c i • M i`). Write `K c = ker (Φ c)`. Additivity alone gives `K a ⊓ K b ≤ K (a + b)`. The family has the *three-term property* when `K (a + b) ⊓ (K a ⊔ K b) ≤ K a` for all `a b`, that is, a vector killed by `Φ (a + b)` which splits as a vector killed by `Φ a` plus a vector killed by `Φ b` is killed by `Φ a` (and then, by symmetry, by `Φ b`). Main 

### PEqualNP/ProofComplexity/Helpers/Recomb.lean
# Helpers: recombination at a hyperplane, rank form (L-pcx-075) * Composition of derivations (`deriv_append`): a derivation from `B` whose axioms are axioms of `A` or lines of an earlier derivation from `A` continues that derivation. * Inserting one equation into every line is a homomorphism of derivations (`insert_derivation`). * Mapping every line through a map of equations that comes from a map of points and sends the two equations `f = 0`, `f = 1` to two opposite equations maps derivations to derivations, one extra weakening line per resolution (`map_derivation`). * The affine substitution

### PEqualNP/ProofComplexity/Helpers/RefIndex.lean
# Index description of Res(⊕) derivations `IsLinDerivation A π` is equivalent to a statement about the lines of `π` by index: every line is an axiom, a resolvent of two later lines, or a weakening of one later line.

### PEqualNP/ProofComplexity/Helpers/Resolution.lean
# Helpers: basic facts about resolution derivations Used by the lemma files of the proof complexity program. Nothing here is a recorded statement.

### PEqualNP/ProofComplexity/Helpers/Restrict.lean
# Helpers: Res(⊕) is closed under restriction Substituting a partial assignment `ρ` into a linear equation keeps its free variables and folds the set ones into the constant. A Res(⊕) derivation from `F` maps line by line, at most two new lines per old line, to a Res(⊕) derivation from the restriction of `F` by `ρ`.

### PEqualNP/ProofComplexity/Helpers/Retype.lean
# Helpers: re-typing a Res(⊕) refutation of the pigeonhole formula to the edges of a graph Every equation over the variables `Fin m × Fin N` is pulled back to the edge variables of a bipartite graph `G` by dropping the non-edge variables from its support (that is, substituting false for them). An assignment of the edge variables extends by false to all variables, and the pulled back equation holds under an assignment exactly when the original holds under its extension. A Res(⊕) derivation from `PHP m N` maps line by line, at most two new lines per old line, to a Res(⊕) derivation from `graphPH

### PEqualNP/ProofComplexity/Helpers/RowLinear.lean
# Helpers: the row-linear space and a common kernel of affine restrictions This file checks the counting core of Section 6 of K. Braun, "An exponential lower bound for the bit pigeonhole principle in resolution over parities" (arXiv:2609.23015, unrefereed), namely the dimension count behind its Lemma 6.4 (with the dimension half of its Lemma 6.3 and the lower bound half of its Lemma 5.4). Variables are `b (i, t)` for a row (pigeon) `i : Fin m` and a bit `t : Fin l`, over `ZMod 2`. * `rowLinear m l k` is the span of the monomials of degree at most `k` that use at most one variable of each row, 

### PEqualNP/ProofComplexity/Helpers/SizeBound.lean
# Helpers: the clause-counting size bound for the bit pigeonhole principle in Res(⊕) The bit pigeonhole formula with `2 ^ l + 1` pigeons and `2 ^ l` holes is minimally unsatisfiable: dropping the clause of the pigeons `i`, `i'` and the hole `α` leaves a formula satisfied by the map that sends `i` and `i'` to `α` and the other pigeons one to one onto the other holes. A sound proof system cannot refute a satisfiable formula, so every Res(⊕) refutation lists every clause of the formula, and the empty clause on top of them. With `n = 2 ^ l` holes this is `n * (n + 1 choose 2) + 1` lines, of order 

### PEqualNP/ProofComplexity/Helpers/SizeWidth.lean
# Short resolution refutations give narrow ones: the choice of parameters With `n` variables and a refutation of `S ≥ 2` lines, take the fatness threshold `d` and the exponent `b` both equal to `t = ⌊√(2 n ln S)⌋ + 1`. Then `S (1 - t / 2n) ^ t < 1`, so the counting induction `main` of `SizeWidth1` gives width `k + 2 t ≤ k + 8 √(n ln S)`.

### PEqualNP/ProofComplexity/Helpers/SizeWidth1.lean
# Short resolution refutations give narrow ones: the combinatorial part The system of `Defs/ProofComplexity.lean` has no weakening rule, so the argument runs with two notions of our own: * `Der F W C`: the clause `C` has a derivation from `F` in which every clause has at most `W` literals (a real derivation, no weakening); * `SDer F π`: the list `π` is a derivation with weakening allowed at every line. Restricting by a literal keeps this notion line by line (`SDer.restrict`), which the real notion does not. `main` is the counting induction: a weakened refutation with few fat clauses gives a re

### PEqualNP/ProofComplexity/Helpers/SmallPhpLin.lean
# The smallest pigeonhole formula has no one-line Res(+) refutation Helper module (proofs only, no statement may use it). A derivation of one line is a single axiom, and no clause of `PHP 2 1` is empty.

### PEqualNP/ProofComplexity/Helpers/ThreeCnf.lean
# Helpers: from a CNF formula of width `w` to a 3-CNF formula, keeping polynomial calculus degree ## What is defined For a CNF formula `F : Set (Clause V)` and a number `w`, the formula `to3 F w : Set (Clause (V ⊕ (↥F × Fin (w + 1))))`. The new variables are the pairs `(C, j)` of a clause `C` of `F` and a position `j ≤ w`. With `l_0, ..., l_{k-1}` the literals of `C` in the order of `C.toList`, the variable `(C, j)` is meant to say "the literals `l_0, ..., l_{j-1}` are all false". The clauses of `to3 F w`, for every clause `C` of `F`: * start: `{(C, 0)}`, one positive literal; * step, for ever

### PEqualNP/ProofComplexity/Helpers/ThreeCnfFamily.lean
# Conditional assembly of L-pcx-048 (a 3-CNF family hard for Res(⊕)) One link of the chain enters as a hypothesis: `PhpFinal.Stmt046`, the statement of L-pcx-046 (the pigeonhole formula on a boundary expander has no polynomial calculus refutation of low degree). From it, the expanders of L-pcx-043, the 3-CNF conversion of `Helpers/ThreeCnf.lean` and the degree to size theorem of L-pcx-042: * `graphPHP_unsat`: the pigeonhole formula on a graph with more pigeons than holes is unsatisfiable; * `card_graphPHP_le`: with left and right degrees at most `b`, it has at most `m + m * b * b` clauses; * `

### PEqualNP/ProofComplexity/Helpers/ThreeCnfFamilyK.lean
# Conditional assembly of L-pcx-060 (a 3-CNF family hard for Res(k, ⊕)) The degree `k` twin of `Helpers/ThreeCnfFamily.lean`. Two links enter as hypotheses: `PhpFinal.Stmt046`, the statement of L-pcx-046, and `LinKFinal.StmtLinK`, the general degree to size theorem for Res(k, ⊕). * `backLine_refutation`: a Res(k, ⊕) refutation of a formula renamed along an equivalence of the variables pulls back, line by line, to one of the original formula of the same length; * `to_fin_k`: a finite-variable 3-CNF formula renamed to the variables `Fin n`; * `graph3_exp_k`: for every `k ≥ 1` and all large `N`, 

### PEqualNP/ProofComplexity/Helpers/WeakPhpBase.lean
# The base bound for the pigeonhole formula with any number of pigeons (L-pcx-053) A Res(⊕) refutation of `PHP m N` restricts to one of the pigeonhole formula on a graph `G` (L-pcx-047), which has no low degree polynomial calculus refutation when `G` is a boundary expander (L-pcx-046); the degree to size theorem then bounds the length from below in terms of the number of edges, at most `b * m` for left degree at most `b`. With no pigeons the exponent is `0` and the bound reads `1 ≤ 2 * π.length`. With a pigeon the expansion of a single pigeon gives the graph an edge, so the number of edges is 

### PEqualNP/ProofComplexity/Helpers/WideClause.lean
# Helpers: a medium clause is wide For a clause `C` whose least implying set `S` has `t` pigeons, with `f` free pigeons, the monotone image of `C` holds at least `t * (f - t)` pairs of a free pigeon and a free hole: for `i` in `S` take a critical assignment leaving `i` out and falsifying `C`, and swap `i` with each free pigeon `j` outside `S`.

### PEqualNP/Search/Helpers/Duplicator.lean
# Helpers: a Duplicator strategy rules out narrow resolution refutations Used by the refutation of `L-alg-002`. This is the easy direction of Atserias and Dalmau (J. Comput. System Sci. 74(3), 2008): if Duplicator has a strategy in the existential (k+1)-pebble game on a formula, the formula has no resolution refutation of width at most k. A partial assignment is a consistent finite set of literals: `(v, b) ∈ ρ` means `ρ` sets `v` to `b`. It falsifies a clause `C` when it sets every literal of `C` false.

### PEqualNP/Search/Helpers/Graph.lean
# Helpers: graphs with numbered edges, for Tseitin formulas Used by the refutation of `L-alg-002`. Vertices are `Fin m`, edges are `Fin n` (the edges are the variables of the Tseitin formula), and each edge has two different ends.

### PEqualNP/Search/Helpers/L003Bridge.lean
# Helpers: a Res(+) size lower bound for 3-CNFs refutes the candidate 3 premise L-alg-003 If for every polynomial some unsatisfiable 3-CNF needs more Res(+) lines than the polynomial allows, then no polynomial bounds Res(lin) refutations of unsatisfiable 3-CNFs: the bridge L-pcx-018 turns a Res(lin) refutation into a Res(+) refutation at most twice as long.

### PEqualNP/Search/Helpers/RectConv.lean
# Helpers: from Res(lin) refutations to rectangle dags A Res(lin) refutation with lines of at most `w` equations and coefficients bounded by `M` gives a rectangle dag for the same formula, for any split of the variables, whose size is the length of the refutation times a polynomial in `(2 * card V * M + 1) ^ w`. This is the standard simulation (Sokolov 2017, Beame and Whitmeyer 2025). Each line is cut into pieces: the points falsifying the line on which the first player's partial sums of the equations take a fixed value vector. Each piece is a rectangle. A piece of a derived line is covered by

### PEqualNP/Search/Helpers/ResLinQ.lean
# Helpers: soundness of Res(lin) over the integers Used by `L-lib-081`.

### PEqualNP/Search/Helpers/SemanticWeakening.lean
# Helpers: what semantic weakening gives to dag-like Res(lin) over the integers Used by the refutation of `L-alg-004`. The weakening rule of `IsResLinQDerivation` is semantic. Two consequences: * a conjunction of literals is one equation with coefficients `1`, `-1`, `0` (`agreeEq`), so a line can say "some clause of the formula is falsified", and for an unsatisfiable formula that line is implied by anything; * an equation that falsifies every literal of a clause is cut from the head of a line with three lines per literal (`cut`), reusing the line once per literal. Together (`short_refutation`)

### PEqualNP/Search/Helpers/SplitGrid.lean
# Helpers: the split grid, a graph of degree at most 3 that keeps a big component For every `s` there is a graph with all degrees at most 3 such that deleting any `s` edges leaves a component with more than half of the vertices. The graph is the split grid: vertices `a(i,j)` and `b(i,j)` for `i, j < M`, row edges `a(i,j) - a(i,j+1)` (cyclic in `j`), column edges `b(i,j) - b(i+1,j)` (cyclic in `i`), and link edges `a(i,j) - b(i,j)`. We take `M = 3 s + 2`.

### PEqualNP/Search/Helpers/Tseitin.lean
# Helpers: Tseitin formulas on graphs with numbered edges Used by the refutation of `L-alg-002`. The Tseitin formula of a graph with charge 1 at one vertex `v0` and 0 elsewhere says that at each vertex the number of true edges is odd exactly at `v0`. It is unsatisfiable (each true edge is counted at both of its ends), its clauses have at most 3 literals when every vertex has degree at most 3, and Duplicator has a strategy in the pebble game on it whenever deleting few edges always leaves a component with more than half of the vertices.

### PEqualNP/Search/Helpers/BW/Bridge.lean
# Helpers: from rectangle dags for bit pigeonhole to abstract rectangle dags (L-lib-090) A point of `BPHP (n + 1) l` with `l = 2 t` splits into two halves: the first player's `t` columns and the second player's `t` columns. A rectangle maps to the pair of its projections. This turns a rectangle dag into an abstract one of the same length, and the core bound `adag_lower` then gives a superpolynomial lower bound.

### PEqualNP/Search/Helpers/BW/Core.lean
# Helpers: the core of the Beame-Whitmeyer rectangle-dag bound (L2, L5 to L8) Uses only the four stubs `eqd_rank`, `eqd_pair`, `rank_bound` (and the definitions).

### PEqualNP/Search/Helpers/BW/Count.lean
# Helpers: counting solutions of edge lists (L3a, L3b, L3c, L4) Adding an edge not implied by `E` cuts the solutions of `E` by exactly `2 ^ t`; hence the solutions of `E` are at most a `(2 ^ t) ^ rank E` fraction. A list of distinct edges between different pigeons has length at most `4 * rank ^ 2`.

### PEqualNP/Search/Helpers/BW/Defs.lean
# Helpers: the shared interface for the Beame-Whitmeyer rectangle-dag bound (L-lib-090) Bit pigeonhole with `n + 1` pigeons. Each player holds `t` bits of every pigeon's hole label: a `Half n t` is `Fin (n + 1) → Fin t → Bool`. An edge is an ordered pair of pigeons. Edge lists are written NEWEST FIRST: adding an edge is `e :: E`.

### PEqualNP/Search/Helpers/BW/Restricted.lean
# Helpers: restricted resolution over linear equations for bit pigeonhole (L-lib-091) Lines of width at most `4 l` with coefficients at most `2 ^ l` convert to rectangle dags with a blowup of `2 ^ O(l ^ 2)`, which the Beame-Whitmeyer bound still beats.

### PEqualNP/Search/Helpers/BWTri/Bridge.lean
# Helpers: from triangle dags for bit pigeonhole to abstract triangle dags (L-lib-105) A point of `BPHP (n + 1) l` with `l = 2 t` is the join of two halves (`BW/Bridge.lean`). A set of points maps to the set of pairs of halves whose join lies in it; a triangle maps to an abstract triangle. This turns a triangle dag into an abstract one of the same length, and the core bound `tdag_lower'` gives a superpolynomial lower bound.

### PEqualNP/Search/Helpers/BWTri/Core.lean
# Helpers: the core of the Beame-Whitmeyer triangle-dag bound (L-lib-105) The rectangle core of `BW/Core.lean` with triangles in place of rectangles. A node is a set `T` of pairs of halves of the form `{(x, y) | a x < b y}`. The fold (Algorithm 1) works with slices `{y ∈ Y | (x, y) ∈ T}`; the counting bound (Lemma 5.6, Algorithm 2) picks a `y` with the largest label `b y`, so that every `x` with a nonempty slice is paired with it.

### PEqualNP/Search/Helpers/CP/TriDag.lean
# Helpers: from cutting planes refutations to triangle dags Helper module (proofs only). The falsified set of a cutting planes line is a triangle for every split of the variables; the falsified set of a clause line is the set of points falsifying the clause; every rule is sound pointwise. Hence the falsified sets of the lines of a derivation, in the same order, form a triangle dag (Hrubes and Pudlak 2017; Sokolov 2017). The Boolean axioms have an empty falsified set, entered as a sink of any clause, so the formula must be nonempty: a refutation forces that, by soundness.

### PEqualNP/Search/Helpers/CPComplete/Complete.lean
# Completeness of cutting planes Every unsatisfiable set of clauses over a finite variable type has a cutting planes refutation (Cook, Coullard and Turan 1987). Decision tree over the variables: for a partial assignment `ρ` on `ds`, derive the clause line saying some variable of `ds` differs from `ρ`. Leaves come from a falsified axiom weakened by Boolean axioms; two children on `u` are added (the two literals of `u` sum to the line `0 ≥ -1`) and divided by `2`.

### PEqualNP/Search/Helpers/Flatten/Basic.lean
# Flattening a tree-like Res(lin) derivation into a list derivation A tree-like derivation is written out as a list, newest line first: the conclusion on top of the flattened subtrees. The flattened list is a derivation, and its head is the conclusion.

### PEqualNP/Search/Helpers/Hierarchy/Draft.lean
# DRAFT: a sum-of-squares wall for parity systems (definitions and statements only) A design draft of seat-lib-1's pricing leg. NOTHING here is a result of the fleet. The statements are `def ... : Prop`, to be falsified and priced, not proved. The two theorems at the end of the first section are routine soundness facts, proved in full, kept only as a check that the definitions can be worked with. The pricing is in `notes/sa-sos-wall-pricing.md`. Conventions. * A parity system is a set of `PEqualNP.ProofComplexity.LinEq V`: the pair `(S, b)` says that the number of true variables of `S` is odd 

### PEqualNP/Search/Helpers/Hierarchy/Faithful.lean
# Helper module: the sign encoding of a parity system is faithful (proofs only) The polynomial system `xorSystem F` has a common real zero exactly when the parity system `F` has a satisfying assignment. A zero has every coordinate `1` or `-1` by the sign equations, and `-1` is read as `true`.

### PEqualNP/Search/Helpers/Hierarchy/Kernel.lean
# Helper module: a signed block kernel is positive semidefinite (proofs only) A real kernel `K` with `K i i = 1`, symmetric, and multiplicative along nonzero entries (`K i k = K i j * K j k` when both factors are nonzero) is a direct sum of rank one blocks `s i * s j`. Its quadratic form is therefore a sum of squares, one for each block. The proof picks a representative `rep i` of the block of `i` and shows `∑ i, ∑ j, c i * c j * K i j = ∑ q, (∑ i, if rep i = q then c i * K i q else 0) ^ 2`. The hypothesis that the entries are `0`, `1` or `-1` is not used.

### PEqualNP/Search/Helpers/Hierarchy/Root.lean
# The sum-of-squares wall on the definitions of the root Helper module (proofs only, no statement may use it). The wall proved on the draft definitions (`Draft.lean`, `Wall.lean`, with the kernel lemma of `Kernel.lean`), transported to the same definitions under the definitions root (`Defs/SearchSoS.lean`).

### PEqualNP/Search/Helpers/Hierarchy/TseitinWidth.lean
# Width of Gaussian refutations of Tseitin parity systems `tseitinXorWidth`: the statement `TseitinXorWidth` of the draft, as written there. If deleting any `2 * k` edges of `G` leaves a component with more than half of the vertices, and the component of the charged vertex in `G` itself has more than half of the vertices, the Tseitin parity system of `G` has no refutation by adding equations with every line on at most `k` variables. The proof. Every derived line is the sum of the vertex equations over a set `U` of vertices: its variables are the edge boundary of `U` and its right side is "the 

### PEqualNP/Search/Helpers/Hierarchy/Wall.lean
# The sum-of-squares wall for parity systems, step P5 and the wall A parity system with no Gaussian refutation of width `d` has a pseudo-expectation of degree `2 * D` for every `D` with `2 * D ≤ d` (`sosWallDual_of`), hence no sum-of-squares refutation of that degree (`sosWall_of`). Both are proved from one hypothesis, `Wall.KernelPSD`: a real kernel with entries in `{0, 1, -1}`, symmetric, with unit diagonal and multiplicative along its nonzero entries is positive semidefinite. That statement mentions no polynomial; it is proved elsewhere and is an explicit hypothesis here. Known mathematics 

### PEqualNP/Search/Helpers/Hierarchy/WallClosure.lean
# The sum-of-squares wall for parity systems, step P1: Gaussian closure and the value of a set Pure combinatorics on `XorDerivable`. For a parity system `F` with no Gaussian refutation of width `d`, the value `val F d S` of a finite set `S` is `1` when `(S, false)` is derivable in width `d`, `-1` when `(S, true)` is, and `0` otherwise. The facts proved here: the value is well defined (not both are derivable), it is `1` at the empty set, and adding a derivable line multiplies the value by the sign of that line (`val_symmDiff`, `val_symmDiff_mul`). Known mathematics (Grigoriev 2001; Schoenebeck 

### PEqualNP/Search/Helpers/Hierarchy/WallFunctional.lean
# The sum-of-squares wall for parity systems, steps P2 and P3: the functional The functional `pE F d` on real polynomials: on a monomial with exponent vector `a` it is the value (`Wall.val`) of the set `oddSupp a` of variables with odd exponent. It is defined on all polynomials, with no truncation. Proved here: its value on a product, that it kills every multiple of `X v * X v - 1` (in every degree), and that it kills `q * xorPoly e` for an equation `e` of the system when the product has total degree at most `2 * D ≤ d`. Known mathematics (Grigoriev 2001; Schoenebeck 2008). Nothing here is a r

### PEqualNP/Search/Helpers/PCSim/Incomplete.lean
# Helpers for L-lib-110: bounded-width Res(⊕) is incomplete on 3-CNFs For a width bound `k`, let `D = max (2 * k + 2) (k + 3)`. The 3-CNF `to3 (graphPHP G) w` on an expander `G` (L-pcx-043) with enough pigeons has no polynomial calculus refutation of degree `D` (L-pcx-046 carried by `to3_pc_lower`). Renamed to the variables `Fin n`, a Res(⊕) refutation with every line of at most `k` equations pulls back line by line (an image, so the number of equations does not grow) to one of the original formula, and L-lib-109 turns that into a polynomial calculus refutation of degree `D`: a contradiction.

### PEqualNP/Search/Helpers/PCSim/Sim.lean
# Helpers for L-lib-109: a width `k` Res(⊕) refutation gives a polynomial calculus refutation The approximator of a line `L` sends position `j < k` to the affine form of the `j`-th equation of `L` (in the order of `L.toList`) and pads with `0`. With `f = 1`, `K = 0` and `t = k`, the theorem `DegSizeSim.simulation_refutation` gives the refutation in degree `max (2 * k + 2) (k + w)`, once each line's approximator times the affine form of any of its equations is in the closure: that product is `P * (e * e + e)` with `P` of degree at most `k`.

### PEqualNP/Search/Helpers/RUP/Quad.lean
# Helpers: the bound of the trivial resolution without a constant Helper module, proofs only. Used by `L-lib-112`. The bound `4 * (card V + 1)` lines per learned clause is at most `(2 * card V + 1) ^ 2` when there is a variable. With no variable every clause is empty, a nonempty run forces the empty clause into the formula, and one line is enough.

### PEqualNP/Search/Helpers/RUP/Trivial.lean
# Helpers: a clause learned by unit propagation has a short input resolution derivation Helper module, proofs only. Used by `L-lib-111`. This is the trivial resolution of Beame, Kautz and Sabharwal (2004), done with subclauses because the resolution of the definitions has no weakening rule: if `C` is RUP over clauses each of which is an axiom or has a subclause among the lines of a derivation, the derivation extends by at most `4 * (card V + 1)` lines to one holding a subclause of `C`. The tree-shaped `UPForces` proofs are first flattened to a `UPChain`: a duplicate-free list of propagated lit

### PEqualNP/Search/Helpers/RUPWitness/FromResolution.lean
# Helpers: a resolution derivation, read as a run of clause learning, is a RUP run Every line of a resolution derivation is RUP over the input and the lines before it: an axiom is RUP since assuming its literals false falsifies it outright; a resolvent of `C` and `D` on `v` is RUP since its literals false make `C` force `v` by unit propagation, and then every literal of `D` is false.

### PEqualNP/Search/Helpers/Tree/Closure.lean
# Helpers for L-lib-103: the closure lemma `nc T Ψ` counts, with repetition, the entries of the list `Ψ` that touch a free pigeon of `T` (not closed). The closure lemma: from any `T0` there is `T ⊇ T0` at which every entry of `Ψ` is closed (touches no free pigeon) or dense (touches at least `r`), and the potential `|T| + r * nc T Ψ` does not grow. Each step adds the fewer than `r` free pigeons of one sparse entry, which closes that entry (and all its copies).

### PEqualNP/Search/Helpers/Tree/Count.lean
# Helpers for L-lib-103: counting over the cube of free pigeons Pigeons `ι`, `l` bits per hole. For a set `T` of touched pigeons and a point `x`, the cube `Om x T` is the set of points that agree with `x` on the bits of the pigeons of `T` (every other bit is free). An equation touches the free pigeon `i` if it has a nonzero coefficient on some bit of `i`; `kT T e` counts those pigeons (pigeon density). * `half_bound` (C1): an equation that touches a free pigeon holds on at most half the cube. * `dense_bound` (C2): an equation touching at least `128 K^2` free pigeons holds on at most a `1/(4K)`

### PEqualNP/Search/Helpers/Tree/Delayer.lean
# Helpers for L-lib-103: the touched-injective Delayer The Delayer's state is a set `T` of touched pigeons and a list `Φ` of coin equations; its set is `DX T Φ`, the points that put the pigeons of `T` in different holes and falsify every entry of `Φ`. The invariant `DGood r K T Φ` (pigeon density, threshold `r`): * `Φ` has at most `K` entries; * every entry is closed (touches no free pigeon) or dense (touches at least `r`); * the potential `|T| + r * nc T Φ` is at most `r * |Φ|` (so `|T| ≤ r * |Φ|`); * `DX T Φ` has a point. With `128 Kmax^2 ≤ r` and `8 (r Kmax)^2 ≤ 2^l`, a Good state with `K ≤

### PEqualNP/Search/Helpers/Tree/Game.lean
# Helpers: the Prover-Delayer game for tree-like Res(lin) over the integers A Delayer is a predicate `Good c S` on a coin count `c` and a set `S` of points. Reading a tree from the root toward the leaves, the Delayer keeps a set `S` of points falsifying the current line. At a resolution node every point of `S` falsifies one of the two first equations of the premises, and the Delayer either keeps `c` coins on one side or keeps `c - 1` coins on both sides; at a weakening node `S` stays as it is; a Good set with a coin is never inside the falsified set of an axiom line. Then the tree has at least

### PEqualNP/Search/Helpers/Tree/LOF.lean
# Helpers: anti-concentration of a linear form over pigeons placed in hole sets Points are `y : ι × Fin l → Bool`, the hole of pigeon `i` is `fun b => y (i, b)`. The domain `Dom q P T` places every pigeon `i` of `P` in a hole of `T i` and fixes the others as in `q`. An integer form with a nonzero coefficient on some bit of every pigeon of `P' ⊆ P` takes a fixed value on few points of the domain: with each `T i` of size `M ≥ 3 2^l / 4`, the count `N` satisfies `N ^ 2 (|P'| + 1) ≤ 8 |Dom| ^ 2`, that is `N ≤ sqrt 8 |Dom| / sqrt (|P'| + 1)`. Proof: for every pigeon of `P'` choose inside its hole s

### PEqualNP/Search/Helpers/Width/LO.lean
The Erdos-Littlewood-Offord bound (Erdos 1945): with `k` nonzero integer coefficients, a fixed value of the 0/1 linear form is taken by at most `C(k, k/2)` points, so `count^2 * k ≤ 4^k`. Proof: flip the coordinates with negative coefficient, observe the solution set is an antichain, apply Sperner, then bound the central binomial coefficient.

### PEqualNP/Search/Helpers/Width/Walk.lean
# Helpers: a width lower bound for Res(lin) over the integers on the bit pigeonhole formula A walk from the empty line toward the axioms keeps a point that falsifies the current line and is injective on a closure set of pigeons. Counting over the free bits (with the Erdos-Littlewood-Offord bound `lo_bound`) shows the walk can always continue, and an axiom line can never be reached.
