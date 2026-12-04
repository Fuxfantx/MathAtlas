# GRH-compact — map of `src/New`

`src/New` is the proof proper (219 files). `src/Lib` (573 files) is background. This note
follows the dependency flow and explains what each subdirectory contributes to Theorems A, B, C
and the final ★ inequality. Paths are relative to `grh-compact/src/New/`.

## 1. Dependency picture

```
Data/  (parameters, fields, scales, twists, existence)
  │
  ├── Curve/      CM curve E, theta products, jets, p-adic divisibility
  ├── Columns/    algebraic forms on definite U(k), local statements, size
  ├── Seesaw/     seesaw identity for the theta chain; index types; frames
  ├── Filling/    Poincaré series, moments, sieve  ─────────────► Theorem B
  ├── Exchange/   exchange theorem for theta integrals, grids, L-values ─► Theorem C
  ├── Rows/       rows, volumes, heights, separation, carrier ──────────► Theorem C
  ├── Heights/    abstract height calculus (HeightLe, product formula)
  ├── Trace/      good idempotent, trace transfer, label rigidity
  ├── TwistedHecke/ twisted Hecke operators, elementary divisors, counting
  ├── DiscreteSeries/  archimedean discrete-series/Bessel analysis
  ├── RealPlace/  real-place Bessel integrals, tower bounds
  ├── SiegelWeil/ Rallis/Siegel–Weil vanishing, periods
  ├── Selmer/     Galois reps of theta lifts, twists, Selmer bounds, Ribet
  ├── Patching/   Taylor–Wiles patching at one prime
  ├── Lift/       Kisin-module/crystalline exponent bounds
  └── Endgame/    Theorems A, B, C; prime error; one-sided criterion
        │
        └── Main.lean : star_inequality → eventually_primeError_le_rpow → New.grh
```

## 2. `Data/` — the setup layer

| File | Role |
|---|---|
| `Data/AdmissibleData.lean` | `Parameters`, `Data`: `N₀=18480`, `d`, `K`, `E`, scales `x,x₁,b`, ranks `m,r,k`, thick places, primes `g₀,g₁`, level `N`, weights, `primeSum`, `remainder`, `budget`, `dirCost`. |
| `Data/Different.lean` | `Parameters`, `K = ℚ(√−d)`, `E = K(ζ)`, infinite places as a group, CM type. |
| `Data/DataExist.lean` | Existence of admissible data for every large `x`; Behrend sets and class-group pigeonhole. |
| `Data/Magnitudes.lean` | Logarithmic size calculus; `HasLogBound` / `HasLogUpper` / `HasLogLower` API. |
| `Data/Weights.lean` | Size comparisons among nominal weights and lift weights. |
| `Data/ChosenPlaceLevels.lean` | Chosen places above `g`, group order, principal level, trivial stabilizers. |
| `Data/WeilDataOfE.lean` | Decomposition of primes and Frobenius in `E/K`. |

**Key API to remember**: `D.le_of_hasLogBound` compares two monomials in `x,x₁,b` by their
exponents; this is how the proof replaces asymptotic bookkeeping.

## 3. `Curve/` — the CM curve and theta products

The base geometric object is a CM elliptic curve with a tight frame of theta functions; its
jets encode integrality and divisibility at non-split primes.

| File | Role |
|---|---|
| `Curve/ConjugateGenerator.lean` | Galois action on translates of a theta product; integral bounded scaled vacuum values. |
| `Curve/ThetaProducts.lean` | Theta products along tight frames; integral up to one exponential coupling partner places. |
| `Curve/FormalParameter.lean` | Jets of products of torsion translates of theta are integral after scaling. |
| `Curve/FrameSections.lean` | The jet series of a Weil vector is the Taylor series of its theta function. |
| `Curve/TightFrameExists.lean` | Tight frames of every large length with a vector whose every `s₁·conj τ(v)` is a `p`-adic unit. |
| `Curve/JetDivisibility.lean` | Tilting matrices that kill Frobenius pairings at controlled determinant cost. |
| `Curve/KatzDivisibility.lean` | Sharpness of Katz's divisibility via a multiplicative inequality between jets. |
| `Curve/IntegralVacuum.lean` | Admissible sums of vacuum translates with explicit denominators. |
| `Curve/ConjugatesOfJets.lean` | p-adic bounds transfer from theta products to jets. |
| `Curve/DepthPairs.lean` | Choice of admissible pairs and numerical bound against predicted valuation. |
| `Curve/LiveSum.lean` | Names for asked divisibility, gain, loss, short/served primes. |
| `Curve/PeriodDefs.lean` | `s₀`, an `f`-th root of `chiFin(α)⁻¹`, and its absolute value. |

