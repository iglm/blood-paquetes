# r-base — R in Blood (vector base)

R-style vector base package, reimplemented from scratch in
Blood 0.0.26 for Lucas Mateo Tabares Franco's full-R-by-waves
project. **License:** R is GPL; only ideas and the public API are
used here, zero copied code. Original implementation, bilingual,
and really compiling under `blood test` (6 of 6 tests green).

## Functions (30)

Over `[f64]` vectors, with 1-based indices like R where it applies:

- Sequences: `seq_len(n)` is R's `seq_len` (1..n);
  `seq_paso(from, to, by)` is `seq(from, to, by)`, descending too;
  `rep(xs, times)` repeats the whole vector.
- Order: `rev` reverses, `sort_asc` and `sort_desc` sort,
  `unique` drops duplicates keeping first-seen order.
- Positions and condition: `which_mayor(xs, threshold)` returns the
  1-based indices where `x > threshold` (like `which(x > threshold)`);
  `ifelse_mayor(xs, threshold, yes, no)` is
  `ifelse(x > threshold, yes, no)`; `any_mayor` and `all_mayor` are
  `any`/`all` over that condition.
- Cumulative: `cumsum`, `cumprod` and `diff` as in R.
- Range and pairs: `range_min` and `range_max` (both ends of
  `range`), element-wise `pmin` and `pmax`.
- Element-wise math: `round_vec(xs, digits)` with round-half-to-even
  like R, `floor_vec`, `ceil_vec`, `abs_vec`, `sqrt_vec`,
  `log_vec` (natural log) and `exp_vec`.
- Trimming and totals: `head_vec(xs, n)`, `tail_vec(xs, n)`,
  `len` (R's `length`), `sum_vec` and `prod_vec`.

Honest errors instead of silent NaN: zero or wrong-direction step,
mismatched lengths in `pmin`/`pmax`, range of an empty vector, and
out-of-domain square root or logarithm all return an error.

## Farm example

Coffee yield in kilos per plot:
`yield = [820.0, 1250.0, 960.0, 1480.0, 1105.0]`.

- `which_mayor(yield, 1000.0)` gives `[2, 4, 5]`: plots two, four
  and five clear one thousand kilos.
- `sort_desc(yield)` gives `[1480, 1250, 1105, 960, 820]`.
- `cumsum(yield)` accumulates the harvest plot by plot and ends at
  the total `5615.0`, same as `sum_vec(yield)`.
- `ifelse_mayor(yield, 1000.0, 1.0, 0.0)` flags with 1 the good
  plots to renovate first.

## Verification

`blood test` in this folder with Blood 0.0.26:
`ok listed=0 picked=6 executed=6 passed=6 failed=0 skipped=0 refused=0`.
Tests use known R values: `sort` of `[3,1,2]` is `[1,2,3]`,
`cumsum` of `[1,2,3]` is `[1,3,6]`, `unique` of `[1,1,2]` is
`[1,2]`, and round-half-to-even sends 2.5 to 2 and 3.5 to 4.
