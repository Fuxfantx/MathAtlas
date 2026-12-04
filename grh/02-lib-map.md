# GRH-compact — map of `src/Lib`

`src/Lib` is 573 files of background mathematics that Mathlib lacks, written in the exact form
`src/New` needs. It imports nothing from `src/New`. This note is a **recognition map**: for each
area, what it contains, which representative theorems to remember, and why the GRH argument
needs it. Paths are relative to `grh-compact/src/Lib/`.

> Reading rule: `Lib` is not a general textbook. Each file is shaped by a downstream use. Ask
> "which `New` theorem consumes this?" — the module docstring usually says.

## Area summary

| Area | Files | Core mathematical content | Used by |
|---|---:|---|---|
| `Adelic` | 56 | adeles/ideles, Haar measure, self-duality, Poisson, reduction theory, Minkowski, quotient measures, cusp forms, unitary groups, Witt, Hecke | everything automorphic |
| `Analytic` | 5 | Landau's lemma, Pólya–Vinogradov, quadratic-twist zero-free regions, Mellin theta, auxiliary primes | `Endgame` |
| `CM` | 11 | complex multiplication, formal groups, Kronecker limit, local heights, CM main theorem, σ-functions | `Curve`, `Data` |
| `ClassField` | 55 | local/global CFT, Artin reciprocity, Chebotarev, Galois cohomology, Hecke characters, Hecke L, Grunwald, Greenberg–Wiles | `Data`, `Selmer`, `GaloisRep` |
| `Cohomology` | 45 | étale cohomology, proper/smooth base change, Hodge theory, Künneth, point classes, projective line | `Shimura`, `Selmer` |
| `Cyclotomic` | 5 | Kolyvagin, odd Sha, Stickelberger, Voronoi | `Selmer` |
| `DiscreteSeries` | 50 | `(𝔤,K)`-modules, Bessel functions, Bruhat, characters, cusp kernels, Flensted–Jensen, holomorphic discrete series, rigidity, theta | `RealPlace`, `Filling` |
| `GLn` | 16 | branching, dual weights, Schur modules | `Columns`, `Trace` |
| `GaloisRep` | 32 | base change, even-rank theta lifts, Hilbert 90, Hodge–Tate, local–global, attached representations, pseudocharacters, weight congruences | `Selmer` |
| `General` | 82 | algebra, analysis, combinatorics, geometry, groups, linear algebra, measure, number theory | glue |
| `LocalGL` | 23 | `p`-adic `GL_n`, Green's functions, trace formula, Taylor–Wiles, Tadic | `Trace`, `Selmer` |
| `PadicComparison` | 24 | comparisons of `p`-adic cohomology theories, crystalline, descent, duality, Hodge–Tate, primitive comparison | `Cohomology`, `Selmer` |
| `PadicHodge` | 37 | Bloch–Kato, characters, comparison, crystalline, Herr, limits, period rings, Tate–Sen, Wach/Kisin | `Lift`, `Selmer` |
| `Shimura` | 52 | abelian schemes, theta moduli, uniformization, Hecke towers, integral models, trace formula | `Curve`, `Data` |
| `SiegelWeil` | 13 | Siegel–Weil formula, mass, Rallis inner product, singular forms, strong approximation | `Rows`, `Seesaw` |
| `Weil` | 67 | Weil representation, Fock model, theta kernels, seesaw, Gauss sums, periods | `Seesaw`, `Exchange`, `Rows` |

## `Adelic/` — the ambient language

Files: 56. Subareas: `Adeles`, `Cartan`, `CuspForms`, `Hecke`, `Landherr`, `Poincare`,
`QuotientMeasure`, `Reduction`, `Transference`, `Unitary`, `Witt`.

**What it contains**
- Adeles of a number field: base change, discreteness, compact quotient, modulus
  (`Adeles/IdeleHilbert90.lean`).
- Self-duality and Poisson summation; rational scalars/matrices are their own annihilators in
  the adeles (`Adeles/AdeleSelfDual.lean`).
- Haar measure, modulus of ideles/matrices (`Adeles/AdelicModulus.lean`,
  `General/Measure/HaarModulus.lean`).
- Reduction theory: Mahler–Godement compactness, finite covolume, adelic Minkowski first and
  second theorems (`Reduction/MinkowskiSecond.lean`).
- Quotient measure and unfolding, covering-radius/transference (`QuotientMeasure/Unimodular.lean`,
  `Transference/MassBasic.lean`).
