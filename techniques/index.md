# Cross-repo technique cards

Each card answers four questions: **what is it**, **where does it appear**, **how do I recognize
it**, and **what does it look like in Lean**. These are recognition aids, not proofs.

## T1. Theta correspondence / theta lift

- **What**: A representation-theoretic correspondence between automorphic forms on two groups
  in a dual pair `(G,G')`, realized by integrating a form against a theta kernel built from the
  Weil (oscillator) representation.
- **Where**: GRH `Lib/Weil/**`, `Lib/SiegelWeil/**`, `New/Seesaw`, `New/Exchange`, `New/Rows`.
  OAI `RepresentationTheory/Theta`, `OAI/RepresentationTheory/Weil`.
- **Recognize**: "theta kernel", "Weil representation", "dual pair", "lift", "see-saw",
  "Rallis inner product", "Fock model".
- **Lean shape**: a linear map `Theta : Forms G → Forms G'` defined by an integral against a
  kernel; theorems are `inner (Theta f) g = ...` and non-vanishing/injectivity statements.

## T2. Seesaw identity

- **What**: An identity relating theta lifts through a tower of dual pairs, often saying that
  "lift then descend" equals "descend then lift" up to an explicit constant or `L`-value.
- **Where**: GRH `New/Seesaw/SeesawTheorem.lean`, `New/Exchange/OneSquare.lean`,
  `ExchangeTheorem.lean`.
- **Recognize**: a chain of groups `U(V) × U(V') ⊂ U(W)`, "one-square lemma", "exchange
  theorem", "matched data", "unfolding".
- **Lean shape**: an equality of integrals over adelic quotients, with a nonzero constant `c`
  and a side condition `IsPartner`; proof by induction on the length of the chain.

## T3. Covolume / height comparison

- **What**: Bound the same lattice or adelic quotient from above and below; the gap is the
  arithmetic quantity of interest. Heights convert integrality/index data into archimedean size.
- **Where**: GRH `New/Heights`, `New/Rows/RowVolume`, `New/Endgame/LongForms`.
- **Recognize**: `𝔷(ϑ)=det(Θ*Θ)`, `covolumeSq`, `HeightLe`, "product formula", "determinant of
  a Gram matrix", "index".
- **Lean shape**: a `HeightLe c y` predicate; additivity lemmas; `HeightLe.nonneg` from the
  product formula; final `linarith`/`nlinarith`.

## T4. Poincaré series and unfolding

- **What**: Average a test function over a discrete group to produce an automorphic form; unfold
  the Petersson inner product into a sum over cosets, then estimate.
- **Where**: GRH `New/Filling/PoincareSeries.lean`, `Lib/Adelic/CuspForms/Petersson.lean`,
  `New/Seesaw/UnfoldingStages.lean`.
- **Recognize**: "Poincaré series", "Petersson product", "unfolding", "coset", "stabilizer",
  "cut-off Bessel function".
- **Lean shape**: a `LinearMap` from columns to forms; inner-product identities; finite sums over
  quotient types with `coverMultiplicity`.

## T5. Landau's lemma

- **What**: If a Dirichlet integral/series with non-negative coefficients is bounded by `x^β`,
  then it has no singularity to the right of `β`. Converts one-sided prime-counting bounds into
  zero-free half-planes.
- **Where**: GRH `Lib/Analytic/Landau/PolarLandau.lean`,
  `New/Endgame/OneSidedCriterion.lean`.
- **Recognize**: "one-sided", "non-negative coefficients", "abscissa of convergence", "pole",
  "Landau".
- **Lean shape**: a lemma about `∀ᶠ x, f x ≤ x^β` and `AnalyticAt`/pole avoidance; used with
  `entireL` and `logDeriv`.

## T6. Adelic measure and reduction theory

- **What**: Haar measure on adeles/ideles, quotient measures, fundamental domains, Minkowski's
  first/second theorems, compactness (Mahler–Godement).
- **Where**: GRH `Lib/Adelic/**`, especially `Reduction`, `QuotientMeasure`, `Unitary`.
- **Recognize**: "adeles", "idele", "covolume", "Tamagawa", "Minkowski", "fundamental domain",
  "unfolding", "modulus".
- **Lean shape**: measure spaces on `𝔸`, quotient measures, `MeasureTheory` integrals; heavy
  use of `MeasurePreserving`, `IsFundamentalDomain`.

## T7. Automorphic Galois representations

- **What**: Attach an `ℓ`-adic Galois representation to a Hecke eigenform, with Frobenius traces
  equal to Hecke eigenvalues and local-global compatibility.