**Technique**: *theta products and their jets* give an explicit integral model whose
divisibility at non-split primes is controlled by Katz's theory; this is how the "prime" side of
the argument enters the geometry.

## 4. `Columns/` — algebraic forms on definite U(k)

| File | Role |
|---|---|
| `Columns/ColumnDefs.lean` | `Data.Column`: algebraic forms on `X₀` of weight `(κ,0)` fixed by the level; `Data.Stage`; branching/restriction. |
| `Columns/LocalStatement.lean` | Scaled Hecke operator passes the chain; divisibility of its image at non-split primes. |
| `Columns/ChainValuation.lean` | Determinant theta class sum: twist-free expansion and norm relation on adding a place. |
| `Columns/JetExponentBound.lean` | Marked primes at inert `p`: orders of `−p`, parity, balance; scaled Hecke operator. |
| `Columns/MarkedPrimeType.lean` | Scaled Hecke operator at a marked prime has image of small index on columns. |
| `Columns/SizeEstimates.lean` | Row lengths, factorial sizes, class counts, sum of allowed losses. |
| `Columns/TwistedHeckeType.lean` | Valuation at `N` of character factors and of data mod `N`. |

**Technique**: definite unitary groups give finite-dimensional spaces of algebraic modular
forms (Gross). Hecke operators and their elementary divisors control indices; local divisibility
is checked prime by prime.

## 5. `Seesaw/` — the identity that powers everything

| File | Role |
|---|---|
| `Seesaw/SeesawTheorem.lean` | **The seesaw identity**: for ramified columns `φ`, the restricted definite chain of lifts of `φ` equals a non-zero constant (independent of `φ` and twist) times the indefinite chain of lifts of the Poincaré series of `φ`. Proved by downward induction with finite cuts. |
| `Seesaw/IndexTypes.lean` | The letter dictionary: `π`, chosen places, residue characters `ω`, `μ♭`, `χ`, pairs, twists, `μ_j⁰`, `Y_j`, `W_j`, `G`, `e₀`, `N`, `logLevelTarget`. |
| `Seesaw/UnfoldingStages.lean` | Function left after `k` unfoldings; its support. |
| `Seesaw/IntegralAsCosetSum.lean` | Finite coset cut with multiplicities dividing powers of `q`; period as weighted finite sum. |
| `Seesaw/AdmissibleComb.lean` | Calculus of finite combinations tracking support, denominator and size. |
| `Seesaw/FramesForY.lean` | Glued lattice is unimodular; real frames exist for `Y_j`. |
| `Seesaw/GradingsOfY.lean` | Levels, finite data, Weil actions and tame characters of row lifts. |
| `Seesaw/GoodDatumExists.lean` | Constant terms of the chain's finite data are admissible sums with controlled denominators. |
| `Seesaw/LinesStep.lean` | Support of unfolded periods: lattice lines move at most one step per lift. |
| `Seesaw/EqualLinesOrbit.lean` | Lattice bases adapted to the flag; nearness and glue conditions. |
| `Seesaw/DoubleLiftValue.lean` | Two unfolding steps equal a double theta lift of the evaluated datum. |
| `Seesaw/EdgePair.lean` | Finite part of the zero term; frequency in the dual period lattice. |
| `Seesaw/LatticeAndTorsionDefs.lean` | `gradedLatticeBasis`, admissible combinations of translates. |
| `Seesaw/StandardLatticeLevel.lean` | Congruence subgroup mod `π` maps into `Kf`; base case of support bound. |
| `Seesaw/LiftCharacters.lean`, `NamesAtSplitLevel.lean` | Column level at `N` as a mirabolic group; Gauss-sum Hecke operator slides through the chain. |
| `Seesaw/AdmissibleEvaluation.lean` | Denominator control under adjoints/conjugation; membership in glued lattice. |
| `Seesaw/BesselGeneric.lean` | Column coordinates and projection to rows. |
| `Seesaw/PairTensorData.lean` | Integral branching pairing; definite periods as class sums. |