- Cusp forms: rapid decay, finite dimension, Poincaré series, Petersson product
  (`CuspForms/Petersson.lean`).
- Unitary groups: adelic points, levels, framed hermitian spaces, lattices, masses
  (`Unitary/SpaceDefs.lean`).
- Hecke operators and class means (`Hecke/ClassMean.lean`), Witt theory (`Witt/**`),
  Landherr's theorem (`Landherr/**`).

**Why GRH needs it**: automorphic forms, levels, quotients, covolumes and integration are all
adelic. The proof never works with classical modular forms on a fixed upper half-plane; it works
with adelic quotients and adelic measures.

**Recall cue**: *adeles = restricted product; ideles = units; Haar measure normalized so the
field has covolume 1; reduction theory turns compactness into finite covolume.*

## `Analytic/` — the classical analytic input

Files: 5.

- `Landau/PolarLandau.lean` — **Landau's lemma** for Dirichlet integrals of one sign, allowing
  real simple poles of non-negative residue. This is the exact conversion from a one-sided prime
  bound to a zero-free half-plane.
- `PolyaVinogradov/PolyaVinogradov.lean` — Pólya–Vinogradov inequality for character sums.
- `QuadraticTwist/ZeroFreeTwist.lean` — zero-free region for quadratic twists; used to rule out
  a real zero in the one-sided criterion.
- `DirichletTheta/MellinTheta.lean` — Mellin transform of theta series.
- `Primes/AuxiliaryPrimes.lean` — auxiliary primes.

**Why GRH needs it**: the endgame is classical analytic number theory. The hard geometric work
produces `primeError`; this area converts it into a zero-free region.

**Recall cue**: *Landau lemma: a one-sign Dirichlet integral bounded by `x^β` has no pole right
of β.*

## `CM/` — complex multiplication

Files: 11. Subareas: `FormalGroup`, `Genus`, `KroneckerLimit`, `LocalHeight`, `MainTheorem`,
`Reciprocity`, `Sigma`.

- `FormalGroup/FormalHeight.lean` — formal groups, heights, CM main theorem (soft form).
- `Genus/QuadraticZeta.lean` — genus theory, quadratic zeta functions.
- `KroneckerLimit/LogTheta.lean` — Kronecker limit formula, log theta.
- `LocalHeight/IntegralParameter.lean`, `EulerAdditionFormula.lean`, `IsogenyIntegrality.lean` —
  local heights, integral parameters, isogeny integrality.
- `MainTheorem/ConjugateCurve.lean` — conjugate CM curve, conjugation of isogenies, theta
  function and torsion translates.
- `Reciprocity/SemilinearWeilLaw.lean` — semilinear Weil law.
- `Sigma/SigmaFunction.lean`, `PadicSeriesDefs.lean`, `CurveTheta.lean` — σ-functions, p-adic
  series, curve theta.

**Why GRH needs it**: the base curve is a CM elliptic curve; theta products, torsion translates
and their jets are the integral models that feed `New/Curve`.

**Recall cue**: *CM = explicit class field theory for imaginary quadratic fields, encoded by
the j-invariant, torsion points, and σ-functions.*

## `ClassField/` — local and global class field theory

Files: 55. Subareas: `Chebotarev`, `GaloisCohomology`, `Global`, `GreenbergWiles`, `Grunwald`,
`HeckeCharacter`, `HeckeL`, `Local`, `LocalDuality`, `Places`.

- `Global/ArtinReciprocity.lean` — Artin reciprocity on principal finite ideles via cyclotomic
  characters; sign law.
- `Global/AlbertBrauerHasseNoether.lean`, `Global/NormTheorems.lean`, `Global/Avatars.lean`,
  `Global/CMNorms.lean` — Brauer–Hasse–Noether, norm theorems, avatars, CM norms.
- `Chebotarev/FrobeniusFilter.lean` — Chebotarev existence form: Frobenius elements at degree-one
  primes are dense in the absolute Galois group.
- `GaloisCohomology/**` — continuous cocycles, cup products, cyclic class/norm, discrete units,
  Sylow reduction, tame cocycles.
- `HeckeCharacter/**` — algebraic Hecke characters, character of determinant, conjugates,
  levels, local characters, splitting characters.
- `HeckeL/**` — Euler product, continuation to `s=1`, idelic theta sums, `L`-functions of
  algebraic characters.
- `Grunwald/Grunwald.lean` — Grunwald–Wang.
- `GreenbergWiles/**` — Selmer basics, membership, relations, equivariant units, projective
  count, split prime reciprocity, Greenberg–Wiles bound.