- **Where**: GRH `Lib/GaloisRep/Main/**`, `New/Selmer/**`.
- **Recognize**: "attached representation", "eigenform", "Frobenius trace", "spherical place",
  "pseudocharacter", "base change".
- **Lean shape**: a `GaloisRep`/`ContRepresentation` plus a theorem identifying traces of
  Frobenius with eigenvalues; local conditions at ramified places.

## T8. Selmer groups, Ribet, Taylor–Wiles

- **What**: Control the size of Selmer groups by local conditions; Ribet's method uses congruences
  and auxiliary primes; Taylor–Wiles patches deformation rings to get modularity.
- **Where**: GRH `New/Selmer`, `New/Patching`, `New/Lift`, `Lib/ClassField/GreenbergWiles`.
- **Recognize**: "Selmer", "Ribet element", "tie", "auxiliary prime", "patching", "deformation
  ring", "Fitting ideal", "cup product".
- **Lean shape**: submodules of `H¹`, Fitting ideals, maps between lattices; exact sequences and
  index bounds.

## T9. p-adic Hodge theory / Kisin modules

- **What**: Classify `p`-adic Galois representations by semilinear algebra (period rings,
  `B_dR`, `B_cris`, Breuil–Kisin modules), with comparisons to étale cohomology.
- **Where**: GRH `Lib/PadicHodge/**`, `Lib/PadicComparison/**`.
- **Recognize**: "`B_dR`", "`A_inf`", "crystalline", "Hodge–Tate", "Kisin module", "period
  matrix", "fundamental exact sequence".
- **Lean shape**: rings with Frobenius/Galois action, filtrations, semilinear maps, lattices;
  comparison theorems as equivalences of categories or linear equivalences.

## T10. Étale cohomology and base change

- **What**: Cohomology of the étale site; proper/smooth base change, Künneth, cycle class maps,
  point classes.
- **Where**: GRH `Lib/Cohomology/**`.
- **Recognize**: "étale", "proper base change", "Künneth", "cycle class", "point class",
  "Leray–Hirsch", "Hodge site".
- **Lean shape**: presheaves/sheaves, `Ext` groups, pullback/pushforward functors; base-change
  isomorphisms.

## T11. Chebotarev and class field theory

- **What**: The Artin map identifies abelian extensions with norm subgroups; Chebotarev says
  Frobenius elements at degree-one primes are dense.
- **Where**: GRH `Lib/ClassField/**`.
- **Recognize**: "Artin reciprocity", "Frobenius", "norm subgroup", "Grunwald–Wang",
  "Hecke character".
- **Lean shape**: profinite Galois groups, continuous characters, density statements as filters
  (`∀ᶠ` over primes).

## T12. Sieve

- **What**: Estimate the size of a set after removing residue classes; produce primes/power-free
  values/almost-primes with local densities.
- **Where**: OAI NumberTheory docs (020, 026, 028, ...); GRH `New/Filling/GlobalSieve` (adelic
  sieve), `Lib/Analytic`.
- **Recognize**: "sieve", "local density", "Euler product", "fundamental lemma", "Selberg sieve",
  "periodic obstruction".
- **Lean shape**: finite sums over residue classes, inclusion–exclusion, density limits.

## T13. Pretentiousness / multiplicative functions

- **What**: A distance between multiplicative functions; if a function is far from all `χ(n)n^{it}`,
  its correlations are small.
- **Where**: OAI `docs/007.md`; likely `OAI/NumberTheory/TwoPoint`, `OrdinaryCorrelations`.
- **Recognize**: "nonpretentious", "Chowla", "Elliott", "Liouville", "two-point correlation".
- **Lean shape**: Dirichlet convolution, multiplicative-function predicates, asymptotic bounds
  with `O`/explicit logs.

## T14. Mixing / coupling / spectral gap

- **What**: Prove a Markov chain converges to stationarity by coupling, spectral gap, or
  representation-theoretic contraction.
- **Where**: OAI `Probability/**` (Thorp shuffle, percolation, spin glasses), `Combinatorics`.
- **Recognize**: "total variation", "mixing time", "coupling", "spectral gap", "log-Sobolev",
  "entropy contraction".
- **Lean shape**: probability kernels, total-variation distance, `MarkovChain`-style transition
  matrices; often finite-state.

## T15. Concentration / entropy

- **What**: Bound deviations or information by entropy, log-Sobolev, Poincaré, or concentration
  inequalities.
- **Where**: OAI `Probability`, `InformationTheory`, `Analysis`; docs 140 (Gaussian regression).
- **Recognize**: "entropy", "mutual information", "concentration", "log-Sobolev", "Poincaré",
  "Talagrand".
