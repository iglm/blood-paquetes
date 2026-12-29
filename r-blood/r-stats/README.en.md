# r-stats — educational subset of R's stats package in Blood

## Purpose

A small original reimplementation, in pure Blood with no dependencies
(`caps: []`), of the core of R's `stats` package: descriptives with R
default conventions, linear and logistic models, t, chi-squared and
one-factor ANOVA tests with p-values, conceptual kernel density, the
normal distribution and deterministic seeded random draws. It is not R
and does not replace it: it is a verifiable educational subset.

## Functions

28 public functions in the `r_stats` namespace: `r_mean`, `r_median`, `r_quantile`, `r_iqr`, `r_var`, `r_sd`, `r_mad`,
`r_cov`, `r_cor_pearson`, `r_cor_spearman`, `r_lm_simple`,
`r_lm_multiple`, `r_glm_logistic`, `r_glm_predict_proba`,
`r_t_test_one`, `r_t_test_two`, `r_chisq_gof`,
`r_chisq_independence`, `r_aov_one_factor`,
`r_density_bw_silverman`, `r_density_at`, `r_dnorm`, `r_pnorm`,
`r_qnorm`, `r_runif`, `r_rnorm`, `r_ecdf_at`, `r_ks_two_sample`.

R conventions kept: sample variance and covariance (n − 1), type 7
quantiles, `mad` constant 1.4826, `lm`/`glm` coefficients intercept
first, Welch two-sample t test (R's default), chi-squared independence
without Yates correction.

## Verified example

```blood
let x: Vec<f64> = [2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]
assert r_mean(x)? == 5.0
assert r_median(x)? == 4.5
```

## Use

```sh
blood check
blood test
blood lint
```

## State and honest limits

Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0):
9 tests and 67 assertions against known R values, green. Limits:
multiple `lm` by normal equations (R uses QR; the condition number is
squared), logistic `glm` by gradient descent (R uses IRLS; needs a
learning rate and iterations, no regularization), conceptual `density`
at one point with no grid or FFT, `pnorm`/`qnorm` documented
approximations (Abramowitz–Stegun and Acklam), `runif`/`rnorm` on a
house xorshift64 stream (same distribution, different values from R for
the same seed) and `ks` statistic D only, no p-value. No `y ~ x`
formulas, no factors, no NA handling. Original house MIT code; R (GPL)
cited only as method and naming reference, no code copied.