- `Places/**` — local fields, Frobenius, decomposition, ramification, tame inertia, profinite
  Galois, Selmer definitions.

**Why GRH needs it**: to attach Galois representations to automorphic forms, to choose primes
with prescribed Frobenius, to construct characters/twists, and to run Selmer/Ribet arguments.

**Recall cue**: *CFT = abelian extensions ↔ norm subgroups; Artin map; Chebotarev says
Frobenius elements are dense.*

## `Cohomology/` — étale and Hodge cohomology

Files: 45. Subareas: `Duality`, `Etale`, `Hodge`, `Kunneth`, `PointClass`, `ProjectiveLine`,
`ProperBaseChange`, `SmoothBaseChange`, `WoodsHole`.

- `Etale/Defs.lean` — cohomology as `Ext` of presheaves; equivalences, dense subfunctors,
  comparisons, fibre powers, additivity.
- `Etale/ProperFunctors.lean`, `Etale/GluingWithSupports.lean`, `Etale/RelativeChains.lean` —
  proper functors, gluing with supports, relative chains.
- `ProperBaseChange/ProperBaseChange.lean` — proper base change over an absolutely integrally
  closed valuation ring, `F_ℓ` coefficients.
- `SmoothBaseChange/SmoothBaseChange.lean` — smooth base change.
- `Hodge/**` — cup product, depth vanishing, diagonal class, fixed-point formula, Grothendieck
  symbol, Hodge site, Künneth, point class, witness cocycles.
- `Kunneth/LerayHirschBasis.lean` — Leray–Hirsch.
- `PointClass/**` — Galois representations, homogeneous coordinates, line/projective point
  classes, locus equations.
- `ProjectiveLine/**` — line Chern class, normalization pullback, perfect line.
- `WoodsHole/IsolatedCoincidences.lean` — Woods Hole fixed-point argument.

**Why GRH needs it**: Shimura varieties and Galois representations require étale cohomology;
the proof uses cycle class maps, point classes and base change to move between models.

**Recall cue**: *étale cohomology = sheaf cohomology for the étale site; proper base change
lets you compute on the special fibre.*

## `Cyclotomic/` — Euler systems

Files: 5. Subareas: `Kolyvagin`, `OddSha`, `Stickelberger`, `Voronoi`.

- `Kolyvagin/ComponentBound.lean` — Kolyvagin–Rubin bound for odd twisted components;
  Stickelberger annihilation; derivative classes of the Euler system of Gauss sums.
- `Kolyvagin/Components.lean` — components.
- `OddSha/OddShaBound.lean` — bound on odd part of Sha.
- `Stickelberger/GaussSums.lean` — Gauss sums and Stickelberger.
- `Voronoi/StickelbergerInteger.lean` — Voronoi/Stickelberger integrality.

**Why GRH needs it**: Selmer group bounds and Ribet's method use Euler systems/Gauss sums.

**Recall cue**: *Euler system = compatible family of cohomology classes; Kolyvagin uses
derivative classes to bound Selmer groups.*

## `DiscreteSeries/` — real representation theory

Files: 50. Subareas: `Bessel`, `Bruhat`, `Character`, `CuspKernel`, `FlenstedJensen`,
`Holomorphic`, `Rigidity`, `Theta`.

- `Bessel/**` — Bessel functions, norms, unipotent coordinates, real measures.
- `Bruhat/**` — big cell, complex floor measure, complex place, Eichler maps, floor groups.
- `Character/**` — formal degree, K-type multiplicity, Laurent alternants, sector bounds, Weyl
  trace.
- `CuspKernel/**` — Bessel–Schur bounds, bump convolution, circle mean, Schur orthogonality.
- `FlenstedJensen/**` — Casimir on ψ, invariance, K-type projection, ψ basic/decay/smooth,
  representation definitions, right derivatives, tail bounds.
- `Holomorphic/**` — holomorphic chamber/extension/minor, equivariance, near maximum.
- `Rigidity/**` — analytic vectors, Casimir bounds/growth, highest vectors, kernel fixes.
- `Theta/**` — Fischer decomposition, Howe argument, joint harmonics, local theta
  correspondence, oscillator definitions.

**Why GRH needs it**: the archimedean components of the automorphic forms are discrete series;
their Bessel functions and matrix coefficients are integrated in the Poincaré series and the
filling theorem.

**Recall cue**: *discrete series = square-integrable irreducible unitary reps; realized
holomorphically; Bessel functions are their matrix coefficients.*