- **Lean shape**: measurable functions, `∫ exp`, relative entropy; inequalities with explicit
  constants.

## T16. Minimal counterexample / construction

- **What**: Prove an extremal statement by taking a minimal counterexample and deriving
  structure, or build an explicit counterexample by gluing local pieces.
- **Where**: OAI `Combinatorics/**`, `GroupTheory/**`, `RingTheory/**`; many "counterexample"
  docs (Hadwiger, Kaplansky, Ryser, ...).
- **Recognize**: "minimal counterexample", "descent", "extremal", "construction", "gluing".
- **Lean shape**: `Nat.find`/well-founded recursion; explicit structures with proofs of the
  required properties.

## T17. Forcing / symmetric models

- **What**: Build a model of ZFC (or ZF + ¬AC) by forcing or by a symmetric submodel, to prove
  independence.
- **Where**: OAI `SetTheory/PartitionPrinciple`, `ModelTheory/Choiceless`.
- **Recognize**: "forcing", "generic extension", "symmetric model", "partition principle",
  "choice".
- **Lean shape**: posets, dense sets, names, Boolean-valued models; or synthetic independence
  statements over a base model.

## T18. A priori estimates / compactness (PDE)

- **What**: Prove existence/regularity by uniform estimates, compactness, monotonicity, and
  passage to a limit.
- **Where**: OAI `Analysis/PDE`, `MathematicalPhysics` (Navier–Stokes, NLS, Boltzmann),
  `Geometry`.
- **Recognize**: "a priori", "compactness", "monotonicity", "blow-up", "energy", "entropy
  dissipation".
- **Lean shape**: Sobolev spaces, weak derivatives, `L^p` norms, Arzelà–Ascoli/Fréchet–Kolmogorov.

## T19. MMP / positivity / vanishing

- **What**: Run the minimal model program or use positivity of line bundles (Kodaira vanishing,
  Seshadri constants, multiplier ideals) to constrain geometry.
- **Where**: OAI `AlgebraicGeometry/**` (Iitaka, Nagata, Fano, moduli), docs 033, 039.
- **Recognize**: "Kodaira dimension", "log pair", "SNC", "Seshadri", "Nagata", "very general",
  "countable union of closed sets".
- **Lean shape**: schemes, divisors, sheaves, cohomology; heavy use of `Scheme`/`Cohomology`.

## T20. Hodge theory / cycle class

- **What**: Compare de Rham, Betti, étale and crystalline cohomology; study Hodge classes and
  algebraic cycles.
- **Where**: OAI `AlgebraicGeometry/HodgeConjecture`, docs 032; GRH `Lib/Cohomology/Hodge`.
- **Recognize**: "Hodge class", "cycle class map", "CM abelian variety", "Kuga–Satake",
  "Hodge filtration".
- **Lean shape**: Hodge structures, filtrations, cohomology functors, cycle class maps into
  cohomology.

## T21. PCP, label cover, unique games

- **What**: Probabilistically checkable proofs and label-cover reductions turn a constraint
  satisfaction problem into a gap instance; Unique Games is the special case where each
  constraint is a permutation (often a translation over `F₂^s`).
- **Where**: OAI `docs/102.md`, `105.md`, `106.md`; `Computability/UniqueGames`,
  `PerfectCompleteness`, `Chromatic`.
- **Recognize**: "completeness/soundness", "alphabet", "constraint graph", "2-to-1", "label
  cover", "dictatorship test", "hardness beyond ratio".
- **Lean shape**: explicit reductions between finite languages; a `PolyTime` machine plus a
  correctness theorem mapping satisfiable/unsatisfiable instances to value gaps.

## T22. Algebraic complexity and tensor rank

- **What**: Measure the cost of computing a polynomial by arithmetic circuits, determinant
  representations, or tensor rank; lower bounds come from rank/geometry, upper bounds from
  recursive decompositions (laser method, Strassen).
- **Where**: OAI `docs/107.md`, `108.md`, `112.md`, `116.md`; `Algebra/DepthFive`,
  `LinearAlgebra/MatrixMultiplication`, `Computability/DepthThree`.
- **Recognize**: "exponent `ω`", "border rank", "determinantal complexity", "circuit lower
  bound", "hitting set", "noncommutative formula".
- **Lean shape**: polynomials as functions on matrices, tensor spaces, rank predicates; lower
  bounds via algebraic geometry or evaluation dimension.

## T23. FPRAS, Markov chains, entropy