**What to remember**: the seesaw identity is an exact, finite, denominator-controlled identity.
It converts a problem about the definite side (columns, integrality, indices) into one about the
indefinite side (rows, Poincaré series, prime weights), and vice versa.

## 6. `Filling/` — Theorem B and the existence of rows

| File | Role |
|---|---|
| `Filling/FillingTheorem.lean` | **`Data.ramifiedColumns_fill_rows`**: for every subspace `F` of rows, some level translate of the projected Poincaré series keeps, modulo `F`, ramified columns of dimension at least nearly `½(1 − dim F/dim rows)` times all columns. Hence rows exist and few translates span almost all rows. |
| `Filling/PoincareSeries.lean` | Poincaré series from a cut-off Bessel function: convergence, being a form, unfolding, inner products. |
| `Filling/Moments.lean` | Trace of a small central projection on Bessel-subgroup terms is small. |
| `Filling/GlobalSieve.lean` | Adelic sieve: one-sided Poisson summation per pivot, frequency sum bound, final sieve inequality. |
| `Filling/AmplitudeSums.lean` | Second-moment blocks: convergence, cut, weight change, moves, identity term. |
| `Filling/CrudeEnergy.lean` | Incoherent/degenerate pairs are negligible; agreeing characters force a level. |
| `Filling/BoxPartition.lean` | Positive form on links; lifts to the lattice; dimension/isotropy of links. |
| `Filling/SchurTest.lean` | Energy of second-moment terms; splitting; passage to cut Bessel functions. |
| `Filling/ThinClasses.lean` | Schur-test bound for total amplitude of a thin double-coset class. |
| `Filling/FillingData.lean` | Polynomial identity splitting a product of determinants. |
| `Filling/FillingAdmissible.lean` | Index and class counts of columns; filling data admissible. |
| `Filling/RowDimension.lean` | Dimension of rows ≤ group order × degree × mass. |
| `Filling/NearTerms.lean` | Siegel's lemma for hermitian lattices; convergence of height zeta of subspaces. |
| `Filling/GlobalToLocal.lean` | Dictionary global data ↔ places; phase sums as local integrals. |
| `Filling/FiniteSystem.lean` | One-sided Siegel formula at `T`; top kernel dominates phase sums. |
| `Filling/LatticeChart.lean` | Continuity/norm formulas for product Bessel function, kernel, amplitudes. |
| `Filling/StandardLevel.lean` | Finite place level and gauges; masses of `K`. |
| `Filling/TopFloor.lean` | Finite Bessel function; shell/frequency/bottom-value bounds. |
| `Filling/GramLiouville.lean` | Discriminant of lattice points in a subspace; Liouville inequality. |
| `Filling/UnipotentCovolume.lean` | Explicit covolume of level-`g` unipotent group in scaled coordinates. |

**Technique**: *Poincaré series + second-moment / sieve*. The filling theorem is a quantitative
spanning statement: instead of constructing rows directly, it shows that translates of the
Poincaré series of columns cannot be confined to a proper subspace. The proof unfolds the
Petersson inner product, applies Poisson summation and a sieve, and bounds the resulting
incoherent/degenerate terms.

## 7. `Exchange/` — Theorem C's geometric engine

