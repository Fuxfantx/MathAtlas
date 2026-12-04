# Self-test 1 — after 50 catalogued results

Closed book. Answer each question in one or two sentences, then check the answer key.

## Questions

1. State the ★ inequality of `grh-compact` and say what each side means.
2. What is the seesaw identity, and why is it the heart of the GRH argument?
3. What is `HasLogBound`, and what problem does it solve in the formalization?
4. What are the five exported theorems of `grh-compact`?
5. State the symmetric and general Mahler inequalities, including equality cases.
6. What is the triangular-lattice universal-optimality result, and what certificate does its
   proof use?
7. What is the worst-case order of convex-body covering density, for lattice and translative
   covers?
8. What is the `ℓ₁` distortion scale of edit distance on strings of length at most `d`?
9. Which Lean/Mathlib versions do the two repositories use?
10. What does `docs/066.md` actually formalize, and what does it *not* formalize?
11. Name the three theorems A, B, C of `grh-compact` in one line each.
12. What is the difference between `OAI.lean` and the 188k-file library?

## Answer key

1. `D.m * D.remainder ≤ D.logB^2 * D.budget`: `m` times the weighted non-split prime error is
   bounded by `(log b)² · f a log³ b`; it is the output of A+B+C.
2. The restricted definite theta-lift chain of a ramified column `φ` equals a nonzero constant
   (independent of `φ`/twist) times the indefinite theta-lift chain of the Poincaré series of
   `φ`. It converts definite integrality/index data into the indefinite prime-weighted side.
3. A typeclass `D.HasLogBound u F l` meaning `|F| ≤ exp l` for `u=true` and `exp l ≤ F` for
   `u=false`; it replaces asymptotic bookkeeping with exponent arithmetic on the scales.
4. `riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`,
   `LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive`.
5. Symmetric: `|K||K°| ≥ 4^n/n!`, equality for Hanner polytopes. General:
   `inf_z |K||(K−z)°| ≥ (n+1)^{n+1}/(n!)^2`, equality for simplices.
6. The density-one triangular lattice minimizes energy per particle for every nonnegative
   completely monotone function of squared distance (plus Riesz/Coulomb/log consequences);
   the proof uses sharp Gaussian Fourier minorants / an atomic interpolation certificate.
7. `Θ(n log n)` for both lattice and unrestricted translative coverings (upper `Cn log n`,
   lower `cn log n` for some symmetric bodies).
8. `exp(Θ(√(log d · log log d)))`, uniformly over finite alphabets of size at least two.
9. GRH: Lean `v4.35.0`, Mathlib `56a0058…`. OAI: Lean `v4.34.1`, Mathlib `d13f23b…`.
10. It formalizes compactness of chart-field retractions indexed by weights with `∑a_iw_i=1`;
    it does **not** formalize the bounded klt complement or uniform Cartier-section theorem.
11. A: short forms — small integral projected Poincaré series span, with controlled index.
    B: enough forms — few translates span all but a `4/b²` fraction of rows.
    C: long forms — an almost-spanning small-index family has covolume lower bound
    `D(h_main − 3fa log⁴ b) ≤ V + 2δ`.
12. `OAI.lean` is an umbrella import file with 928 imports covering 24 of 30 disciplines; the
    188k files are the full library, organized into 28 library targets and built selectively.
