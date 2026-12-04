# Recall deck

Retrieval practice for the two repositories. Cover the answer, say it out loud, then check.
Cards are grouped by source; add new cards in later rounds.

## GRH-compact — architecture

**G1. What does `grh-compact` claim to prove?**
The Generalized Riemann Hypothesis for all Dirichlet L-functions, in the form
`L(s,χ) ≠ 0` for `Re s > 1/2` (except the principal pole at `s=1`), plus RH for ζ.

**G2. Name the five exported theorems.**
`riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`,
`LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive`.

**G3. What is the proof spine in one line?**
Theta-lift covolume comparison → ★ inequality on a weighted prime count → one-sided bound →
Landau's lemma → zero-free half-plane → GRH.

**G4. What are "columns" and "rows"?**
Columns: algebraic modular forms on a definite unitary group `U(k)`.
Rows: good cusp forms on an indefinite unitary group `U(r)`, `r = k + m − 1`.

**G5. State the seesaw identity.**
For a ramified column `φ`, the restricted definite chain of its theta lifts equals a nonzero
constant (independent of `φ` and the twist) times the indefinite chain of lifts of the
Poincaré series of `φ`.

**G6. Theorem A (short forms)?**
There are small integral projected Poincaré series that span the ramified columns, and any
family of translates has index at most `#t · dim(Column) · budget`.

**G7. Theorem B (enough forms)?**
A set of at most `5 · dim(rows) · log(1+b²)` translates spans all but a `4/b²` fraction of the
rows.

**G8. Theorem C (long forms)?**
If `n ≥ (1−4/b²)·dim(rows)` independent rows have index `≤ δ` and covolume `≤ e^V`, then
`dim(rows)·(h_main − 3fa log⁴ b) ≤ V + 2δ`.

**G9. State the ★ inequality.**
`D.m * D.remainder ≤ D.logB^2 * D.budget`, i.e. `m · prime error ≤ (log b)² · f a log³ b`.