| File | Role |
|---|---|
| `Exchange/ExchangeTheorem.lean` | **Exchange theorem**: for hermitian spaces `V,V'` of complementary rank in `W`, theta integrals over `U(V)` and `U(V')` agree on matched ramified data up to a nonzero constant `c` with `|c|² = C·LValueProd`. |
| `Exchange/OneSquare.lean` | Up-then-down and down-then-up theta lifts agree on partner data up to `L`-values. |
| `Exchange/TriangleArrows.lean` | Lifts and descents form a triangle with two laws. |
| `Exchange/ChainNorms.lean` | Chain of theta lifts is injective; inner product and level index count. |
| `Exchange/TriangleNorms.lean` | Abstract triangle: chains injective, Gram determinant factors over first arrows. |
| `Exchange/ExchangeDifference.lean` | Difference of both theta integrals is an equivariant functional of one partner datum. |
| `Exchange/PartnersMatch.lean` | Locally constant partner data are matched pairs. |
| `Exchange/RealPair.lean` | Matched real data giving the exchange identity at the top of the tower. |
| `Exchange/DeterminantVectors.lean` | Determinant vectors in Fock space are cone integrals one floor up. |
| `Exchange/NonnegativeVanishing.lean` | Theta integral coefficient vanishes at non-negative-definite forms via circle weights. |
| `Exchange/EqualRankValue.lean` | Removing hyperbolic planes preserves the exchange identity. |
| `Exchange/LowRankIdentity.lean` | Orbit terms of theta kernel with standard ramified datum at parabolic points. |
| `Exchange/SquareLawFourier.lean` | Theta integrals under isometric/opposite hermitian space change. |
| `Exchange/GridParameters.lean`, `GridMove.lean`, `RowLadder.lean` | Grids, signs, interlacing, staircase periods, one-square lemma on a grid square. |
| `Exchange/CrudeRows.lean` | **`Data.crude_rows`**: cruder forms complete a family to a basis. |
| `Exchange/CrudeModularData.lean` | Kernels, data and the definite chain `B` named. |
| `Exchange/GridFirstColumns.lean` | Twist-free restriction to level `g`; periods under translation; index ratios. |
| `Exchange/GridModuli.lean` | Lifts killed by Hecke polynomial at smallest root; real data exist. |
| `Exchange/LValueRatio.lean` | Finitely many pairs `(character, integer)` from finiteness of tame Hecke characters. |
| `Exchange/BlockPartners.lean` | Sections over cosets; matched pairs are `GL`-stable and determined by one side. |
| `Exchange/StableSpaces.lean` | A stable space containing a standard datum contains all partner data. |
| `Exchange/StandardCoefficients.lean` | If coefficients at unimodular indices vanish, all standard ramified data are killed. |
| `Exchange/AlgebraicPartDefs.lean`, `AlgebraicPartConjugates.lean` | Weights/Harish-Chandra parameters fit lift hypotheses; Galois conjugate of lift is lift for conjugate character. |
| `Exchange/CharacterLiftNorm.lean` | Norm of adjoint lift from `W_j`: twist-free constant, explicit count, Hecke sum. |
| `Exchange/CostOfSquares.lean` | Bookkeeping: exchange constants cost one square. |
| `Exchange/TriangleLevelExponent.lean` | Integrality of lift; integral group-ring element interpolating tame twists of L-values. |

**Technique**: *exchange theorem for theta integrals of complementary rank* (a seesaw-style
identity in a tower of unitary dual pairs). It lets the proof move between definite and
indefinite models at the cost of explicit `L`-values, which are then controlled by heights.

## 8. `Rows/` — the target and its volumes