## `GLn/` — branching and Schur modules

Files: 16. Subareas: `Branching`, `Dual`, `SchurModule`.

- `Branching/Branching.lean`, `BranchingVector.lean` — branching laws.
- `Dual/DualWeights.lean`, `ClassSum.lean`, `MixedCartan.lean` — dual weights, class sums,
  mixed Cartan.
- `SchurModule/**` — bordering, Gram, hook, interlacing, minor basis, nabla, rational
  representation, Schur continuous/matrix/orthogonality, weight representation.

**Why GRH needs it**: the columns/rows are built from tensor powers and Schur functors; the
Hecke operators act on spaces of algebraic forms with prescribed highest weights.

**Recall cue**: *Schur–Weyl duality: polynomial representations of `GL_n` ↔ representations of
`S_d`; branching `GL_n ↓ GL_{n−1}` is interleaving.*

## `GaloisRep/` — automorphic Galois representations

Files: 32. Subareas: `BaseChange`, `Division`, `EvenRank`, `Hilbert90`, `HodgeTateCocharacter`,
`LocalGlobal`, `Main`, `Pseudocharacter`, `WeightCongruence`.

- `BaseChange/**` — base change of eigencharacters, labels, levels, places, weights; orbit class
  sums; parahoric columns; twisted trace sums; unitary roots; Weil data extension.
- `Division/MultiplicityFreeSum.lean` — multiplicity-free sum.
- `EvenRank/ThetaLift.lean` — even-rank theta lift.
- `Hilbert90/**` — tame descent, unitary Hilbert 90.
- `Main/AttachedDefs.lean`, `AttachedDeterminant.lean`, `AvatarCompatibility.lean`,
  `SeedRepresentation.lean`, `SphericalAllRanks.lean`, `SplitPlaceCount.lean` — Galois
  representations attached to forms on definite unitary groups, any rank, compatible at
  spherical places.
- `Pseudocharacter/**` — semisimple representations, fibre sums.
- `WeightCongruence/WeightCongruence.lean` — weight congruences.

**Why GRH needs it**: the twists in Theorem C are Galois-theoretic; the proof needs Galois
representations attached to the theta lifts, with local-global compatibility and congruences.

**Recall cue**: *automorphic Galois representation = `ℓ`-adic rep whose Frobenius traces are
Hecke eigenvalues; constructed by base change/theta lift.*

## `General/` — glue

Files: 82. Subareas: `Algebra`, `Analysis`, `Combinatorics`, `Geometry`, `Groups`,
`LinearAlgebra`, `Measure`, `NumberTheory`.

Representative contents:
- `Algebra/MultivariateHensel.lean`, `SuccessiveApprox.lean`, `TensorCohomology.lean`,
  `ZerosCostDegree.lean` (combinatorial Nullstellensatz), `FittingDuality.lean`.
- `Analysis/FundamentalDomain.lean`, `HolomorphicIntegral.lean`, `OstrowskiTaussky.lean`,
  `ZpowSum.lean`.
- `Geometry/ChartedSchemes.lean`, `EtaleCharts.lean`, `ProperSchemes.lean`,
  `ProjectiveSpace.lean`, `Lefschetz.lean`.
- `Groups/ArtinDefs.lean`, `CentralConvolution.lean`, `IrreducibleCharacters.lean`,
  `VirtualCharacters.lean`.
- `LinearAlgebra/**` — Haar uniqueness, Hua integral, smooth matrices, valued matrices,
  block determinants, common eigenvectors.
- `Measure/HaarModulus.lean`, `Place.lean`, `SubgroupIntegral.lean`.
- `NumberTheory/ClassNumberBound.lean`.

**Why GRH needs it**: this is the glue layer: Hensel, scheme theory, Haar measure, character
theory, class number bounds, matrix analysis.

**Recall cue**: if a lemma is used in three unrelated `New` files and is "obvious", it is
probably in `General`.

## `LocalGL/` — p-adic general linear group

Files: 23. Subareas: `Green`, `Tadic`, `TaylorWiles`, `TraceFormula`, plus chain lemma.

- `Green/CuspidalFunction.lean`, `CuspidalInnerProduct.lean` — Green's functions, cuspidal
  inner products.
- `Tadic/ChainLemma.lean` — Tadic's chain lemma.
- `TaylorWiles/AuxPlaceOperators.lean` — auxiliary place operators.
- `TraceFormula/TraceComparison.lean` — comparison of simple trace formulas for unitary groups
  differing at real places; equal Hecke traces; Selberg principle.

