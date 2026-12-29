# sklearn-core

Educational subset of the scikit-learn core, reimplemented in pure Blood
(namespace `sklearn_core`) for the python-ds lane of `iglm/blood-paquetes`.
It is original house code: it copies no scikit-learn code (BSD-3-Clause,
cited only as a method and API-name reference) and does not claim parity
with the real library.

## Purpose

The minimal pieces for teaching the classic supervised and unsupervised
machine-learning flow on small dense matrices: fit, predict, split data,
scale, and measure.

## Functions

- `linear_regression_fit(xs, ys)` — simple linear regression by ordinary
  least squares; returns `LinearModel { coef, intercept }`.
- `linear_regression_fit_multiple(x, y)` — small multiple regression by the
  normal equations with Gaussian elimination and partial pivoting.
- `linear_predict(model, row)` — linear prediction for one row.
- `sigmoid(z)` — numerically stable logistic sigmoid.
- `logistic_regression_fit(x, y, learning_rate, iterations)` — binary
  logistic regression by full-batch gradient descent from zero weights,
  without regularization; labels must be 0 or 1.
- `logistic_predict_proba(model, row)` and `logistic_predict(model, row)` —
  probability of class 1 and predicted class at threshold 0.5.
- `kmeans(x, k, max_iterations, seed)` — Lloyd k-means with initial
  centroids taken from the seeded shuffle; returns labels, centroids,
  inertia, and iterations. Same seed, same result.
- `train_test_split(n, test_fraction, seed)` — deterministic seeded train
  and test row indices; the test count is the ceiling of the fraction times
  n. Not stratified.
- `standard_scaler_fit(x)`, `standard_scaler_transform_row(scaler, row)`,
  and `standard_scaler_transform(scaler, x)` — scaling with population
  standard deviation, the scikit-learn convention; a constant column gets
  scale 1.
- `confusion_matrix(y_true, y_pred)` — binary matrix with label 1 as the
  positive class (`true_positive`, `false_positive`, `true_negative`,
  `false_negative`).
- `accuracy_score`, `precision_score`, `recall_score`, `f1_score` — binary
  classification metrics; a zero denominator returns 0, the
  `zero_division=0` convention.
- `mean_squared_error`, `root_mean_squared_error`, `r2_score` — regression
  metrics; `r2_score` with constant `y_true` returns 1 for a perfect
  prediction and 0 otherwise.

Errors are declared with the `Error` enum: `Invalid`, `LengthMismatch`,
`TooFew`, `Singular`, and `BadLabel`.

## Verified example

```blood
let simple: LinearModel = linear_regression_fit([1.0, 2.0, 3.0, 4.0], [2.0, 4.0, 5.0, 8.0])?
assert std.f64.abs(simple.coef[0] - 1.9) < 0.000001
assert std.f64.abs(linear_predict(simple, [5.0])? - 9.5) < 0.000001
assert std.f64.abs(accuracy_score([1, 1, 0, 0], [1, 0, 0, 0])? - 0.75) < 0.000001
```

Full values live in `lib_tests.blood`: 6 tests, 58 assertions, checked
against independent computation.

## Use

```sh
blood check
blood test
blood lint
```

## State and honest limits

Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0), no
dependencies (`caps: []`). Educational subset, not a scikit-learn
replacement: small dense in-memory matrices only, no sparse input, no
pipelines, no cross-validation, no regularization, no production iterative
solvers. The normal equations square the condition number, unlike a QR or
SVD solver, so multiple regression is for a few well-scaled features.
Logistic regression requires choosing the learning rate and iteration count
and scaling features first on real data. K-means uses seeded-shuffle
initialization, not k-means++. Nothing published; Muse 1 integrates by
copying `python-ds/` to the root of `iglm/blood-paquetes`.