| File | Role |
|---|---|
| `Rows/RowVolume.lean` | `Data.volume_iota_eq_prod_liftVolume`: `𝔷(ϑ) = |c(ϑ)|^D ∏_j liftVolume(ϑ^j)`; volume of the chain factors over single lifts. |
| `Rows/LiftVolumeHeight.lean` | Height bound for untwisted/twisted volume of one lift; the rows repay the cost of idle directions. |
| `Rows/HeckeValueHeight.lean` | Inverse ratio of twisted Hecke values has height repaying one direction. |
| `Rows/LineArithmetic.lean` | Coefficient vectors integral off the conductor and small when untwisted; twisted theta forms lie on one line. |
| `Rows/LineCoordinates.lean` | Index sets, characters, moduli, polynomials of comparison construction. |
| `Rows/ComparisonForms.lean` | Integral comparison forms seeing the twist through one number. |
| `Rows/CartanIntegrality.lean` | Denominator lost by the Cartan product at the glued lattice. |
| `Rows/GluedFormTheta.lean` | Some jet with indicator datum is no more divisible than predicted, at every prime. |
| `Rows/Separation.lean` | Main result: products of theta forms detect all good forms (`Data.eq_zero_of_integral_fNatural_tableTheta`). |
| `Rows/SparseThetaSum.lean` | Crude formal degree bound; rotation argument isolating a value at a point where `|F|` is at least half its supremum. |
| `Rows/MemberKernels.lean` | Cauchy-type bounds for conjugates of theta jets and Schur jets. |
| `Rows/MemberOrthogonality.lean` | Forms killed by `θ`, reflection sums and one Hecke polynomial have zero theta periods. |
| `Rows/NaturalFormNear.lean` | Carrier is non-zero, level one, rapidly decreasing, holomorphic. |
| `Rows/Carrier.lean` | Matched identity summed on a square block; datum reduces to one coset's class sum. |
| `Rows/RealMatching.lean` | Real-place matching of determinant polynomials via invariant functionals on Fock space. |
| `Rows/SemiInvariantNorm.lean` | Products of polynomials: weights add, norm bounds multiply. |
| `Rows/PartnerCut.lean` | Stabilizer subgroup and column data; on it the datum is a product. |
| `Rows/StackedDeterminants.lean` | Auxiliary dual pair: levels, characters, theta descent, Hecke test polynomial. |
| `Rows/MonomialCoefficientVector.lean` | Crude exponential bounds for conjugates of cleared L-values. |

**Technique**: *height of a determinant of a theta lift*. The squared covolume is
`𝔷(ϑ)=det(Θ_ϑ*Θ_ϑ)`. The product formula converts integrality and comparison-form data into
archimedean height bounds. The factorization over the `m` single lifts is what makes the main
term cancel.

## 9. `Heights/` — abstract height calculus

| File | Role |
|---|---|
| `Heights/Heights.lean` | `HeightLe`: height of a family indexed by `ℓ`-adic embeddings; additivity, product formula, `HeightLe.nonneg` (height of `1` is `≥0`). |
| `Heights/OneDeterminant.lean` | Positive-type functions avoid singular minors; Hilbert–Schmidt variance inequality giving spread. |

**Technique**: *heights as a bookkeeping device*. Heights add under products, powers and
inverses; the product formula says the height of the constant family `1` is non-negative. This
turns the identity `(𝔷θ/𝔷1)² · (𝔷1²/𝔷θ²)=1` into an inequality between the two volume ratios.

## 10. `Trace/` — good forms and transfer

| File | Role |
|---|---|
| `Trace/GoodIdempotent.lean` | `e₀ ∈ ℂ[G]` central self-adjoint idempotent; `Data.rows` are its image on principal-level forms; `rowDim`; spaces `Y_j,W_j`; auxiliary pairs. |
| `Trace/GoodFormTransfer.lean` | Good forms on different unitary groups have equal traces. |
| `Trace/LabelRigidity.lean` | A Hecke eigensystem meets at most one primitive cuspidal type at a chosen place. |
| `Trace/BadShare.lean` | Bound `bad_share_le` for the share of bad types. |

**Technique**: *central idempotents and trace comparison*. The "good" subspace is cut out by a
sum of tuple idempotents, making it stable under Hecke operators and comparable across groups.
This is how the proof transfers eigensystems and labels between definite and indefinite models.

## 11. `TwistedHecke/` — index control

