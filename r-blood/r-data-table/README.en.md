# r-data-table — educational subset of R's data.table idiom in Blood

## Purpose

A small house reimplementation, in pure Blood with no dependencies
(`caps: []`), of R's `data.table` idiom over vectors and groups:
group aggregates, filtering, ordering, running sums by group,
shifting, differences, rolling means, shares of total, ranks,
aggregated left join and sum pivoting. A table here is two
parallel vectors, text keys and numeric values, one entry per
row. It is not R or data.table and does not replace them: it is a
verifiable educational subset.

## Functions

20 public functions in the `r_data_table` namespace:
`dt_unique_keys`, `dt_group_count`, `dt_group_sum`,
`dt_group_mean`, `dt_group_min`, `dt_group_max`, `dt_group_sd`,
`dt_group_median`, `dt_filter_gt`, `dt_filter_key`,
`dt_order_by_value`, `dt_top_n`, `dt_cumsum_by_group`, `dt_shift`,
`dt_diff`, `dt_rolling_mean`, `dt_share_of_total`,
`dt_rank_desc`, `dt_left_join_sum`, `dt_pivot_sum`.

Conventions: groups keep order of first appearance, as data.table
`by=` does (`keyby=` would sort); group standard deviation is the
sample one (n − 1); descending ranks average ties, as R's default
does; ordering by value is stable.

## Verified example

Coffee parchment production, kilograms by lot and month: La
Esperanza Jan 120, Feb 150, Mar 130; El Mirador Jan 90, Feb 110.

```blood
let lotes: Vec<str> = ["La Esperanza", "La Esperanza", "El Mirador", "El Mirador", "La Esperanza"]
let kilos: Vec<f64> = [120.0, 150.0, 90.0, 110.0, 130.0]
let sums: Table = dt_group_sum(lotes, kilos)?
assert sums.values[0] == 400.0
assert sums.values[1] == 200.0
```

The lot-by-month pivot of the same rows gives La Esperanza
120/150/130 and El Mirador 90/110/0 across Jan/Feb/Mar, verified
in the tests.

## Use

```sh
blood check
blood test
blood lint
```

## State and honest limits

Tested with Blood 0.0.26 (pre-alpha, no compatibility before
1.0): 5 tests and 69 assertions against hand-computed values,
lint at 0. Limits: one numeric column and one key column per
table, no date or factor types, no NA — where R would put NA
this subset declares its substitute: one-row group sd 0.0,
explicit fill in `dt_shift` and `dt_left_join_sum`, and 0.0 in
absent pivot cells —, no `:=` update by reference, no keys or
binary indexes, and linear group lookup, fit for small tables.
Original house code under MIT; R (GPL) and data.table (MPL-2.0)
cited only as method and naming reference, no code copied.

Cold-verified by Muse 1 on 2026-12-30: `blood test` with Blood 0.0.26, 5 tests executed and passed, 0 failed, no corrections needed.