**G10. How does `primeError` connect to L-functions?**
Its Mellin transform has poles at zeros of the relevant L-functions; a one-sided bound
`primeError(x) ≤ x^{β−1}` therefore forbids zeros with `Re s > β` (Landau's lemma).

**G11. What is the window lemma for?**
It finds `x₁ ∈ [t, t²]` where a linear combination of prime errors is `≤ e^{−t}`, avoiding a
pointwise prime number theorem in arithmetic progressions.

**G12. What is `HasLogBound`?**
A typeclass `D.HasLogBound u F l` meaning `|F| ≤ exp(l)` if `u=true`, and `exp(l) ≤ F` if
`u=false`; it gives a calculus for comparing monomials in the scales.

**G13. What are tops and thick places?**
Tops: infinite places of `E = K(ζ)` whose class mod `N₀` is `1`. Thick: a subset satisfying a
three-term spacing/independence condition.

**G14. What are the scales?**
`log b ≪ x ≪ x₁ ≪ b`, concretely `(log b)^100 ≤ x`, `x^(10^6) ≤ x₁`, `x₁^(10^6) ≤ b`.

## GRH-compact — library

**G15. `src/Lib` vs `src/New`?**
`Lib` (573 files): background not in Mathlib, written for the proof; imports no `New`.
`New` (219 files): the actual argument and the three theorems.

**G16. Which Lib area supplies Landau's lemma?**
`Lib/Analytic/Landau/PolarLandau.lean`.

**G17. What is `B_dR`?**
Fontaine's `p`-adic period field: a filtered field with a Galois action, containing the period
`t` with `φt = pt`, `gt = χ(g)t`; used to formulate de Rham representations.

**G18. What is a Kisin module?**
A Breuil–Kisin module: a finite free module over a subring of `A_inf` with a Frobenius and a
height condition, classifying crystalline `p`-adic Galois lattices.

**G19. What does Chebotarev supply here?**
Existence/density of primes with prescribed Frobenius; used to choose places and to attach
Galois representations.

**G20. What is the Siegel–Weil formula used for?**
It identifies a theta integral with an Eisenstein series in the convergent range, giving
inner-product and non-vanishing information for theta lifts.

**G21. Name four `src/Lib` areas beyond analysis.**
Adelic, ClassField, Cohomology, Shimura, PadicHodge, Weil, SiegelWeil, DiscreteSeries, CM,
Cyclotomic, GaloisRep (any four).

**G22. What is the role of `PadicHodge` in the proof?**
It supplies local `ℓ`-adic Hodge theory (crystalline conditions, Kisin lattices, period
matrices) needed for Selmer/Ribet and the construction of twists.

## OpenAI/math/lean — shape

**O1. How large is the Lean library?**
188,622 `.lean` files under `lean/OAI/`, 30 discipline directories, one Lake package.

**O2. What is `formalization.yaml`?**
The catalog of 225 main declarations, each with `declaration`, `file`, `comparator_config`;
plus 186 source paper entries.

**O3. What is in `lean/docs/NNN.md`?**
A scope note for one formalized family: paper links, a "Scope" section stating exactly what is
and is not formalized, and a table of comparator statements.

**O4. What is a Comparator statement?**
An independent restatement of a theorem in `ComparatorChallenges/*.lean` with `sorry`,
importing a minimal interface; Comparator checks the library proof against it.

**O5. Name the five largest OAI disciplines by file count.**
Analysis (29,354), NumberTheory (29,312), AlgebraicGeometry (24,361), Combinatorics (16,640),
Computability (16,253).

**O6. Which discipline has the most catalogued main results?**
Analysis (57), then Geometry (33), Combinatorics (31), Computability (23), Probability (20).

## OpenAI/math/lean — batch 1 results

**O7. 003 — what is the quasi-Riemann hypothesis result?**
All Dirichlet L-functions are zero-free in `Re s > 7/8`, uniformly in modulus/character; also
finite-order Hecke L-functions over `Q(√−3)`, and a uniform `c/log q` gap for Landau–Siegel
zeros.

**O8. 007 — what is the technical hypothesis in the Elliott result?**
At least one multiplicative function is uniformly nonpretentious against every Dirichlet
character twist `χ(n)n^{it}` with `|t| ≤ N`.

**O9. 009 — what does Bogomolov–Pop reconstruction recover?**
A function field (transcendence degree ≥2) and its constants from pro-ℓ abelian-by-central
Galois data / mod-ℓ Milnor K-theory, up to Frobenius and ℓ-adic unit scaling.

**O10. 012 — what is the joint Dickman law?**
`log P⁺(n)/log n` and `log P⁺(n+1)/log n` are asymptotically independent with Dickman
marginals, in ordinary natural density; hence the two orderings each have density 1/2.

**O11. 015 — what does "no escape of mass" mean here?**
The volume-weighted torus packet measures stay tight and converge weakly to Haar probability
measure; no mass escapes to infinity.

**O12. 020 — what are the three named ingredients?**
Number-field factorization, determinant estimates with adaptive auxiliary primes, and explicit
low-degree geometry.

**O13. 008 — what algebraic object is proved free?**
The rational Grothendieck–Teichmüller Lie algebra with the Ihara bracket, freely generated by
one element in each odd weight `3,5,7,…`.

**O14. 013 — what is Ostmann's inverse Goldbach statement?**
No finite modification of the primes is a sumset `A+B` with both `A,B` having at least two
elements.

**O15. 017 — what is the exact irrationality exponent of π?**
Exactly 2: for every `ε>0`, eventually `|π−p/q| ≥ q^{−2−ε}`.

**O16. 021 — what is Jacobsthal's function bound?**
Every interval of length `Ck²/(log log(3k))²` contains an integer coprime to any modulus with
at most `k` distinct prime factors; `C` absolute.

**O17. 023 — what is the main term in Patterson's cubic Gauss sum moment?**
`(6/5)c_* X^{5/6}/log X`, with `c_*=(2π)^{2/3}/(3Γ(2/3))`; all primary Eisenstein primes,
unconditional.

**O18. 024 — what regular-variation consequence is proved for totients?**
`V(cx)/V(x) → c` for every fixed `c>0`, where `V(x)` counts distinct totient values `≤ x`.

**O19. 025 — what is the order of the shortest Egyptian fraction expansion?**
`Θ(log log b)` terms for every `a/b` with `1≤a<b`; the number of exact `k`-term expansions of 1
grows like `exp(exp(Θ(k)))`.

**O20. 026 — density of large prime gaps?**
For every fixed `C`, a positive proportion of consecutive prime gaps exceed `C log p_n` in every
sufficiently large initial segment.

**O21. 027 — what exactly does the Lean artifact formalize?**
Only a supporting compatibility result for the marked-surface construction (seam equations);
not the integral-point existence or Zariski density.

**O22. 028 — what is the Gaussian moat result?**
For every step bound `D`, connected components of the Gaussian-prime distance-≤`D` graph are
uniformly bounded; no infinite bounded-step walk.

**O23. 032 — state the CM Hodge result.**
Every rational Hodge class on a complex CM abelian variety is algebraic; the CM action on
rational `H¹` decomposes into rank-one pieces over CM fields preserving the Hodge filtration.

**O24. 033 — which branch of Iitaka subadditivity is formalized?**
The negative-fiber branch: if the fiber's log Kodaira dimension is `−∞`, the total is `−∞` and
all positive-degree log pluriform sections vanish.

**O25. 039 — what is the logical form of the Nagata result?**
For `r≥10` very general points, `∑m_i<d√r` holds simultaneously for all curves/multiplicities
outside one countable union of proper Zariski-closed exceptional sets; not for every point
configuration.

**O26. 047 — what is the affine-cancellation counterexample?**
An explicit complex affine fourfold `A` with `A[w] ≅ C[x₁,…,x₅]` but `A ≇ C[x₁,…,x₄]`.

**O27. 049 — what polynomial counterexample is constructed?**
A degree-five polynomial in four complex variables that is not a coordinate but becomes one
after adjoining a variable; every fiber is `A³` but no fiber is rectifiable.

**O28. 050 — what bundle property fails on `P¹×P¹`?**
Certain ample rank-two bundles admit no smooth Hermitian metric of strictly Griffiths-positive
curvature, despite being ample after power pullbacks/twists.

**O29. 052 — what does an integrable tangent splitting give?**
A product decomposition of the universal cover; on rationally connected projective manifolds,
the summands are automatically integrable.

**O30. 058 — what is the formalized bounded-domain result?**
A bounded semialgebraic domain with a proper holomorphic cocompact action is smooth and
biholomorphic to a bounded symmetric domain; the full universal-cover classification is not
formalized.

**O31. 066 — what exactly does the Lean artifact prove?**
Only compactness of chart-field retractions for weights with `∑a_iw_i=1`; not the bounded klt
complement or uniform Cartier-section theorem.

**O32. 071 — what are the two parts of the circle-domain result?**
Every plane domain is conformally a circle domain; a circle domain with conformally removable
boundary is rigid (every conformal equivalence to another circle domain is Möbius).

**O33. 072 — what is Brennan's interval?**
`|φ'|^s` is area-integrable for `4/3 < s < 4`; additionally `B_S(−2)=1` and `B_b(−1)<1/4`.

**O34. 073 — state Falconer in one line.**
For compact `E ⊂ R^d` with `dim_H E > d/2`, the Euclidean distance set has positive Lebesgue
measure; now in every `d≥2`.

**O35. 075 — what is the `L log L` conclusion?**
Symmetric Fourier partial sums converge a.e. to `f` along the full sequence for every
`f ∈ L log L(T)`.

**O36. 076 — what is ultraflatness of Littlewood polynomials?**
For every large `N` and `η>0`, some `±1` polynomial has modulus `≤(1+η)√N` on the whole unit
circle; merit factors are unbounded.

**O37. 079 — what is the main PDE statement?**
Sogge's local smoothing for the Euclidean wave equation in every `n≥2`, with arbitrarily small
Sobolev loss above the sharp threshold.

**O38. 081 — what forces uniform rectifiability?**
A uniform `L²` bound for the `n`-dimensional Riesz transform over all positive hard truncations,
for `n`-Ahlfors–David regular measures in higher codimension.

**O39. 082 — what estimate does the triangular Hilbert transform satisfy?**
`L³×L³ → L^{3/2}` maximal and annular `r`-variation bounds (`r>2`) with an absolute constant.

**O40. 083 — what is the uniform Hilbert-transform statement?**
Short Hilbert transforms along `K`-Lipschitz unit vector fields have a universal `L²` bound for
lengths `≤1/(10^6K)`, uniformly in the inner cutoff.

**O41. 084 — what does the Erdős similarity construction achieve?**
For each `q∈(0,1)`, compact `E⊂[0,1]` of measure `>1−η` containing no affine copy of `{q^n}`.

**O42. 085 — what is the centered-disk maximal function bound?**
`‖∇Mf‖₁ ≤ C‖∇f‖₁` for `f∈W^{1,1}(R²)`, with `Mf` finite a.e., locally `W^{1,1}`, and globally
integrable weak gradient.

**O43. 087 — state the two Mahler inequalities and their equality cases.**
Symmetric: `|K||K°| ≥ 4^n/n!`, equality for Hanner polytopes. General: `|K||(K−z)°| ≥
(n+1)^{n+1}/(n!)^2`, equality for simplices.

**O44. 088 — what projection-body conjecture is proved, and what counterexample is given?**
Petty's projection-volume conjecture (ellipsoids uniquely minimize `|ΠK|/|K|^{n−1}` for `n≥4`);
a product of two 10-simplices beats the 20-simplex, disproving Brannen's simplex maximum.

**O45. 089 — what distortion is guaranteed for planar graph metrics in `L₁`?**
A universal constant `C`, independent of vertex count and edge-length ratios; bounded treewidth
gives `C(k)`.

**O46. 090 — what lattice is universally optimal in the plane, and for which potentials?**
The density-one triangular lattice, for every nonnegative completely monotone function of
squared distance (plus Riesz `0<s<2`, Coulomb, and spherical log energy consequences).

**O47. 091 — state log-Brunn–Minkowski.**
For origin-symmetric convex `K,L` and `0≤t≤1`, the logarithmic Wulff combination satisfies
`|(1−t)K +_0 tL| ≥ |K|^{1−t}|L|^t`.

**O48. 092 — what is the worst-case covering density order?**
`Θ(n log n)`: every convex body has a lattice covering of density `≤ C n log n`, and some
symmetric bodies require `≥ c n log n`.

**O49. 094 — what is the `L_p` dimension-reduction exponent?**
For `D>1`, dimension `d=n^{o(1)}`; quantitatively `exp(C(log n)^{γ(p)})` with `γ(p)=2−p` for
`p<2` and `1−2/p` for `p>2`. Exact `D=1` needs `Θ(n²)`.

**O50. 095 — what disproves the generalized Lax conjecture?**
An explicit hyperbolic polynomial of degree 20 in 23 variables whose hyperbolicity cone has no
finite semidefinite lift.

**O51. 096 — what is the Gaussian propeller bound?**
Sum of squared Gaussian first moments over any finite measurable partition is `≤ 9/(8π)`;
three `120°` sectors in `R²` extended orthogonally attain equality.

**O52. 097 — what is the Euclidean Steinitz–Bergström bound?**
Any finite sequence in the unit ball of `R^d` has signs making every prefix `≤ C√d`, independent
of length; zero-sum families can be permuted for unsigned prefixes.

**O53. 098 — what is the Lang–Plaut counterexample?**
A compact doubling subset of Hilbert space (doubling constant `≤76800`) with no bi-Lipschitz
embedding into any finite-dimensional Euclidean space.

**O54. 099 — what is the edit-distance `ℓ₁` distortion scale?**
`exp(Θ(√(log d · log log d)))` for strings of length `≤d`, uniformly over alphabets of size ≥2.

**O55. 100 — what does the tetrahedron cylinder cover disprove?**
Bang's half-area cylinder-covering bound: a finite cylinder cover of the regular tetrahedron has
total base area strictly below half the smallest projection area.

**O56. 102 — state the Unique Games theorem in reduction form.**
For every `ε,δ∈(0,1/2)`, a deterministic poly-time reduction from 3SAT gives bipartite unique
games with value `≥1−ε` on satisfiable and `≤δ` on unsatisfiable inputs, alphabet `F₂^s`,
constraints translations.

**O57. 103 — what class equality is proved?**
`L = RL = BPL` in an explicit polynomial-time logspace Turing-machine model.

**O58. 104 — what algorithm complexity do mean-payoff/parity games get?**
Deterministic quasipolynomial `2^{O((log(L+2))²)}` bit operations; Lean also checks a Truffet-step
counterexample and a randomized zero-threshold algorithm.

**O59. 105 — what is special about the 2-to-1 game reduction?**
Perfect completeness: value exactly 1 on satisfiable inputs, `≤δ` on unsatisfiable, with each
constraint projection 2-to-1.

**O60. 106 — what hardness does 3-colorability give?**
NP-hardness of coloring a 3-colorable graph with any fixed `c≥3` colors; stronger independent-set
gap `δn`.

**O61. 107 — what is the matrix multiplication exponent and dual exponent?**
`ω(F;1,1,1)=9/4` over every field, dual exponent `α(F)=1/2`, with an explicit rectangular
formula.

**O62. 108 — what is the permanent lower bound?**
Border determinantal complexity of the `m×m` permanent is `Ω(m³)`; Lean gives the explicit
`m³/(5529600e)` bound for `m≥1408`.

**O63. 109 — what is the integer multiplication time and lower bound?**
`n(log n)^{1/2+o(1)}` worst-case deterministic multitape time; Weak ETH gives `Ω(n√log n)`, so
exponent `1/2` is the infimum (attainment open).

**O64. 110 — what is the randomized k-server competitive ratio?**
`O(log²(k+1))` on every metric space against oblivious request sequences.

**O65. 111 — what is the one-sample matroid prophet guarantee?**
Expected reward at least a universal constant times the offline optimum (`2^{-310}` in Lean),
even against an adversary seeing samples, values and the algorithm's seed.

**O66. 112 — what depth-three circuit lower bound is proved?**
A P-language requires `2^{ω(√n)}` gates in unbounded-fan-in OR–AND–OR circuits.

**O67. 113 — what two results are proved for perfect matchings?**
An FPRAS for counting perfect matchings, and the entropy conjecture for matching edge marginals.

**O68. 114 — what does the polymatroid FPRAS count?**
Common bases of two equal-rank integral polymatroids, with binary capacities and rank oracles.

**O69. 115 — what is the contingency-table sampling result?**
Exact uniform sampling in expected polynomial bit time for arbitrary margins, plus almost-uniform
fixed-time sampling and an FPRAS with cell bounds.

**O70. 116 — what is the noncommutative identity-testing result?**
A universal matrix tuple detects every nonzero division-free noncommutative formula of bounded
size; polynomial-size hitting lists.

**O71. 117 — what is the sparsest-cut gap?**
Goemans–Linial integrality gap `≥ c√(log n)/(log log n)³` along an existential sequence; constant
factor approximation is NP-hard.

**O72. 118 — what is the bin-packing configuration-LP gap?**
Arbitrarily large additive gap between the configuration LP and the integral optimum; additive
approximation is NP-hard for every fixed `c`.

**O73. 119 — state the Courtade–Kumar inequality.**
For Boolean `f` of independent uniform bits and independent bit-flip noise `ε`,
`I(f(X);Y) ≤ 1−h₂(ε)`; a single coordinate is extremal.

**O74. 121 — what is the edit-distance approximation guarantee?**
Randomized `(1+ε)`-approximation in expected `N^{1+o(1)}` time, success `≥2/3`, for explicit
strings of total length `N`.

**O75. 122 — what is the trace-reconstruction sample lower bound?**
At fixed deletion probability `q∈(0,1)`, exact worst-case reconstruction needs
`n^{Ω(log log n)}` samples; a uniform decoder is quasipolynomial for fixed rational retention.

**O76. 124 — what scheduling problem is in P?**
Unit-length jobs with arbitrary acyclic precedence on three identical machines: minimum makespan
and deadline feasibility in deterministic polynomial time.

**O77. 125 — what is the metric k-median threshold?**
`1+2/e` is the optimal approximation infimum (assuming `P≠NP`); Lean gives a deterministic
`(1+2/e+ε)` algorithm.

**O78. 126 — what PSD-rank result does Lean actually state?**
Only superpolynomial `n^C` lower bounds for PSD rank/exact SDP lifts of the matching polytope,
not the paper's exponential bound.

**O79. 127 — what is the PTF average-sensitivity bound?**
A degree-`d` polynomial threshold function on `n` bits has average sensitivity `≤8d√n`.

**O80. 128 — what approximation does shortest common superstring get?**
A deterministic polynomial-time factor-2 approximation.

**O81. 129 — what is the two-way automata state lower bound?**
Complementing an `n`-state two-way NFA needs `≥½2^{⌊(n−4)/127⌋}−1` states; determinization is
also exponential, with alphabet growing with `n`.

**O82. 130 — what is the exact Fourier gate complexity?**
`Ω(n√log n)` lower bound and `O_ε(n(log n)^{1/2+ε})` upper bound for finite abelian groups of
order `n`.

**O83. 131 — what is the switch-chain mixing time?**
The lazy four-vertex switch chain mixes in `≤2n^8` total variation for every graphical degree
sequence.

**O84. 132 — what separation is proved for sensitivity?**
Block sensitivity can be superquadratic in sensitivity: `bs(f) ≥ s(f)^α` for some fixed `α>2`,
disproving the quadratic strengthening.

**O85. 133 — what is the complexity of Weisfeiler–Leman equivalence?**
With dimension as input, joint WL equivalence is EXPTIME-complete; deciding whether refinement
identifies a graph is also EXPTIME-complete.

**O86. 134 — what is the generalized star-height bound?**
Every regular language has a generalized expression of star height at most 3 (stronger than the
paper's 13).

**O87. 135 — what is the depth-five IMM lower bound?**
Syntactically homogeneous `ΣΠΣΠΣ` circuits for `IMM_{n,n}` need `n^{√n/400}` gates over
characteristic zero, with an upper bound `n^{√n+4}`.

**O88. 137 — what is the one-tape simulation space bound?**
Time `T` on a one-writable-tape machine is simulated in `O(T^{2/5}(log T)^C)` space.

**O89. 139 — what is the log-concave sampling query complexity?**
`C_ε d^ε` queries suffice for every `ε>0`, with an `Ω(log d)` lower bound; the infimal
polynomial exponent is zero.

**O90. 140 — what is the Gaussian regression memory-sample bound?**
`Ad²` bits of memory force `Ω_A(d log(1/ε))` noiseless Gaussian samples to recover a unit vector
to angular error `ε` with probability `2/3`.

**O91. 143 — what is the quintic Liénard result?**
Every real `F` of degree `≤5` gives at most 2 limit cycles, and some gives exactly 2.

**O92. 144 — what spectral property does the 3-torus diffeo have?**
Simple Lebesgue spectrum on mean-zero `L²`: one cyclic vector's bilateral iterates form an
orthonormal basis, and the Koopman operator is multiplication by the circle coordinate.

**O93. 145 — what is Rokhlin's multiple-mixing conclusion?**
Every invertible mixing probability-preserving transformation is mixing of all finite orders.

**O94. 146 — what is the standard-map entropy result?**
For every sufficiently large parameter, area has positive metric entropy, with a positive-area
ergodic hyperbolic component.

**O95. 148 — state the self-similar dimension formula.**
`dim_H μ = min{1, h_RW/χ}`, where `h_RW` is the entropy rate and `χ` the Lyapunov exponent;
signed/unequal ratios and exact overlaps are allowed.

**O96. 149 — what is permanence for weakly reversible mass-action systems?**
Every positive trajectory has a global forward solution and is eventually bounded between
`ε` and `ε^{-1}` for a single `ε>0` depending on network/rates/initial state.

**O97. 150 — what is the triangular billiard result?**
If a nondegenerate triangle has an angle irrational relative to `π`, its billiard flow is weakly
mixing.

**O98. 151 — what is the C¹ entropy counterexample?**
A noninvertible `C¹` self-map with topological entropy 0 but eigenvalue 2 on second homology,
disproving Shub's conjecture for general `C¹` maps.

**O99. 152 — what does the Lean artifact actually prove?**
Only a finite-entropy system without a smooth positive-volume model, not the paper's zero-entropy
statement.

**O100. 155 — what is the periodic tiling counterexample?**
A finite tile in `Z³` that tiles but has no fully periodic tiling; dimension three is minimal.

**O101. 156 — what is the Borsuk counterexample?**
Rank-one projectors in `R⁴` with Frobenius metric form a 9-dimensional set of diameter `√2` not
coverable by ten smaller-diameter sets.

**O102. 157 — what is the Hadwiger counterexample, and what positive result accompanies it?**
Graphs with independence number `≤2` and `χ(G)>h(G)` (ordinary Hadwiger false); but list
chromatic number satisfies `χ_list(G) ≤ C·h(G)` universally.

**O103. 158 — what is the chromatic number of the plane?**
Not 5; 7 suffices; so it is 6 or 7.

**O104. 159 — what is the reciprocal-sum consequence?**
Every set of positive integers with divergent reciprocal sum contains arithmetic progressions of
every finite length; the quantitative Szemerédi bound is not in the Lean statement.

**O105. 160 — what is the van der Waerden lower bound?**
`W(r,k) > k^{k⌊log₂ r⌋/100000}` for all large `k`, all `r≥2`; so `W_r(k)^{1/k}→∞`.

**O106. 161 — what is the Sidorenko counterexample?**
A connected bipartite pattern on 35 vertices and 66 edges whose homomorphism density in some
finite host is below the random-graph lower bound.

**O107. 162 — what is the Ryser counterexample?**
For every sufficiently large prime `q`, an intersecting `(q+1)`-partite `(q+1)`-uniform
hypergraph with covering number `q+1` and equal part sizes, despite matching number 1.

**O108. 165 — state the Harary–Hill and Zarankiewicz formulas.**
`cr(K_n)=¼⌊n/2⌋⌊(n−1)/2⌋⌊(n−2)/2⌋⌊(n−3)/2⌋`;
`cr(K_{m,n})=⌊m/2⌋⌊(m−1)/2⌋⌊n/2⌋⌊(n−1)/2⌋`.

**O109. 167 — what planar distance bounds are proved?**
Weak pinned: all but `o(n)` points determine `≥n^{1−ε}` distances; unit-distance pairs are
`O(n^β)` with `β<4/3`.

**O110. 168 — what is combinatorial invariance of KL polynomials?**
Order-isomorphic Bruhat intervals, even in different Coxeter systems, have the same
equal-parameter Kazhdan–Lusztig polynomial.

**O111. 169 — what positivity does Shareshian–Wachs get?**
The chromatic quasisymmetric function of every natural unit interval graph is elementary-positive
over `N[q]`.

**O112. 170 — what is the off-diagonal Ramsey exponent?**
`r(s,t)=t^{s−1}/(log t)^{s−2+o(1)}` for every fixed `s≥5`.

**O113. 172 — what characterizes Euclidean Ramsey configurations?**
A tensor-field condition over the coordinate field for full-affine-span configurations; every
Ramsey configuration is cospherical, and sets of at most five points on a circle are Ramsey.

**O114. 173 — state Seymour's second-neighborhood conclusion.**
Every nonempty finite oriented graph has a vertex with at least as many second out-neighbors as
first out-neighbors.

**O115. 174 — what is the strong thin-tree guarantee?**
A spanning tree crossing each cut at most `C/k` times the cut size in a `k`-edge-connected
multigraph, constructible deterministically in polynomial time.

**O116. 175 — what expectation-threshold comparison is proved?**
The fractional and integral expectation thresholds differ by at most a universal factor
(`q_f ≤ 25·512⁴ q`), plus discrete convexity with `k=2^{75}`.

**O117. 176 — state the second Kahn–Kalai bound.**
The `G(n,p)` containment threshold for `H` is `≤ C p_E(n,H)(1+log₂|E(H)|)`.

**O118. 177 — what expanders are constructed?**
Bounded-degree `F₂` coboundary expanders in every dimension `d≥3`, with uniform expansion in
every degree below `d`.

**O119. 179 — what are the circulant Hadamard and Barker conclusions?**
Real circulant Hadamard matrices exist only for orders 1 and 4; Barker lengths greater than one
are exactly `{2,3,4,5,7,11,13}`.

**O120. 180 — state Barnette's theorem.**
Every finite simple cubic bipartite planar 3-vertex-connected graph has a Hamiltonian cycle.

**O121. 182 — what power saving is proved for intersective polynomial differences?**
A set in `{1,…,N}` avoiding nonzero values of an intersective degree-`k` polynomial as
differences has size `O(N^{1−c_k})`.

**O122. 183 — what is the planar halving-line bound?**
`O(n^{4/3−ε})` halving pairs for an absolute `ε>0`, plus a `k`-set bound
`O(n(k+1)^{1/3−ε₀})`.

**O123. 184 — what independence bound do `K_r`-free graphs get?**
`Ω_r(n log d/d)` for average degree `d≥2`; consequently correspondence chromatic number
`O_r(Δ/log Δ)`.

**O124. 185 — what is the infinite-matroid counterexample?**
Two self-dual partitional matroids on a countably infinite ground set with no independent
covering, no packing/covering partition, and no intersection witness.

**O125. 186 — what is the graph sharp-threshold width?**
`≤2^{19} log(1/(2ε))/(log n)²` between probabilities `ε` and `1−ε` for every nontrivial increasing
relabeling-invariant graph property.

**O126. 187 — how fast does Maker win Snaky?**
Within 21 actual Maker moves on the empty infinite square board.

**O127. 188 — what is the terminal edge count in random triangle removal?**
`E/n^{3/2} → 1/(2√2)` in `L²`.

**O128. 189 — state the cycle–clique Ramsey formula.**
`R(C_m,K_n)=(m−1)(n−1)+1` for `m≥n≥3`, except `R(C₃,K₃)=6`.

**O129. 190 — what does the ordered binary matrix result disprove?**
Polynomial removal for ordered binary matrices: one fixed `66×66` pattern has no polynomial
copy-count bound in the edit distance.

**O130. 191 — what is the Heilbronn lower bound?**
Point sets in the unit square with every triangle area `≥n^{−2+η}` for a fixed `η>0`, refuting
the almost-`n^{−2}` upper bound (Lean: a sequence of sizes).

**O131. 192 — what square-root degree bound fails?**
The sum of linear Fourier coefficients of a Boolean function can exceed `C√(deg f)` for every
`C>0`.

**O132. 194 — what does Lean actually prove for Lech's conjecture?**
Only a characteristic-`p` complete-domain Dutta comparison (`e(D) ≤` Dutta multiplicity), not
the full flat-local `e(R)≤e(S)` theorem.

**O133. 195 — what does Lean verify for the small CM counterexample?**
Only the 3-dimensional complete normal local domain candidate and its ring properties, not the
absence of nonzero finitely generated maximal Cohen–Macaulay modules.

**O134. 196 — what is the Kaplansky zero-divisor counterexample?**
A finitely presented torsion-free group `G` with nonzero `α,β∈F₂[G]` and `αβ=0`.

**O135. 197 — what is the direct-finiteness counterexample?**
A torsion-free group `G` and `a,b∈F₂[G]` with `ab=1` but `ba≠1`.

**O136. 198 — what finitistic-dimension counterexample is given?**
A finite-dimensional complex algebra with finitely generated modules of arbitrarily large finite
projective dimension; the little finitistic-dimension conjecture fails.

**O137. 199 — what Auslander–Reiten counterexample is constructed?**
A finite-dimensional algebra over `F₂(q,H₁,H₂)` with a nonprojective Gorenstein-projective module
`M` satisfying `Ext^i(M,M⊕A)=0` for all `i>0`.

**O138. 205 — what is the universal tensor-square result?**
For every `n∉{2,4,9}`, some irreducible representation of `S_n` has a tensor square containing
every irreducible; Saxl's staircase case also holds.

**O139. 206 — what does Lean formalize for finite lattice representation?**
Only the equivalence between representability and the existence of a finite colored-graph
witness; the undecidability conclusions are outside.

**O140. 207 — what is the ℓ¹-Bass conclusion?**
The Hattori–Stallings trace of every idempotent matrix over `ℓ¹(G)` is supported on finitely many
finite-order conjugacy classes, for every discrete group.

**O141. 210 — what Foulkes range does Lean prove?**
`Sym^b(Sym^a V) → Sym^a(Sym^b V)` surjective for `b≥a(a−1)`; sixth power for `b≥30`, not the
paper's full `b≥6`.

**O142. 211 — what planar-map limit does Lean prove?**
For fixed `q>4`, critical FK planar maps converge to the Brownian continuum random tree in GHP;
`q≤4` LQG limits are outside.

**O143. 212 — what does Lean actually prove?**
Differentiability of the planar first-passage time-constant norm / `C¹` boundary for Gamma
weights; not the no-bigeodesics theorem.

**O144. 213 — what critical percolation result is proved?**
At `p_c`, bond/site percolation on `Z³` and bond percolation on every quasi-transitive graph with
`p_c<1` has a.s. no infinite cluster.

**O145. 214 — what is the nonuniqueness statement?**
On nonamenable quasi-transitive graphs, `p_c < p_{2→2} ≤ p_u`; in the interval there are a.s.
infinitely many infinite clusters.

**O146. 215 — what does Lean prove for the 2D O(n) model?**
Exponential decay of spin correlations at every temperature for `n≥3`, uniformly on finite
boxes; the continuum limit and O(4) mass asymptotics are not in Lean.

**O147. 218 — what Ising estimate does Lean prove?**
A conditional-probability likelihood ratio between `exp(−4 artanh q₀)` and `exp(4 artanh q₀)`;
not SLE₃ convergence.

**O148. 220 — what directional zero–one law is proved?**
For iid strictly elliptic nearest-neighbor environments on `Z^d`, `d≥3`, escape in a fixed
direction has probability 0 or 1; transience implies ballisticity under uniform ellipticity.

**O149. 221 — what is the diluted Parisi formula?**
For diluted even-arity Ising models in the Panchenko–Talagrand class, the pressure converges to
the infimum over finite-depth hierarchical trial laws.

**O150. 222 — what perceptron result is in Lean?**
A finiteness result for the Ising perceptron variational value and the spherical perceptron
variational pressure formula; not the full Borel-potential/jamming conclusions.

**O151. 227 — what does Lean prove for SK dynamics?**
A dimension-independent Poincaré inequality for every `β<1`, ratio cutoff for `β<1/2`, and at
criticality mixing bounds `n^{2/3−ε} ≤ t_mix ≤ e^{εn}` (continuous); the full paper cutoff is
not in Lean.

**O152. 228 — what continuum phase transition is constructed?**
A stable 3D radial pair potential whose canonical free energy has a strict derivative jump at a
common `β_c` over an open density interval; also a bounded continuous `r^{−3−1/32}`-tail
potential.

**O153. 229 — what reconstruction direction does Lean prove?**
The supercritical direction for the symmetric 3-state broadcast channel: `bλ²>1` on a regular
`b`-ary tree, `dλ²>1` on a Poisson tree; non-reconstruction at/below threshold is outside.

**O154. 230 — what is the SLE Hausdorff gauge?**
`h(r)=r^d(log log(1/r))^{(2-d)/2}` with `d=1+κ/8`, giving positive finite measure to every
nontrivial compact positive-time segment of chordal `SLE_κ`.

**O155. 231 — what is the FUSF factor-of-IID result?**
The free uniform spanning forest is a factor of IID on every infinite connected locally finite
simple unweighted graph, by one rootless Borel rule.

**O156. 234 — what pressure formula is proved?**
For orthogonally invariant Ising spin glasses with Haar eigenvectors and a compact limiting
spectral law, the pressure converges to an explicit functional at every temperature.

**O157. 235 — what random SAT facts are proved?**
Every fixed `k≥3` has a finite positive threshold `α_k`; hitting-time variance is `Θ(n)` for
`k≥4` (with bounds for `k=3`); the 3-SAT threshold is computable.

**O158. 236 — what is the exact Ising factor-of-IID threshold on trees?**
`tanh β ≤ 1/√(d−1)` on the infinite `d`-regular tree, equality included.

**O159. 237 — what does Lean actually prove for honeycomb SAW?**
Finiteness of critical bridge measures, existence of the free energy, and strip estimates
`N^{−1/4}`/`N^{3/4}`; not the paper's `n^{3/4+o(1)}` diameter law.

**O160. 238 — what is the Thorp shuffle mixing time?**
`Θ(d)` complete shuffles for `2^d` cards; after `1600d` shuffles the full permutation law is
within total variation of uniform.

**O161. 240 — what does the CH obstruction show?**
Under CH, an AEC with LS number `ℵ₀` can be categorical in every cardinal above
`beth_{(2^{ℵ₁})⁺}` yet have two nonisomorphic models at `beth_{ω₂}`; Lean formalizes this
obstruction, not the eventual-categoricity theorem.

**O162. 241 — what is the Turing degree rigidity result?**
Every order automorphism of the full Turing degrees is the identity.

**O163. 242 — what is the single-fold Diophantine statement?**
Every r.e. subset of `N^n` has an integer polynomial with exactly one complete natural witness
tuple for members and none for nonmembers.

**O164. 243 — what separation is proved for choiceless polynomial time?**
An explicit polynomial-time query (linear consistency over `F₃`) is not definable in choiceless
polynomial time with counting; witnessed symmetric choice strictly increases power.

**O165. 244 — what model-theoretic independence is proved?**
`ZF` consistent ⇒ `ZF + Partition Principle + choice for ordinal-indexed families + ¬AC` is
consistent; a transitive symmetric model is constructed.

**O166. 245 — what normalization theorem is proved?**
Weak normalization implies strong normalization for every pure type system, including
nonfunctional rules and open contexts.

**O167. 246 — state Cannon's conjecture result.**
Every word-hyperbolic group with boundary `S²` acts properly cocompactly on `H³` with finite
kernel; torsion-free ones are closed hyperbolic 3-manifold groups.

**O168. 247 — what Burnside-type group is constructed?**
An infinite finitely presented residually finite group all of whose elements have finite 2-power
order (unbounded orders).

**O169. 248 — what is the Thompson group result?**
Thompson's group `F` is nonamenable.

**O170. 249 — what is the Eilenberg–Ganea counterexample?**
A finitely generated residually finite group with cohomological dimension 2 but geometric
dimension 3; no 2-dimensional classifying space.

**O171. 250 — state the Boone–Higman result.**
A finitely generated group has a decidable word problem iff it embeds in a finitely presented
simple group; the target can be type `F_∞`, and one `F_∞` group contains every finitely
presented group.

**O172. 251 — what is Dixmier's unitarizability result?**
A discrete group is amenable iff every uniformly bounded Hilbert-space representation is similar
to a unitary representation.

**O173. 252 — what hyperbolic group counterexample is constructed?**
A torsion-free word-hyperbolic group that is not residually finite; the Lean statement does not
separately assert nonlinearity.

**O174. 253 — what group existence result is proved?**
An infinite finitely presented simple amenable group exists.

**O175. 254 — what Artin group results are proved?**
The Salvetti complex of every finite-rank Artin group is aspherical; parabolic intersections are
parabolic; a 116-generator Artin group has no proper cocompact CAT(0) action.

**O176. 255 — what is the quasi-isometric recognition result?**
Every finitely generated group quasi-isometric to a virtually polycyclic group is virtually
polycyclic.

**O177. 256 — what does Lean prove about group equations?**
Coefficient injectivity for a unimodular relator in `A * Z` (exponent sum `±1`); the full
Howie/Kervaire conjectures are outside.

**O178. 257 — what CAT(0) obstruction is constructed?**
A hyperbolic group with a finite aspherical complex and linear disk-filling bound that has no
geometric action on any proper complete CAT(0) space.

**O179. 260 — what Penrose result does Lean actually give?**
A conditional/asymptotic reduction to asymptotically flat ends with Schwarzschild equality
examples; not the general Bondi–Penrose inequality for disconnected weakly trapped boundaries.

**O180. 261 — what Anderson spectral statement is in Lean?**
For the `Z²` Anderson operator with uniform `[−h,h]` site potentials, the operator exists a.s.
and has spectrum `[−4−h,4+h]`; spectral type (pure point/AC) is not asserted.

**O181. 262 — state the sharp 1D Lieb–Thirring result.**
For `1/2<γ<3/2`, the negative-eigenvalue moment is bounded by the one-bound-state constant times
`∫W^{γ+1/2}`, with `sech²` solitons as equality cases.

**O182. 263 — what ionization asymptotics are proved?**
`I_m(Z)/m^{7/3}→a_TF` when `m→∞`, `Z/m→∞`; outer radii satisfy
`m^{1/3}R_m→(81π²/2)^{1/3}`.

**O183. 266 — what does Lean prove for dimension-six MUBs?**
At most 5 bases (not the claimed 3), plus a Fourier character-sum vanishing statement for
order-six Hadamard matrices outside the Tao class.

**O184. 267 — what BEC result is in Lean?**
Ground-state positive condensate fraction for the dilute hard-sphere gas (`ρa³<ε₀`), not
positive-temperature BEC or exact depletion.

**O185. 269 — what Laughlin estimate is in Lean?**
The unperturbed Fock-space inequality `V₁ ≥ (1/25)·dist²` at flux `3(N−1)`, plus a finite
spherical `1/100` gap; disorder stability is outside.

**O186. 271 — what Heisenberg magnetization statement is proved?**
For nearest-neighbor isotropic quantum Heisenberg on `Z^d`, `d≥3`, every half-integer spin, low
positive temperature, a KMS state with magnetization `≥S/4`.

**O187. 272 — what does Lean prove for entanglement without key?**
Only PPT-map consequences: a composition of two `10×10` PPT maps is not entanglement breaking,
and a `21×21` PPT channel has a non-EB square; the zero-key statement is outside.

**O188. 273 — state the entropy photon-number inequality.**
`N(ρ_C) ≥ ηN(ρ_A)+(1−η)N(ρ_B)` for a beam splitter of transmissivity `η`.

**O189. 274 — what parity lower bound is proved?**
Parity is not computable by constant-depth quantum circuits with polynomially many qubits to any
fixed positive worst-case advantage.

**O190. 275 — what QMA-hardness result is proved?**
Approximating the 3D electronic Coulomb spectral infimum is QMA-hard, even with binary nuclear
charges and distinct rational positions.

**O191. 276 — what channel capacity is determined?**
The unassisted classical capacity of every qubit generalized amplitude-damping channel, via a
one-variable maximum, with additive Holevo information.

**O192. 277 — what is the entangled-game repetition bound?**
Winning at least `v+δ` of `k` repetitions has probability
`≤exp(−κδ^{13}k/(1+log(|A||B|)))`.

**O193. 279 — what factoring result is proved?**
A polynomial-time uniform quantum circuit family factors every `N≥2` exactly (probability one)
with one fixed finite gate set.

**O194. 280 — what does Lean prove for VOAs/conformal nets?**
Only the first construction step: polynomial energy bounds, strong locality, and an irreducible
conformal net; complete rationality/braided equivalence are outside.

**O195. 281 — what does Lean prove for QAOA/SK?**
The SK ground-state variational identities conditional on a Parisi minimizer; not convergence of
QAOA circuit energies.

**O196. 287 — what is the free group factor result?**
All interpolated free group factors with parameters `r,s>1` (including `∞`) are normally
trace-preservingly isomorphic; `L(F₂)≅L(F₃)`.

**O197. 288 — what is Kadison's similarity theorem?**
Every bounded unital complex-linear homomorphism from a unital `C*`-algebra into `B(H)` is
similar to a `*`-homomorphism.

**O198. 289 — what is strong Kadison–Kastler stability?**
Close unital von Neumann algebras on the same Hilbert space are conjugate by a unitary
arbitrarily close to the identity, uniformly.

**O199. 290 — what does Lean prove for bicentralizers?**
Modular spectral recovery for faithful normal states with scalar centralizer; the absolute
bicentralizer conjecture is not included.

**O200. 291 — what is the real-rank-zero consequence?**
Real rank zero of the uniform tracial ultrapower implies uniform property `Γ`; comparison results
give Jiang–Su absorption.

**O201. 292 — what is the O₂ ultrapower obstruction?**
An explicit separable unital full group `C*`-algebra has no unital embedding into any nuclear
norm ultrapower, including `O₂^ω`.

**O202. 293 — what invariant-subspace counterexample is constructed?**
For every irrational rotation, a weighted rotation that is quasinilpotent and has no nontrivial
invariant projection in the hyperfinite `II₁` factor; also an operator with transitive commutant.

**O203. 294 — what quasitrace counterexample is given?**
A separable unital `C*`-algebra with normalized 2-quasitraces that are nonadditive on a fixed
pair (`Re(τ(a+b)−τ(a)−τ(b))≥1/144`).

**O204. 295 — what is the Kadison–Ringrose result?**
Every bounded Hochschild cocycle of degree `≥2` on a von Neumann algebra has a bounded
primitive; higher bounded Hochschild cohomology vanishes.

**O205. 296 — what is the generator result?**
Every type `II₁` factor with separable predual is generated by one operator; relative generators
form a dense `Gδ`.

**O206. 297 — what is the ZFC Naimark counterexample?**
A unital infinite-dimensional simple `C*`-algebra with a faithful tracial state and a unique
irreducible representation up to unitary equivalence, but not compact operators.

**O207. 298 — what free-entropy separation is proved?**
A tuple with `−∞<χ(X)≤χ*(X)−1/2<∞`; microstates and nonmicrostates entropy differ even when
finite.

**O208. 299 — state the Kirchberg–Rørdam criterion.**
`A≅A⊗Z` iff the norm central-sequence algebra of `A` has no nonzero character, for every free
ultrafilter.

**O209. 301 — what does Lean prove for trace cones?**
Only the ideal-transport result from a trace-cone equivalence, not the full Razak–Jacelon
stabilization classification.

**O210. 303 — what pure-infiniteness implication is proved?**
If every positive element is properly infinite, the `C*`-algebra is strongly purely infinite;
separable nuclear such algebras absorb `O∞`.

**O211. 307 — what coarse assembly failure is constructed?**
A bounded-geometry coarse disjoint union of finite graphs whose maximal coarse assembly map has
an infinite-order kernel class, even rationally.

**O212. 312 — what does Lean prove for the Grothendieck homotopy hypothesis?**
Only the elementary-expansion theorem (attaching a disk along a boundary face is a weak
equivalence); the full comparison with spaces is outside.

**O213. 317 — what Thomason result is proved?**
Small strict globular `n`-categories admit proper combinatorial Thomason model structures Quillen
equivalent to simplicial sets, for every `1≤n≤∞`.

**O214. 322 — state Tingley's theorem.**
Every surjective isometry between unit spheres of nonzero real Banach spaces extends uniquely to
a surjective real-linear isometry of the spaces.

**O215. 323 — what does Lean prove for the separable quotient problem?**
The CH counterexample direction: a Banach space with no infinite-dimensional separable quotient;
the positive consistency/full independence is outside.

**O216. 324 — what is the bi-Lipschitz counterexample?**
Separable real Banach spaces bi-Lipschitz equivalent but not linearly isomorphic; one contains
`c₀(ℓ₂)` linearly and the other does not.

**O217. 325 — state the complete Crouzeix inequality.**
`‖P[A]‖ ≤ 2 sup_{z∈W(A)}‖P(z)‖` for every bounded operator and matrix-valued polynomial, with
constant 2 sharp.

**O218. 326 — what is the cotype–cotype result?**
For real Banach spaces with the approximation property, `K`-convexity is equivalent to finite
Rademacher cotype of both `X` and `X*`.

**O219. 327 — what characterizes superreflexivity via Markov type?**
Nontrivial Markov type (`p>1`) is equivalent to admitting an equivalent uniformly convex norm,
i.e. superreflexivity.

**O220. 328 — what fixed-point theorem is proved?**
Every nonexpansive self-map of a nonempty closed bounded convex subset of a real reflexive Banach
space has a fixed point.

**O221. 329 — what metric-entropy counterexample is constructed?**
For every `a,b≥1`, an origin-symmetric convex body violating the proposed covering-number
duality between `K` and its polar.

**O222. 330 — what Lipschitz-free counterexample is constructed?**
A countable uniformly discrete metric space whose Lipschitz-free space has the approximation
property but not the bounded approximation property.

**O223. 331 — what is the reflexive midpoint-convexity result?**
A separable reflexive space with asymptotically midpoint uniformly convex norm but no equivalent
asymptotically uniformly convex norm; diamond distortion `≥√(1+k/12)`.

**O224. 333 — what is the surface immersion result?**
Every closed smooth Riemannian surface admits a smooth isometric immersion into `R⁴`, with no
orientability assumption.

**O225. 334 — what is the local non-immersion example?**
A smooth metric on `(−1,1)²` that agrees with Euclidean to all orders at the origin but has no
neighborhood of the origin smoothly isometrically immersible in `R³`.

**O226. 337 — what isoperimetric filling bound is proved?**
For a compactly supported integral `n`-cycle in a proper CAT(0) space (`n≥2`), a filling of mass
`≤C_n·(boundary mass)^{(n+1)/n}`; `C_n` is sharp.

**O227. 342 — what is Donaldson's tamed-to-compatible result?**
Every tamed almost-complex structure on a closed four-manifold admits a compatible symplectic
form, keeping the almost-complex structure fixed.

**O228. 343 — state the symplectic ball-packing criterion.**
For `2n≥6`, balls of capacities `R_i` embed in a ball of capacity `R` iff `∑R_i^n<R^n` and
`R_i+R_j<R` for every pair.

**O229. 347 — what Hamiltonian fixed-point counterexample is given?**
A Hamiltonian diffeomorphism of the complex quadric threefold with exactly 3 fixed points, while
every smooth function on it has at least 4 critical points.

**O230. 348 — classify positive-curvature Einstein four-manifolds.**
Round `S⁴`, `CP²` with Fubini–Study, or round `RP⁴` (oriented case: `S⁴`, `CP²`).

**O231. 350 — what are Yau's nodal bounds in Lean?**
`C√λ` nodal length on every fixed closed surface; counterexamples to the `O(√λ)` bound in
dimensions 3 and 4, and faster growth in dimension 5.

**O232. 353 — what is the affine Bernstein range?**
Entire convex affine-maximal graphs are paraboloids in dimensions `3…9`; a smooth nonquadratic
entire example exists in dimension 10.

**O233. 354 — what is the cubic three-torus isoperimetric profile?**
Minimizers are balls, circular tubes about shortest geodesics, coordinate slabs, and complements;
transition volumes `4π/81` and `1/π`.

**O234. 356 — what does Lean prove for Gigli's characterization?**
The weak-Hessian transfer along minimizing geodesics in `RCD(K,N)` spaces, not the full
Alexandrov-space characterization.

**O235. 358 — what 3-manifold example is constructed?**
A closed orientable 3-manifold with a metric having no conjugate points but no metric of
nonpositive sectional curvature.

**O236. 359 — what Kähler example is constructed?**
A contractible complex 3-fold with a complete negatively pinched Kähler metric but no bounded
holomorphic coordinates; not biholomorphic to a bounded domain.

**O237. 360 — what does weak MTW imply?**
Convexity of every tangent injectivity domain, and bi-Hölder optimal transport for squared
distance on compact manifolds.

**O238. 361 — what harmonic-dimension counterexample is in Lean?**
A complete metric on `R^16` with nonnegative Ricci, Euclidean near 0, AVR in `(0,1)`, and more
harmonic functions of degree 50000 than the Euclidean count.

**O239. 362 — what Vlasov–Maxwell result is proved?**
Global smooth existence and uniqueness for the 3D one-species relativistic Vlasov–Maxwell system
for arbitrary admissible data.

**O240. 363 — what Boltzmann nonuniqueness is proved?**
Two distinct global renormalized solutions of the periodic 3D hard-sphere Boltzmann equation from
the same initial density, with local conservation.

**O241. 365 — what Calderón result does Lean formalize?**
Nonuniqueness for bounded measurable conductivities: two uniformly positive conductivities with
the same Dirichlet-to-Neumann operator. The metric/connection recovery is the paper's result.

**O242. 367 — what Bernoulli result is proved?**
In dimension 7, a nonzero one-homogeneous global minimizer that is not a half-space solution;
the flatness classification in dims ≤6 is outside.

**O243. 369 — what is the hot-spots result?**
Every nonzero first positive Neumann eigenfunction on a smooth bounded simply connected planar
domain has no interior critical point; all extrema are on the boundary.

**O244. 370 — state the Hénon–Lane–Emden nonexistence condition.**
No positive entire solution when `(n+A)/(p+1)+(n+B)/(q+1)>n−2`.

**O245. 371 — what NLS blowup is constructed?**
Stable self-similar finite-time blowup on `T^12` for some arbitrarily large odd power and
`k>8`, with an open set of `H^k` data; not every sufficiently large power.

**O246. 372 — what elasticity uniqueness is proved?**
Full displacement-to-traction data determine both smooth Lamé moduli in 3D, under `μ>0`,
`3λ+2μ>0`.

**O247. 373 — what Coulomb transport nonattainment is proved?**
For a smooth density on `R³`, no pair of measure-preserving maps attains the three-marginal
Coulomb Kantorovich minimum, though the Monge and Kantorovich infima agree.

**O248. 374 — what is the Brenier stability exponent?**
`‖T_μ−T_ν‖_{L²} ≤ C W₂(μ,ν)^{1/3}`, sharp; the square-root conjecture fails.

**O249. 376 — what does Lean prove for Navier–Stokes computation?**
Realization of finite families of prescribed maps on coding sheets by smooth incompressible flows
on `T³`; the fixed-particle halting detector is outside.

**O250. 378 — what is the ETH refutation bound?**
Exact counting of `k`-CNF solutions in `2^{O(n(log log n)²/√log n)}` time (Lean), with the paper
sharper at `2^{n/(log n)^{1/2+o(1)}}`; ETH is false.

**O251. 379 — what are the main outputs of Euclidean tensor geometry?**
Strict `VF⊊VBP⊊VP⊊VNP` over every field, Hamiltonian-cycle/permanent circuit lower bounds,
FFT `n√log n`, `ω=9/4`, and integer multiplication bounds.

**O252. 380 — what are the two main LP results?**
Strongly polynomial-time linear programming (Smale's 9th), and a disproof of the polynomial
Hirsch conjecture via simple polytopes with superpolynomial diameter.

**O253. 181 — what is the Erdős–Gallai cycle-decomposition bound?**
Every finite simple graph on `n` vertices has an edge-disjoint decomposition into at most `Cn`
simple cycles or single edges, with `C` absolute.