| File | Role |
|---|---|
| `TwistedHecke/ElementaryDivisors.lean` | Twisted Hecke operator has small elementary divisors; approximate projector; Smith form of ends. |
| `TwistedHecke/TwistingData.lean` | Frobenius-twisted circle of letters: action, depth, excess, weight conditions. |
| `TwistedHecke/FrobeniusFactors.lean` | Frobenius-power products of generic matrices: monomial weights track excess. |
| `TwistedHecke/ClassMeans.lean` | Integral conjugation-invariant means on generic Levi matrices splitting evaluation at 1 by weight. |
| `TwistedHecke/RootLemma.lean` | A term least in all frames obeys Frobenius inequalities; Gauss filtrations. |
| `TwistedHecke/Counting.lean` | Flag count; amplification bounds dimension of conditioned forms by flags times lattice points. |
| `TwistedHecke/DeepFormCost.lean` | A form deep in every frame has a monomial of large cost. |
| `TwistedHecke/InterlacingCone.lean` | Cyclic interlacing cone volume as a signed sum over permutations. |

**Technique**: *Smith normal form / elementary divisors* of a Frobenius-twisted Hecke operator.
This is the source of the index bound in Theorem A.

## 12. `DiscreteSeries/` and `RealPlace/` — archimedean analysis

| Area | Role |
|---|---|
| `DiscreteSeries/BesselExistence.lean` | Bessel system tied to weight, degree and discrete-series projector. |
| `DiscreteSeries/GaussianShape.lean` | Near 1 the coefficient is explicit phase times real factor, uniform error. |
| `DiscreteSeries/MinorExpansion.lean` | Second-order expansion of log principal minors near 1. |
| `DiscreteSeries/RestrictionLemma.lean` | Period of deep-level Poincaré series equals main term up to explicit error. |
| `DiscreteSeries/TwoFactorSetup.lean` | Steep parameters; phase cancellation; integrand large only near diagonal `U(X)`. |
| `RealPlace/BandLimits.lean` | Band limits and energy bound for cut Bessel function at a real place. |
| `RealPlace/BesselCut.lean`, `BesselOrthonormal.lean` | Cut Bessel functions; coordinates of a Bessel system are orthonormal. |
| `RealPlace/CellNeighbourhood.lean` | Jacobian/injectivity of open-cell double coset chart of `U(p,q)`. |
| `RealPlace/GramSection.lean`, `GramSectionBounds.lean` | Explicit unitary section of every open-cell double coset; norm/derivative bounds. |
| `RealPlace/OpenCellBound.lean` | Mean-square bound for Bessel integrals on the open cell. |
| `RealPlace/SobolevCell.lean` | Lower bound for Haar integral via open-cell chart, explicit constant. |
| `RealPlace/LocalTheorem.lean` | Weighted bounds for pairings of cut Bessel kernels, descent between floors. |
| `RealPlace/FloorKernels.lean`, `LevelGauge.lean`, `Size.lean`, `FlatCharts.lean`, `ComplexGauge.lean`, `ComplexShells.lean`, `WeightPlancherel.lean` | Tower method: measure as a tower of big cells; floor-by-floor kernel pairings; Plancherel bounds. |
| `RealPlace/FrameNorm.lean` | Frame vectors and size modulo Bessel subgroup. |
| `RealPlace/VolumeKernel.lean` | Frames with equal Gram block and congruent middle parts are lattice translates. |

**Technique**: *Bessel functions and the tower/floor method* for real unitary groups. The
archimedean integrals in the Poincaré series are evaluated by reducing to an open Bruhat cell,
bounding Bessel kernels, and summing floor by floor.

## 13. `SiegelWeil/` — vanishing and periods

| File | Role |
|---|---|
| `SiegelWeil/AuxPairVanishing.lean` | Vanishing descent for one level datum passes to all data via reflection sums. |
| `SiegelWeil/DescentsVanishPlanes.lean` | Climbing the theta tower: bounded descents with too small a Hecke root vanish. |

These support `Rows/MemberOrthogonality` and the separation theorem: non-lifts sharing one Hecke
root have zero theta periods.

## 14. `Selmer/`, `Patching/`, `Lift/` — the Galois side

