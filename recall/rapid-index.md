# Rapid recognition index

One line per technique/object: **what it is** and **where to look**. Use this when a task names
a method and you need the mental slot before opening a file. Fuller entries are in
`oai/02-techniques.md`, `grh/02-lib-map.md`, and `techniques/index.md`.

## Automorphic forms and GRH machinery

- **Adeles** — restricted product of local completions; the language for automorphic forms and
  adelic measures. (`Lib/Adelic`, T6)
- **Ideles** — units of the adeles; carry the adelic absolute value/modulus. (`Lib/Adelic/Adeles`)
- **Haar measure** — translation-invariant measure; normalized on adelic quotients. (T6)
- **Minkowski second theorem** — adelic lattice-point/covolume bound used in reduction theory.
  (`Lib/Adelic/Reduction/MinkowskiSecond`)
- **Poincaré series** — average a test function over a discrete group to build an automorphic
  form; unfold its Petersson product. (T4)
- **Petersson product** — inner product on cusp forms; unfolding turns it into geometric sums.
  (`Lib/Adelic/CuspForms/Petersson`)
- **Theta kernel / theta lift** — integrate against the Weil representation kernel to move forms
  between a dual pair. (T1)
- **Weil representation** — oscillator representation of the metaplectic group; the source of
  theta kernels. (`Lib/Weil/Construction/Model`)
- **Fock model** — holomorphic realization of the Weil representation; used for explicit theta
  functions. (`Lib/Weil/Fock`)
- **Seesaw identity** — an exact relation between theta lifts through a tower of dual pairs.
  (T2; `New/Seesaw/SeesawTheorem`)
- **Siegel–Weil formula** — identifies a theta integral with an Eisenstein series in the
  convergent range. (`grh/02-lib-map.md`; `Lib/SiegelWeil/Formula`)
- **Rallis inner product** — computes inner products of theta lifts via local zeta integrals.
  (`Lib/SiegelWeil/RallisInner`)
- **Bessel function** — matrix coefficient of a discrete-series representation; appears in
  Poincaré-series unfolding. (`Lib/DiscreteSeries/Bessel`)
- **Discrete series** — square-integrable irreducible unitary representations; archimedean
  building blocks. (`Lib/DiscreteSeries`)
- **Trace formula** — compares traces of Hecke operators via orbital integrals.
  (`grh/02-lib-map.md`; `Lib/LocalGL/TraceFormula`)
- **Automorphic Galois representation** — `ℓ`-adic representation whose Frobenius traces are
  Hecke eigenvalues. (T7)
- **Hecke character** — continuous character of the idele class group; gives Hecke L-functions.
  (`Lib/ClassField/HeckeCharacter`)
- **Artin reciprocity** — the abelian class field theory isomorphism. (T11)
- **Chebotarev** — Frobenius elements at degree-one primes are dense in the Galois group. (T11)
- **Selmer group** — Galois cohomology classes satisfying local conditions. (T8)
- **Ribet's method** — congruences + auxiliary primes to control denominators/Selmer groups.
  (T8)
- **Taylor–Wiles patching** — patching deformation rings to prove modularity. (T8)
- **`B_dR`** — Fontaine's filtered `p`-adic period field with Galois action. (T9)
- **Kisin module** — Breuil–Kisin module classifying crystalline `p`-adic lattices. (T9)
- **Étale cohomology** — sheaf cohomology on the étale site; proper base change computes on
  fibres. (T10)
- **Shimura variety / PEL moduli** — moduli of abelian varieties with polarization, endomorphisms,
  level; theta lifts live here. (`Lib/Shimura`)
- **CM point / complex multiplication** — explicit points on Shimura varieties; CM main theorem.
  (`Lib/CM`)
- **`HasLogBound`** — GRH's typeclass for monomial upper/lower bounds on the scales. (`grh/03`)
- **`HeightLe`** — height bound for families indexed by `ℓ`-adic embeddings; product formula
  gives non-negativity. (`New/Heights`)

## Analytic number theory

- **Landau's lemma** — a one-sign Dirichlet integral bounded by `x^β` has no pole right of `β`.
  (T5)
- **Zero-free region** — a half-plane where an L-function has no zeros; GRH is the optimal one.
- **Pólya–Vinogradov** — bounds character sums via Fourier/geometry of numbers.
  (`Lib/Analytic/PolyaVinogradov`)
- **Quadratic-twist zero-free region** — non-vanishing for twisted L-functions; rules out real
  zeros in the GRH endgame. (`Lib/Analytic/QuadraticTwist`)
- **Mellin transform** — converts Dirichlet series/prime sums into analytic functions; poles
  encode zeros. (`New/Endgame/PrimeError`)