- **What**: Approximately count a combinatorial family by sampling from a rapidly mixing Markov
  chain; conductance/entropy control the mixing time; exact zero detection handles infeasible
  instances.
- **Where**: OAI `docs/113.md`, `114.md`, `115.md`; `Combinatorics/MatchingCount`,
  `ContingencyTables`, `Computability/MatchingCount`.
- **Recognize**: "FPRAS", "relative error", "rapid mixing", "conductance", "entropy
  conjecture", "exact uniform sampler".
- **Lean shape**: randomized Turing machines with explicit time bounds; coupling/conductance
  lemmas; probability spaces over finite combinatorial objects.

## T24. Online algorithms and prophet inequalities

- **What**: Make irrevocable decisions under uncertainty with a competitive ratio against an
  offline optimum; prophet inequalities compare to the expected maximum with known (or sampled)
  distributions.
- **Where**: OAI `docs/110.md`, `111.md`; `Combinatorics/UniformKServer`,
  `MatroidProphet`.
- **Recognize**: "competitive ratio", "oblivious adversary", "almighty adversary", "prophet
  inequality", "secretary", "k-server".
- **Lean shape**: online decision rules as functions of observed samples; adversarial order
  quantifiers; expectation bounds against an offline optimum.

## T25. Convex geometry and volume inequalities

- **What**: Inequalities relating volume, polar volume, projections, sections and covering
  density of convex bodies; extremal bodies (Hanner polytopes, simplices, ellipsoids, lattices)
  and equality classifications.
- **Where**: OAI `docs/087.md`, `088.md`, `091.md`, `092.md`, `100.md`; `Geometry/Convex`,
  `BallPacking`, `TranslativeCovering`.
- **Recognize**: "Mahler", "Petty projection", "Brunn–Minkowski", "covering density",
  "Seshadri", "volume product", "Hanner polytope".
- **Lean shape**: convex bodies as sets with measurability/convexity, volume via Lebesgue
  measure, polar bodies; inequalities with equality cases.

## T26. Metric embeddings and distortion

- **What**: Embed one metric space into another (usually `ℓ₁`/`ℓ_p`) with controlled distortion;
  lower bounds come from obstructions, upper bounds from geometric constructions.
- **Where**: OAI `docs/089.md`, `094.md`, `097.md`, `098.md`, `099.md`; `Combinatorics/PlanarL1`,
  `TreewidthL1`, `Computability/EditApproximation`.
- **Recognize**: "distortion", "`L₁` embedding", "bi-Lipschitz", "doubling", "dimension
  reduction", "edit distance".
- **Lean shape**: metric spaces as `ℝ`-valued distance functions, embeddings as maps with
  distortion inequalities; finite-dimensional `ℓ_p` targets.

## T27. Smooth ergodic theory and spectral dynamics

- **What**: Study measure-preserving transformations through the Koopman operator on `L²`,
  mixing/ergodicity, entropy, Lyapunov exponents, and smooth models.
- **Where**: OAI `docs/144.md`–`152.md`; `Dynamics/**`, `Analysis/IrrationalRotation`.
- **Recognize**: "Koopman", "Lebesgue spectrum", "mixing of all orders", "metric entropy",
  "Lyapunov exponent", "Bernoulli", "billiard".
- **Lean shape**: measure-preserving maps on probability spaces, unitary Koopman operators,
  spectral measures, entropy as a supremum over partitions.

## T28. Extremal combinatorics, Ramsey, and coloring

- **What**: Determine extremal sizes/structures for graphs, hypergraphs, colorings, tilings, and
  arithmetic configurations; constructions give lower bounds, density increment/compactness give
  upper bounds.
- **Where**: OAI `docs/155.md`–`160.md`; `Combinatorics/**`, `Geometry/Borsuk`,
  `Combinatorics/Ramsey`.
- **Recognize**: "chromatic number", "clique minor", "van der Waerden", "Szemerédi",
  "arithmetic progression", "tiling", "Borsuk", "independence number".
- **Lean shape**: finite graphs/hypergraphs as relations, colorings as functions, density
  arguments over `Finset.range N`; explicit constructions for counterexamples.

## T29. Probabilistic method and random thresholds

- **What**: Prove existence of combinatorial objects by random construction, or locate a sharp
  threshold where a random structure acquires a property; expectation thresholds compare
  "expected count" to actual containment.
- **Where**: OAI `docs/170.md`, `175.md`, `176.md`; `Probability/**`, `Combinatorics/Ramsey`,
  `SharpThreshold`.
- **Recognize**: "expectation threshold", "Kahn–Kalai", Talagrand", "Ramsey number", "random
  graph `G(n,p)`", "Lovász local lemma".