| File | Role |
|---|---|
| `Selmer/AptTupleDefs.lean` | A "column" is a conjugate self-dual `ℓ`-adic representation with prescribed jumps; a "row" is one with `S` empty whose lattices span all matrices. |
| `Selmer/FitTwists.lean` | Adjoint of the Hecke polynomial operator in each Galois-conjugate Petersson product. |
| `Selmer/FitTwistsExist.lean` | **Existence of twists `θ_ι`, one per embedding, whose first `m` powers have few congruences (`IsFitFamily`).** |
| `Selmer/RowsExist.lean` | A twist-free row gives traces of lifts; every good eigensystem has a row. |
| `Selmer/TwistForRows.lean` | One anticyclotomic twist makes all Selmer groups short. |
| `Selmer/TwistTheorem.lean` | Boundedly many tied primes shorten Selmer groups; one anticyclotomic twist then does, controlling `L`-values. |
| `Selmer/RibetElement.lean` | Ribet's Hecke element for columns with ties; valuation at the lift within budget. |
| `Selmer/RibetCramer.lean` | Ribet's operator by Cramer's rule twice; normalizing element; Amitsur for families. |
| `Selmer/RibetFirstOrder.lean` | Fitting ideal of one character contains `∏X_j` times a polynomial with bounded constant term. |
| `Selmer/CrystallineBound.lean`, `CrystallineRank.lean` | Crystalline losses above `ℓ` are affordable; rank formula for `Z_f(L)`. |
| `Selmer/DenominatorBound.lean`, `DeterminantBound.lean` | Denominator of projection to theta lifts bounded without even classes. |
| `Selmer/TateTwistSteps.lean` | Cocycles in a Tate twist cost only local loss and odd classes. |
| `Patching/OnePrime.lean` | Transfer to finite `GL_n` of a line-stabilizer character factors through determinant. |
| `Patching/OnePrimeTie.lean` | Tie at each new prime; top coefficient of Ribet's element clears projection denominator. |
| `Lift/ExponentLattices.lean`, `ExponentTheorems.lean`, `LongGap.lean`, `HodgeExpansion.lean`, `CupProductBound.lean`, `CokernelKillers.lean`, `FewLowJumps.lean`, `SparseThickLetters.lean` | Kisin/Breuil–Kisin module exponent bounds, crystalline classes, cup products, cokernel bounds. |

**Technique**: *automorphic Galois representations + Taylor–Wiles/Ribet + p-adic Hodge theory*.
The twists required by Theorem C are not analytic choices; they are constructed by Galois
deformation and Selmer group bounds, using the theta lifts' Galois representations.

## 15. `Endgame/` — A, B, C and the analytic finish

| File | Role |
|---|---|
| `Endgame/ShortAndEnough.lean` | Theorem A (`Data.short_forms`), Theorem B (`Data.enough_forms`), `heightPerRow_le`, `remainder_eq`, `abs_mainHeight_add_remainder_le`. |
| `Endgame/LongForms.lean` | Theorem C (`Data.integral_forms_long`), `heightLe_volume_ratio_sq`, `heightLe_volume_rows`, `exists_family_covolumeSq_le`. |
| `Endgame/PrimeError.lean` | Weighted non-split prime sums; their Mellin transform has poles at zeros of L-functions. |
| `Endgame/OneSidedCriterion.lean` | `entireL_ne_zero_of_primeError_le` (Landau), `IsPolar.exists_window_sub_mul_le` (window lemma). |
| `Main.lean` | `star_inequality`, `eventually_primeError_le_rpow`, `New.grh`, `New.zeros_on_line`, `New.zeta_zeros_on_line`. |

## 16. The proof of Theorem A, concretely

`Data.short_forms` produces `q>0` and `B = q • projectedPoincare`. The rational `q` is chosen
by `exists_rat_log_eq_and_padic_norm_eq`: for the finite set of non-split primes plus `N`, and
integer exponents `⌊allowedLoss − gain⌋`, there is a rational `q` with prescribed `ℓ`-adic
absolute values at those primes. This "divides out the gains, less the allowed losses."