**Why GRH needs it**: local harmonic analysis on `p`-adic `GL_n`, needed for the trace formula
and for local-global compatibility of Galois representations.

**Recall cue**: *Green's functions are matrix coefficients of discrete series; the trace
formula compares elliptic contributions.*

## `PadicComparison/` — comparing p-adic theories

Files: 24. Subareas: `Completion`, `Crystalline`, `CrystallineFrobenius`, `Descent`, `Duality`,
`HodgeTate`, `Primitive`, `ToricTower`.

- `Crystalline/CrystallineEtale.lean`, `CrystallineClasses.lean`, `PeriodLifting.lean` —
  crystalline–étale comparison, period lifting.
- `Descent/**` — almost acyclic, reduction mod `p`, test cover, `v`-descent.
- `Duality/**` — integration over a line, moving kernel.
- `HodgeTate/**` — Galois twist/weight, Hodge–Tate map/pairs/vectors, generic fibre tests.
- `Primitive/**` — primitive comparison, primitive periods, tilted theory.
- `ToricTower/CrystallineLines.lean` — crystalline lines.

**Why GRH needs it**: local comparisons feed the `p`-adic Hodge theory used in Selmer/Ribet.

**Recall cue**: *comparison theorems identify étale, de Rham, crystalline, Hodge–Tate
realizations of the same motive.*

## `PadicHodge/` — period rings and Kisin modules

Files: 37. Subareas: `BlochKato`, `Characters`, `Comparison`, `Crystalline`, `Herr`, `Limit`,
`PeriodRings`, `TateSen`, `WachGamma`, `WachKisin`.

- `PeriodRings/BdR.lean` — Fontaine's period rings, `B_dR`, fundamental exact sequence, period
  `t` with `φt=pt`, `gt=χ(g)t`.
- `PeriodRings/Ainf.lean`, `AmaxStructure.lean`, `BdRPlus.lean`, `CpIntegers.lean` —
  `A_inf`, `A_max`, `B_dR^+`, `O_Cp`.
- `WachKisin/PeriodMatrixFrame.lean` — Kisin lattice (Breuil–Kisin module) of a crystalline
  lattice.
- `WachKisin/FrameTheorem.lean`, `KummerChart.lean`, `CrystallinePeriodMatrix.lean` — frame
  theorem, Kummer chart, crystalline period matrix.
- `Crystalline/Defs.lean`, `Jumps.lean`, `HodgeTateFrame.lean`, `GoodCriterion.lean` —
  crystalline representations, jumps, Hodge–Tate frame.
- `BlochKato/BlochKato.lean` — Bloch–Kato Selmer conditions.
- `TateSen/**` — de Rham filtration, near-one, Tate–Sen.
- `Herr/GaloisLattices.lean` — Herr complexes, Galois lattices.

**Why GRH needs it**: the Selmer/Ribet argument needs local conditions at `ℓ` (crystalline),
Kisin modules, and period matrices.

**Recall cue**: *`B_dR` is a field with a filtration and a Galois action; `t` is the period of
the cyclotomic character; Kisin modules classify crystalline lattices.*

## `Shimura/` — Shimura varieties and PEL moduli

Files: 52. Subareas: `AbelianScheme`, `ComplexTheta`, `CongruenceRelation`, `Deformation`,
`Eigenspace`, `Extension`, `GoodReduction`, `HeckeTower`, `IntegralModel`, `ThetaGroup`,
`ThetaModuli`, `ThetaNormality`, `TraceFormula`, `Transfer`, `Uniformisation`.

- `AbelianScheme/**` — kernel ring, specialization, tangent coordinates, theta family.
- `ComplexTheta/**` — canonical multiplier, period vanishing, theta dimension.
- `Deformation/**` — Drinfeld lifting, tangent bound.
- `GoodReduction/**` — arc reduction, Gauss unfolding, Hermitian action, peak contraction,
  theta orthogonality.
- `IntegralModel/**` — group base change, model existence, neat level, universal points.
- `ThetaModuli/**` — cut-out ideals, family from points, flat closure, theta torus, universal
  family.
- `Uniformisation/**` — Appell–Humbert, ball model, frames, holomorphic family, Lie exponential,
  lifted isogenies, moduli point, period lattice, Riemann form, theta coordinates,
  uniformisation exists.
- `TraceFormula/**` — definite trace, marked equality, trace formula.
- `Transfer/**` — marked pairs, PEL data existence.

**Why GRH needs it**: the theta lifts are realized on Shimura varieties/PEL moduli; integral
models and good reduction give the `p`-adic integrality used in the height bounds.