- **Stirling's formula** — asymptotic for `log n!`; used for the level prime choice.
- **Sieve** — remove residue classes to estimate primes/power-free values; local densities.
  (T12)
- **Pretentiousness** — distance from multiplicative functions to `χ(n)n^{it}`; controls
  correlations. (T13)
- **Chowla/Elliott** — correlations of Liouville/Möbius and multiplicative functions. (docs/007)
- **Dickman function** — limiting distribution of largest prime factors. (docs/012)
- **Patterson's moment** — first moment of cubic Gauss sums over Eisenstein primes. (docs/023)
- **Jacobsthal function** — maximal gap between integers coprime to a modulus. (docs/021)

## Algebra, geometry, topology

- **Hodge structure** — decomposition of cohomology with a Hodge filtration; Hodge classes are
  `(p,p)` classes. (T20)
- **Cycle class map** — maps algebraic cycles to cohomology classes. (T20)
- **MMP** — minimal model program: contractions, flips, termination. (T19)
- **Seshadri constant** — local positivity invariant of a line bundle at points. (docs/039)
- **Klt pair / complement** — log-canonical singularities and a divisor making `K_X+Δ+B` klt.
  (docs/066)
- **Brunn–Minkowski** — volume inequality for Minkowski sums; log version for interpolation.
  (docs/091)
- **Mahler volume product** — `|K||K°|`; minimized by Hanner polytopes/simplices. (docs/087)
- **Petty projection inequality** — projection-body volume vs. body volume. (docs/088)
- **Metric embedding / distortion** — embed a metric space into `L_p` with bounded distortion.
  (T26)
- **Bi-Lipschitz equivalence** — coarse metric equivalence; need not preserve linear structure.
  (docs/324)
- **Banach space type/cotype** — Rademacher averaging invariants; `K`-convexity. (docs/326)
- **Markov type** — metric test for superreflexivity. (docs/327)
- **Numerical range** — `W(A)={⟨Ax,x⟩}`; Crouzeix inequality bounds `‖P(A)‖` by `2 sup_W‖P‖`.
  (docs/325)
- **CAT(0)/CAT(−1)** — nonpositively/negatively curved metric spaces; convexity of distance.
  (T38)
- **RCD(K,N)** — metric-measure curvature-dimension condition; weak Hessian/geodesic calculus.
  (docs/356)
- **Isoperimetric profile** — minimal boundary for given volume; `T³` profile has balls/tubes/
  slabs. (docs/354)
- **Einstein metric** — `Ric=λg`; positive-curvature 4-manifolds classify as `S⁴/CP²/RP⁴`.
  (docs/348)
- **Nodal set** — zero set of an eigenfunction; Yau predicts `√λ` size. (docs/350)
- **Affine Bernstein** — entire convex affine-maximal graph is a paraboloid in dims 3–9.
  (docs/353)
- **Symplectic capacity / ball packing** — obstructions to symplectic embeddings. (T46)
- **Tamed/compatible almost-complex structure** — `ω` tames `J`; compatibility is stronger.
  (docs/342)
- **Hamiltonian fixed point / Arnold** — fixed points of Hamiltonian diffeomorphisms vs. critical
  points. (docs/347)
- **Weisfeiler–Leman** — graph refinement algorithm; equivalence complexity. (docs/133)
- **Kazhdan–Lusztig polynomial** — invariant of Bruhat intervals; combinatorial invariance.
  (docs/168)

## Combinatorics

- **Szemerédi** — density of sets with no `k`-term progressions. (docs/159)
- **Van der Waerden** — monochromatic progressions in colorings; superexponential numbers.
  (docs/160)
- **Ramsey number** — clique/independent set threshold; off-diagonal exponents. (docs/170)
- **Flag algebra / container** — extremal graph/hypergraph counting methods.
- **Sidorenko** — homomorphism-density inequality for bipartite patterns. (docs/161)
- **Ryser covering** — intersecting `r`-partite hypergraph cover bound. (docs/162)
- **Matroid / polymatroid** — independence structures; base counting/intersection. (T32)
- **Expander / coboundary expander** — spectral or high-dimensional expansion. (docs/177)
- **Crossing number** — minimum crossings of a drawing; Harary–Hill/Zarankiewicz. (docs/165)
- **Sunflower** — family with constant pairwise intersections; Erdős–Rado bounds. (docs/379)
- **Maker–Breaker** — positional game; Snaky in 21 moves. (docs/187)
- **Thin tree** — spanning tree crossing every cut sparsely. (docs/174)

## Probability and statistical mechanics