Then:
- `D.span_short_ramifiedColumns` gives a spanning set `S` of integral ramified columns.
- `normSqAt_goodProjTranslate_le` bounds the norm at every `σ`.
- `weylNormSq_Bmu_le` converts the Poincaré series norm bound into the exponent
  `h_main − m·rem + log b·budget`.
- `exists_indexDvd_Bmu_divisible` gives the index bound `#t·dim(Column)·budget`.

The index statement `Data.IndexLe` is a *local* condition: for every prime `ℓ` and place `ι`,
there is a matrix `u` with `|det u| ≥ exp(−e_ℓ)` making the lift integral, with
`∑_{ℓ∈U} e_ℓ ≤ δ`.

## 17. The proof of Theorem B, concretely

`Data.ramifiedColumns_fill_rows` is an `IsSpread` statement. For every subspace `F` of rows, some
translate `s ∈ G` of the projected Poincaré series has

```
dim (|G| e₀ s 𝒫 cE)⁻¹ F  ≤  ((1 + φ)/2 + b⁻²) · dim(Column),   φ = dim F / dim(rows).
```

Iterating this spanning statement yields `exists_few_translates`: a set `t` of size
`≤ 5·dim(rows)·log(1+b²)` whose images span `≥ (1−4/b²)·dim(rows)`.

The engine is `Filling/Moments` + `Filling/GlobalSieve`: unfold the Petersson norm of the
Poincaré series, apply Poisson summation at each pivot, and show the complement of the span
would force too small a second moment.

## 18. The proof of Theorem C, concretely

Let `y` be `n ≥ (1−4/b²)D` independent rows with index `≤δ` and `covolumeSq ≤ e^V` at all `σ`.

1. `heightLe_volume_rows`: the ratios `𝔷(θ_ι)/𝔷(1)` have height `≤ V + 2δ + D·b`.
   Uses `crude_rows` to complete `y` to a basis and `one_determinant` to bound the determinant
   of the change of basis.
2. `heightLe_volume_ratio_sq`: the inverse ratios `𝔷(1)²/𝔷(θ_ι)²` have height
   `≤ 2D(2fa log⁴ b − h_main)`.
   Uses `volume_iota_eq_prod_liftVolume` and `heightLe_liftVolume_ratio` for each of the `m`
   lifts; the constants have height `2·logb·budget`.
3. Heights add; the product of the two ratios is `1`; `HeightLe.nonneg` gives
   `0 ≤ 2(V+2δ+D·b) + 2D(2fa log⁴ b − h_main)`.
4. Rearrange:
   `D(h_main − 3fa log⁴ b) ≤ V + 2δ` (using `D·b ≤ D·logb·budget`).

The "3" is the accumulated error per dimension: one `fa log⁴ b` from the volume ratio, one
from the constant, one from the index.

## 19. How the pieces fit into ★

```
A: small integral columns + index bound
B: few translates almost span rows
        │
        └─ exists_family_covolumeSq_le:
             n ≥ (1−4/b²)D independent rows,
             index δ ≤ 5D log(1+b²)·budget,
             covolumeSq ≤ exp(n(h_main − m·rem + fa log⁴ b))
                        │
C: D(h_main − 3fa log⁴ b) ≤ V + 2δ
                        │
                        └─ star_inequality:
                             m·rem ≤ logb²·budget
```

## 20. Recall cues for `src/New`

- `Data` = letters; `Curve` = CM theta jets; `Columns` = definite forms; `Rows` = indefinite
  forms; `Seesaw` = exact identity; `Filling` = B; `Exchange` = C's geometry; `Heights` = C's
  bookkeeping; `Selmer` = C's twists; `Trace` = good forms; `TwistedHecke` = index; `RealPlace`/
  `DiscreteSeries` = archimedean integrals; `SiegelWeil` = vanishing; `Endgame` = finish.
- If lost, ask: *definite or indefinite? exact identity or inequality? archimedean or `ℓ`-adic?*
  The directory name usually answers it.
