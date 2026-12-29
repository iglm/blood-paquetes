# r-core — R in Blood (core)

R-style subset reimplemented from scratch in Blood 0.0.26.
**License:** R is GPL; only ideas and the public API are used here,
zero copied code. Original implementation.

Functions over `[f64]`: `c` documented as the literal `[1.0, 2.0]`
(plus `c3`), `seq`, `rep`, `length`, `sum`, `mean`, `sd`, `var`,
`median`, `quantile`, `summary`, `cor`, `lm`, `t_test`, and
`pnorm`/`dnorm` as documented approximations.

Example: `mean([2.0, 4.0, 6.0]) == 4.0`.

Pre-alpha honesty: produced, not compiled or tested in this
delivery; cold verification by a different Muse.