- **Markov chain mixing** — convergence to stationarity; spectral gap/cutoff. (T35)
- **Coupling** — construct two copies to bound total variation. (T35)
- **Log-Sobolev / Poincaré** — functional inequalities controlling mixing. (T35)
- **Percolation** — random subgraph connectivity; `p_c`, uniqueness/nonuniqueness. (T33)
- **Kesten–Stigum threshold** — reconstruction threshold `dλ²=1` on trees. (docs/229)
- **Factor of IID** — equivariant construction of a process from iid labels. (docs/231, 236)
- **SLE** — Schramm–Loewner evolution; conformally invariant random curves. (docs/230)
- **Spin glass / SK model** — random quadratic Hamiltonian; Parisi variational formula. (T34)
- **Parisi formula** — free energy as infimum over hierarchical trial laws. (docs/221)
- **Perceptron** — random threshold function; free energy/jamming. (docs/222)
- **First-passage percolation** — random metric; time constant and geodesics. (docs/212)
- **Random planar map** — random triangulation; Brownian CRT/LQG limits. (docs/211)

## Analysis and PDE

- **Carleson theorem** — a.e. convergence of Fourier series for `L²`. (docs/075)
- **Restriction / Kakeya** — Fourier restriction and tube-incidence bounds. (docs/079)
- **Local smoothing** — gain of derivatives for dispersive propagators. (docs/079)
- **Calderón–Zygmund** — singular integral decomposition. (`oai/02-techniques.md`)
- **Riesz transform** — higher-dimensional Hilbert transform; rectifiability. (docs/081)
- **Maximal function** — sup of averages; Sobolev regularity. (docs/085)
- **Optimal transport / Brenier map** — pushforward minimizing quadratic cost. (T48)
- **MTW condition** — Ma–Trudinger–Wang curvature; regularity of optimal maps. (docs/360)
- **Free boundary** — Bernoulli obstacle; critical dimension 7. (docs/367)
- **Hot spots** — first Neumann eigenfunction extrema on the boundary. (docs/369)
- **Lane–Emden** — semilinear elliptic system; subcritical nonexistence. (docs/370)
- **NLS / blowup** — nonlinear Schrödinger; self-similar finite-time blowup. (docs/371)
- **Navier–Stokes** — incompressible viscous flow; computation/regularity. (docs/376)
- **Boltzmann** — kinetic equation; nonuniqueness of entropy solutions. (docs/363)
- **Vlasov–Maxwell** — kinetic plasma model; global smooth solutions. (docs/362)
- **Calderón inverse problem** — boundary measurements determining conductivity. (docs/365)
- **Lamé moduli** — isotropic elasticity parameters; uniqueness from boundary data. (docs/372)

## Complexity and optimization

- **PCP theorem** — NP proofs checkable with constant queries. (T21)
- **Unique Games** — special label cover with permutations/translations. (T21)
- **Hardness of approximation** — NP-hardness of beating a ratio. (T21)
- **FPRAS** — fully polynomial randomized approximation scheme. (T23)
- **Arithmetic circuit** — DAG of `+`,`×`; lower bounds via tensor rank/partial derivatives.
  (T22)
- **Tensor rank / border rank** — minimal decomposition of a tensor. (T22)
- **PSD rank / extended formulation** — semidefinite lift size of a polytope. (docs/126)
- **Integrality gap** — LP/SDP optimum vs. integral optimum. (docs/117)
- **ETH** — Exponential Time Hypothesis; false per docs/378.
- **Strongly polynomial LP** — step count polynomial in `m,d`, not bit length. (docs/380)
- **Hirsch conjecture** — diameter of a polytope graph; polynomial version false. (docs/380)
- **Edit distance** — string metric; `ℓ₁` distortion. (docs/099, 121)

## Operator algebras, logic, groups

- **von Neumann algebra** — weakly closed `*`-algebra of bounded operators. (T41)
- **Type II₁ factor** — finite factor with a trace; free group factors. (docs/287)
- **`C*`-algebra** — norm-closed `*`-algebra. (T41)
- **Quasitrace** — subadditive trace-like functional; can be nonadditive. (docs/294)
- **Jiang–Su algebra `Z`** — finite nuclear simple `C*`-algebra; `Z`-stability. (docs/299)
- **Cuntz algebra** — simple purely infinite `C*`-algebra. (docs/303)
- **Coarse assembly / Roe algebra** — large-scale index theory; Novikov conjecture. (T42)
- **Categoricity** — uniqueness of models in a cardinal; AEC/eventual categoricity. (docs/240)
- **Turing degrees** — computability ordering; rigidity. (docs/241)
- **Partition Principle** — surjection ⇒ injection; weaker than AC. (docs/244)
- **Cannon's conjecture** — hyperbolic group with `S²` boundary acts on `H³`. (docs/246)
- **Boone–Higman** — decidable word problem ↔ embeds in finitely presented simple group.
  (docs/250)