- **Lean shape**: probability spaces over finite sets/graphs, `HasProbability`/measure bounds,
  first/second moment calculations.

## T30. Graph structure and topological graph theory

- **What**: Structural graph theory (Hamiltonicity, tree decompositions, thin trees,
  neighborhoods) and topological graph theory (crossing numbers, drawings, planar graphs).
- **Where**: OAI `docs/165.md`, `173.md`, `174.md`, `180.md`; `Geometry/Crossing`,
  `Combinatorics/ThinTrees`, `GraphThreshold`.
- **Recognize**: "crossing number", "Harary–Hill", "Zarankiewicz", "Hamiltonian", "thin tree",
  "second neighborhood", "planar cubic bipartite".
- **Lean shape**: finite simple graphs as relations, walks/cycles as lists, planar drawings as
  topological embeddings; counting crossings.

## T31. Homological algebra counterexamples

- **What**: Finite-dimensional algebras, group rings and modules are used to refute conjectures
  about projective dimension, self-Ext vanishing, direct finiteness, and Cohen–Macaulay modules.
- **Where**: OAI `docs/194.md`–`199.md`; `Algebra/AuslanderReiten`, `RingTheory/**`,
  `Algebra/Finitistic`.
- **Recognize**: "Auslander–Reiten", "Tachikawa", "Gorenstein-projective", "finitistic
  dimension", "group ring", "zero divisor", "directly finite", "Cohen–Macaulay".
- **Lean shape**: finite-dimensional algebras as rings with basis, modules as types with
  `Module` instances, `Ext` groups; explicit multiplication tables and module actions.

## T32. Matroids and positional games

- **What**: Matroids axiomatize independence; infinite matroids test intersection/packing
  conjectures. Positional games (Maker–Breaker) ask for a strategy to occupy a target shape.
- **Where**: OAI `docs/185.md`, `187.md`; `Combinatorics/InfiniteMatroid`,
  `GameTheory/SnakyTwentyOne`.
- **Recognize**: "matroid intersection", "packing/covering", "partitional matroid", "Maker–
  Breaker", "Snaky", "strategy".
- **Lean shape**: independence predicates satisfying matroid axioms; games as alternating
  moves on a board with a winning-set predicate.

## T33. Percolation and random media

- **What**: Study connectivity thresholds and random walks in disordered environments; key
  notions are `p_c`, uniqueness/nonuniqueness of the infinite cluster, scaling limits, and
  ballisticity.
- **Where**: OAI `docs/211.md`–`214.md`, `220.md`; `Probability/CriticalPercolation`,
  `FirstPassage`, `Ballisticity`.
- **Recognize**: "critical percolation", "infinite cluster", "quasi-transitive", "nonamenable",
  "first-passage", "bigeodesic", "random environment", "ballistic".
- **Lean shape**: random graph measures, cluster events, exploration processes; ergodic/
  zero–one arguments on product spaces.

## T34. Spin glasses and statistical mechanics

- **What**: Compute limiting free energy/pressure via variational formulas (Parisi), prove
  correlation decay, and analyze lattice spin models.
- **Where**: OAI `docs/215.md`, `218.md`, `221.md`, `222.md`; `Probability/SKBarriers`,
  `DilutedSpin`, `MathematicalPhysics/Heisenberg`.
- **Recognize**: "Parisi formula", "cavity method", "pressure", "replica", "perceptron",
  "O(n) model", "SLE", "Ising".
- **Lean shape**: finite-volume Gibbs measures, partition functions, pressure limits; variational
  functionals over hierarchies/trial laws.

## T35. Markov chain mixing and cutoff

- **What**: Bound the time to stationarity in total variation via spectral gap, Poincaré/
  log-Sobolev, coupling, or representation-theoretic Fourier bounds; cutoff is a sharp transition
  in mixing time.
- **Where**: OAI `docs/227.md`, `238.md`; `Probability/SwitchChain`, `SignedSweeps`,
  `ThorpRouting`.
- **Recognize**: "spectral gap", "Poincaré", "log-Sobolev", "cutoff", "total variation",
  "heat-bath", "shuffle".
- **Lean shape**: finite-state Markov kernels, eigenvalues/spectral gap, TV distance; group
  representations for random walks on groups.

## T36. Random structures: reconstruction, SAT, factor of IID

- **What**: Threshold phenomena in random constraint satisfaction, broadcast/reconstruction on
  trees, and equivariant factor constructions from IID labels.