**Recall cue**: *PEL Shimura variety = moduli of abelian varieties with polarization, endomorphisms
and level structure; CM points and theta functions give explicit models.*

## `SiegelWeil/` — Siegel–Weil and Rallis

Files: 13. Subareas: `Formula`, `Mass`, `OneVector`, `RallisInner`, `SingularForms`,
`StrongApproximation`, `Tower`.

- `Formula/SiegelWeilFormula.lean` — Siegel–Weil formula in the convergent range; Eisenstein
  series as a sum over Lagrangians; one Hecke operator at a split place.
- `Formula/SiegelSets.lean`, `ZeroTermHeight.lean` — Siegel sets, zero-term height.
- `Mass/MassRatio.lean`, `TorusMajorant.lean` — mass formula, torus majorant.
- `RallisInner/SharpData.lean` — Rallis inner product formula.
- `SingularForms/**` — adapted homomorphisms, singular forms.
- `StrongApproximation/EqualRankConstant.lean` — strong approximation.
- `Tower/**` — constant term, large-side constant term, line Gauss sum.

**Why GRH needs it**: theta lifts and their inner products; the Siegel–Weil formula identifies
theta lifts with Eisenstein series in the convergent range, and Rallis computes inner products.

**Recall cue**: *Siegel–Weil: theta integral = Eisenstein series when convergent; Rallis: inner
product of theta lifts = local doubling zeta integrals.*

## `Weil/` — the Weil representation and theta kernels

Files: 67. Subareas: `CompactLift`, `Construction`, `DualPair`, `Fock`, `GaussSum`, `Lift`,
`MixedModel`, `Periods`, `Unramified`.

- `Construction/Model.lean` — adelic Weil representation, `L¹` (Feichtinger) space of vacuum
  coefficients, Heisenberg representation, reproducing formula, Schur's lemma.
- `Construction/AdelicHeisenberg.lean`, `FiniteHeisenberg.lean`, `FiniteVacuum.lean`,
  `FockThetaFunctions.lean`, `GaussSumSign.lean` — finite/adelic Heisenberg models, Fock theta
  functions, Gauss sum sign.
- `DualPair/**` — kernel decay, Kronecker, lift, pair splitting, theta integral laws,
  two-line terms.
- `Fock/**` — entire theta, Fock action/tensor/vacuum, mixed Fock model, oscillator pair,
  reproducing formula.
- `GaussSum/**` — local hom unit, shear invariance.
- `Lift/**` — arrow, edge, staircase.
- `MixedModel/**` — adapted splitting, adelic sum, equivariant coefficients, hyperbolic space,
  mixed model integrable, names, rapid sections, zero term law.
- `Periods/**` — Bessel integral, degree/unipotent, finite Bessel group, unfolding step.
- `CompactLift/**` — branching period, Rallis formula.
- `Unramified/**` — Hecke GL, Hecke transfer, spherical Hecke, uniformizer scalar.

**Why GRH needs it**: this is the machinery of theta correspondence. The seesaw identity,
exchange theorem, and the entire lift construction are built here.

**Recall cue**: *Weil representation = oscillator representation of the metaplectic group;
theta kernel = sum of matrix coefficients; theta lift = integrate a form against the kernel.*

## What to memorize first

If time is short, memorize these ten anchors:

1. `Adelic/Reduction/MinkowskiSecond` — adelic Minkowski.
2. `Adelic/QuotientMeasure/Unimodular` — quotient measure/unfolding.
3. `ClassField/Global/ArtinReciprocity` — Artin reciprocity.
4. `ClassField/Chebotarev/FrobeniusFilter` — Chebotarev.
5. `Weil/Construction/Model` — Weil representation.
6. `SiegelWeil/Formula/SiegelWeilFormula` — Siegel–Weil.
7. `DiscreteSeries/Theta/LocalThetaCorrespondence` — local theta.
8. `GaloisRep/Main/SphericalAllRanks` — automorphic Galois reps.
9. `PadicHodge/PeriodRings/BdR` — `B_dR`.
10. `Analytic/Landau/PolarLandau` — Landau's lemma.

## Open expansion targets

- Exact theorem names/statements for `Lib/Weil/DualPair`, `Lib/Shimura/TraceFormula`,
  `Lib/ClassField/GreenbergWiles`.
- The dependency chain from `Lib` to `New` for each of A/B/C.
- Which `Lib` results are genuinely used vs. background completeness (grep imports in `New`).
