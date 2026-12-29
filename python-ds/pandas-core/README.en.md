# pandas-core (`pandas_core`) — pandas + dplyr scalar kernels in Blood

[Español](README.es.md)

## Honest scope

This is **not** a DataFrame library and does not reimplement the pandas or
dplyr APIs. Blood 0.0.26, as used by this house, gives us pure `u64`/`bool`
functions; no string, array, column or DataFrame type is assumed or invented
here. What this package provides is the scalar arithmetic that sits under
common pandas/dplyr operations, over counts and sums the caller has already
aggregated: shape cells, missing-value share, present count, head/tail/slice
lengths, duplicate and distinct counts, mean, average group size, rolling
window count, quantile position, inner-join upper bound, filter retention,
cumulative share and rank percentile. Per-mille and milli results are
truncated integers (1000 = 100% or 1.000). Out-of-domain inputs return the
house sentinel `0` (except `shape_cells` and the per-mille helpers, which
clamp their operands and may be inexact outside the domain, as documented
per function), and that `0` can coincide with a legitimate zero; each
function's safe domain is stated in `lib.blood` comments and below.

## Mapping to pandas / dplyr concepts

| Kernel | pandas concept | dplyr concept |
|---|---|---|
| `shape_cells` | `DataFrame.shape` cells | `dim()` cells |
| `missing_per_mille`, `present_count` | `isna().mean()`, `count()` | `sum(is.na())`, present rows only |
| `head_len`, `tail_len`, `slice_len` | `head()`, `tail()`, `iloc` slice | `slice_head()`, `slice_tail()`, `slice()` |
| `duplicate_count`, `distinct_per_mille` | `duplicated().sum()`, `nunique()` | `distinct()`, `n_distinct()` |
| `mean_milli` | `mean()` scaled by 1000 | `summarise(mean())` scaled |
| `group_average_size_milli` | `groupby().size().mean()` scaled | `group_by()` + `count()` scaled |
| `rolling_window_count` | `rolling(window)` full windows | — |
| `quantile_position_index` | `quantile()` position in sorted series | `quantile()` position |
| `join_inner_upper_bound` | `merge(how="inner")` cartesian bound | `inner_join()` cartesian bound |
| `filter_keep_per_mille` | boolean-mask retention | `filter()` retention |
| `cumulative_share_per_mille` | `cumsum()` share of total | `cumsum()` share |
| `rank_percentile_per_mille` | `rank(pct=True)` scaled | — (not `percent_rank()`, which is (rank-1)/(n-1)) |

## Example

```blood
pandas_core.missing_per_mille(25, 200)  // 125
pandas_core.mean_milli(100, 4)          // 25000
```

## Safe domains

Counts up to 1,000,000,000; sums up to 1,000,000,000,000; join sides up to
1,000,000 each; missing/distinct per-mille totals up to
1,000,000,000,000,000, while filter/cumulative/rank per-mille totals are
capped at 1,000,000,000. Everything is unsigned: negative `head`/`tail`/`iloc`
indices and means over negative data are out of scope. No division by
zero and no `u64` overflow inside those domains; outside them the sentinel
or clamping behaviour documented per function applies.

## Licenses

Conceptual origin: pandas (BSD 3-Clause, verified at the official source
https://pandas.pydata.org/docs/getting_started/overview.html) and dplyr
(MIT, verified at the official source https://dplyr.tidyverse.org/LICENSE.html).
No pandas or dplyr code was copied; this is original code. This package's
own license is MIT.

## Build status

The `blood` binary is not installed in this environment (`command -v blood`
empty, checked 2026-12-29), so compilation and Blood test execution are
[por verificar] where a Blood 0.0.26 toolchain exists. What was executed is
the Python mirror `../../pruebas-espejo.py`, which parses `lib.blood` and
re-evaluates every assert with checked `u64` arithmetic.