- **Where**: OAI `docs/229.md`, `235.md`, `236.md`, `231.md`; `Probability/Reconstruction`,
  `Combinatorics/Progressions`, `Probability/FactorOfIID`.
- **Recognize**: "Kesten–Stigum", "reconstruction", "SAT threshold", "factor of IID",
  "equivariant", "broadcast".
- **Lean shape**: trees as inductive types, broadcast kernels, random clause ensembles,
  measurable equivariant maps from product label spaces.

## T37. Logic, set theory, and computability

- **What**: Categoricity in abstract elementary classes, order automorphisms of Turing degrees,
  Diophantine representations, choiceless computation, and independence of choice principles.
- **Where**: OAI `docs/240.md`–`245.md`; `ModelTheory/**`, `SetTheory/PartitionPrinciple`,
  `Computability/**`, `Hierarchy/**`.
- **Recognize**: "categoricity", "Turing degree", "Diophantine", "choiceless polynomial time",
  "Partition Principle", "normalization".
- **Lean shape**: first-order structures and embeddings, computability predicates, forcing/
  symmetric models as constructions over a base model.

## T38. Geometric group theory

- **What**: Relate algebraic properties of groups to actions on geometric spaces (hyperbolic
  space, CAT(0) spaces), boundaries, classifying spaces, and quasi-isometry invariants.
- **Where**: OAI `docs/246.md`–`257.md`; `GroupTheory/**`, `Topology/CoarseAssembly`,
  `Geometry/HyperbolicGroups`.
- **Recognize**: "hyperbolic group", "CAT(0)", "Cannon", "Eilenberg–Ganea", "Boone–Higman",
  "amenable", "Artin group", "quasi-isometric".
- **Lean shape**: group presentations, Cayley graphs, actions by isometries on metric spaces,
  boundaries as topological spaces.

## T39. Quantum information and quantum complexity

- **What**: Entanglement, channels/capacities, MUBs, PPT maps, entangled games, and quantum
  circuit lower bounds (QAC⁰, QMA).
- **Where**: OAI `docs/266.md`, `272.md`–`277.md`, `279.md`; `InformationTheory/**`,
  `LinearAlgebra/MatrixFields`, `Probability/QuantumCircuit`.
- **Recognize**: "Holevo", "amplitude damping", "PPT", "MUB", "QAC⁰", "QMA", "repetition",
  "factoring".
- **Lean shape**: finite-dimensional Hilbert spaces as inner-product spaces, channels as
  completely positive maps, circuits as unitary gate sequences; probability/measure over
  measurement outcomes.

## T40. Mathematical physics: GR, spectral theory, many-body

- **What**: Penrose inequalities, random Schrödinger operators, Lieb–Thirring, Coulomb
  many-body asymptotics, BEC, fractional quantum Hall, quantum spin systems.
- **Where**: OAI `docs/260.md`–`263.md`, `267.md`, `269.md`, `271.md`; `MathematicalPhysics/**`,
  `Geometry/Relativity`, `Analysis/PDE`.
- **Recognize**: "dominant energy", "ADM mass", "Lieb–Thirring", "Thomas–Fermi", "Bogoliubov",
  "Laughlin", "KMS", "Heisenberg".
- **Lean shape**: Hilbert/Banach spaces, unbounded self-adjoint operators, quadratic forms,
  Gibbs states/KMS conditions, thermodynamic limits.

## T41. Operator algebras: von Neumann and C*

- **What**: Study von Neumann algebras and `C*`-algebras via traces, projections, factors,
  tensor products, comparison, ultrapowers, and classification.
- **Where**: OAI `docs/287.md`–`303.md`; `Analysis/FreeWords`, `Pureness`, `FiniteFactor`,
  `Analysis/JiangSu`.
- **Recognize**: "type II₁", "factor", "trace", "quasitrace", "Jiang–Su", "Cuntz algebra",
  "ultrapower", "Kadison".
- **Lean shape**: algebras as `StarAlgebra`/`CStarAlgebra`, Hilbert-space representations,
  projections as idempotents, traces as positive linear functionals.

## T42. Coarse geometry and assembly

- **What**: Study large-scale geometry of metric spaces via Roe algebras, coarse assembly maps,
  and K-homology; the coarse Novikov conjecture predicts rational injectivity.
- **Where**: OAI `docs/307.md`; `Topology/CoarseAssembly`.
- **Recognize**: "coarse disjoint union", "bounded geometry", "Roe algebra", "assembly map",
  "K-homology", "Novikov".
- **Lean shape**: metric spaces with bounded geometry, coarse equivalence, Hilbert modules/Roe
  algebras, `K`-theory maps.

## T43. Homotopy theory and higher categories

- **What**: Model structures on categories of higher-dimensional objects, nerves, Quillen
  equivalences, and algebraic models of homotopy types.
- **Where**: OAI `docs/312.md`, `317.md`; `CategoryTheory/Thomason`, `CategoryTheory/Globular`.
- **Recognize**: "model structure", "Quillen equivalence", "Street nerve", "globular",
  "∞-groupoid", "coherator".
- **Lean shape**: categories with model-category structure, adjunctions, weak equivalences;
  simplicial sets as combinatorial spaces.

## T44. Banach-space geometry and nonlinear classification

- **What**: Linear/nonlinear structure of Banach spaces: isometries of spheres, bi-Lipschitz
  equivalence, type/cotype, numerical range, approximation properties, asymptotic convexity.
- **Where**: OAI `docs/322.md`–`331.md`; `Analysis/LipschitzHilbert`, `Geometry/WeakHessian`,
  `Analysis/BiholderTransport`.
- **Recognize**: "Tingley", "bi-Lipschitz", "cotype", "Markov type", "Crouzeix", "numerical
  range", "Lipschitz-free", "asymptotic uniform convexity".
- **Lean shape**: normed/complete spaces as types with `Norm`/`CompleteSpace`, linear isometries,
  Lipschitz maps, compact operators, fixed-point theorems.

## T45. Differential geometry, isoperimetry, spectral geometry

- **What**: Isometric immersions, curvature classifications, isoperimetric profiles, nodal sets,
  and affine differential geometry.
- **Where**: OAI `docs/333.md`–`337.md`, `348.md`, `350.md`, `353.md`, `354.md`;
  `Geometry/SurfaceImmersion`, `SmoothYau`, `NodalSets`, `PrescribedRicci`.
- **Recognize**: "isometric immersion", "Cartan–Hadamard", "isoperimetric", "Einstein",
  "nodal set", "Bernstein", "flat torus".
- **Lean shape**: smooth manifolds, Riemannian metrics, geodesics, curvature tensors, Hausdorff
  measure; PDE systems for immersions.

## T46. Symplectic and Hamiltonian topology

- **What**: Symplectic forms, almost-complex structures, capacities, ball packings, Hamiltonian
  fixed points, and Arnold-type conjectures.
- **Where**: OAI `docs/342.md`, `343.md`, `347.md`; `Geometry/BallPacking`,
  `Geometry/TamingCompatibility`.
- **Recognize**: "tamed", "compatible", "symplectic capacity", "ball packing", "Hamiltonian
  diffeomorphism", "Arnold conjecture".
- **Lean shape**: symplectic manifolds as smooth manifolds with a closed nondegenerate 2-form,
  almost-complex structures, Hamiltonian flows, fixed-point sets.

## T47. PDE, geometric analysis, and inverse problems

- **What**: Existence/regularity/nonuniqueness for nonlinear PDE (Vlasov–Maxwell, Boltzmann,
  NLS, Lane–Emden, free boundaries), spectral geometry (hot spots, nodal sets), and inverse
  problems (Calderón, elasticity).
- **Where**: OAI `docs/362.md`–`374.md`; `Analysis/PDE`, `MathematicalPhysics/NavierStokes`,
  `Analysis/Conductivity`.
- **Recognize**: "global smoothness", "nonuniqueness", "free boundary", "hot spots",
  "Dirichlet-to-Neumann", "Lamé", "blowup".
- **Lean shape**: function spaces (Sobolev/`C^k`), weak derivatives, distributions, PDE
  solutions; boundary measurement operators.

## T48. Optimal transport and multi-marginal problems

- **What**: Monge/Kantorovich transport, Brenier maps, stability, MTW curvature, multi-marginal
  costs, and nonattainment.
- **Where**: OAI `docs/360.md`, `373.md`, `374.md`; `Geometry/WeakMTW`, `Analysis/Transport`.
- **Recognize**: "Brenier", "Wasserstein", "Monge ansatz", "Coulomb cost", "MTW", "displacement
  convexity".
- **Lean shape**: probability measures, pushforwards, cost functionals, optimal maps;
  Wasserstein distances.

## T49. Fine-grained complexity and mathematical optimization

- **What**: Exact algorithms and lower bounds (ETH/SETH), arithmetic circuit complexity, linear
  programming, and polytope diameter.
- **Where**: OAI `docs/378.md`–`380.md`; `Optimization/LinearProgramming`,
  `Computability/SubexponentialSAT`, `Algebra/DepthFive`.
- **Recognize**: "ETH", "exact counting", "arithmetic circuit", "Valiant hierarchy", "strongly
  polynomial", "Hirsch".
- **Lean shape**: Turing machines with explicit time/space bounds, arithmetic circuits as DAGs,
  polytopes as finite inequality systems.

## T50. Circuit lower bounds by gate elimination

- **What**: Prove a circuit-size lower bound by fixing an input and deleting the gates it makes
  irrelevant; charge the deleted gates to an edge/vertex-cover unit, then induct on the graph.
- **Where**: `pnp/MetaComplexity/L104`, `L102`, `L106`, `L204`, `L105`, `L154`, `L113`;
  `notes/note-1-edge-function-exact-size.md`.
- **Recognize**: "good leaf", "run", "fix an input", "cover number", "exact `|E|+τ−1`".
- **Lean shape**: `SimpleGraph`/`Finset` edge sets, an explicit circuit construction for the
  upper bound, a minimal-counterexample/induction for the lower bound, `omega` at the end.

## T51. AndCount normalization + finite reflection

- **What**: Convert an arbitrary monotone circuit to an `AndCountCircuit` normal form, reduce by
  graph automorphisms to finitely many orbits, and kernel-check the base cases.
- **Where**: `pnp/Defs/AndCountCircuit`, `pnp/Outside/L_meta_17473`/`17475` (`Convert`,
  `normalizeSingleton`, `Plane`, `AdjEquiv`), `pnp/Outside/L_meta_8545`/`16463`.
- **Recognize**: "WellFormed", "normal form", "orbit", "Stage", "decide +kernel".
- **Lean shape**: `AndCountCircuit` records, `Finset`/`List` invariants, `AdjEquiv` transport,
  `set_option maxRecDepth/maxHeartbeats` + `decide +kernel`.

## T52. Proof complexity: resolution, Res(⊕), polynomial calculus

- **What**: Lower-bound the length/degree of refutations via restrictions, rank/closure, or
  pseudo-reductions.
- **Where**: `pnp/ProofComplexity/Helpers/{Critical,BitPHP,PCToolkit,DegSizePlan,ExpanderAssembly}`;
  `pnp/Defs/ProofComplexity*`.
- **Recognize**: "pigeonhole", "wide clause", "rank of linear forms", "degree", "pseudo-
  reduction", "degree-to-size".
- **Lean shape**: clauses/lines as finite sets/lists, `IsRefutation`, `PCDerivable`, `Finset`
  cardinality and `Fintype` sums.

## T53. GCT subspace method

- **What**: Lower-bound determinantal complexity by bounding the dimension of linear spaces
  through a zero inside the permanent's zero set; tangent/Hessian conditions and a Fermat/Kneser
  lemma supply the bound.
- **Where**: `pnp/Gct/L035`, `L044`, `L050`, `L061`, `L064`, `Gct/Helpers/MainAssembly`.
- **Recognize**: "determinantal expression", "subspace method", "tangent space", "Fermat",
  "Kneser".
- **Lean shape**: `MvPolynomial`, `Submodule`, `finrank`, `pderiv`, Hessians, `Matrix.adjugate`,
  tangent-space lemmas.

## T54. Barriers: oracles, natural proofs, algebrization

- **What**: Show why a class of techniques cannot settle P vs NP: relativization (BGS), natural
  proofs (largeness/usefulness), algebrization (multilinear extensions).
- **Where**: `pnp/Library/Helpers/{BGSSeparation,NaturalVacuous,AlgCollapse}`; `pnp/Library/L072`.
- **Recognize**: "oracle", "diagonal", "natural property", "multilinear extension".
- **Lean shape**: oracle machines/configurations, `Accepts M A t x`, truth tables, polynomial
  extensions over finite fields.

## T55. Meta-complexity: MCSP, LGP, minimum complex

- **What**: Study the circuit complexity of truth tables (MCSP) and the local structure of
  minimum circuits (LGP/minimum complex/escape window).
- **Where**: `pnp/Defs/MetaComplexity*`, `Defs/MinimumComplex`, `pnp/MetaComplexity/L001–L095`.
- **Recognize**: "MCSP", "partial MCSP", "LGP", "minimum complex", "facet", "one-above",
  "escape window".
- **Lean shape**: `Language Bool`, truth tables, `HasCircuitSize`, `Finset (BoolFun n)`,
  `sInf`, `Relation.ReflTransGen`.

## How to add cards

Add a card when a technique appears in at least two results or is load-bearing for one major
result. Keep the four-part structure; link to `docs/NNN.md` or a GRH file. Prefer concrete
recognition cues ("what phrase will I see?") over general definitions.
