# r-dplyr (Blood)

Bilingual scalar kernels for common dplyr/tidyr operations. Honest scope: not a data-frame library and not a reimplementation of the dplyr/tidyr APIs; 16 pure `u64` functions (filter_keep_per_mille, mutate_ratio_per_mille, summarise_mean, group_size_mean, count_share_per_mille, slice_head_len, slice_tail_len, distinct_share_per_mille, pivot_longer_cells, pivot_wider_cells, drop_na_per_mille, replace_na_count, separate_parts, unite_parts, nest_group_mean_per_mille, unnest_rows) over already-aggregated counts, with declared safe domains, zero guards and saturation/sentinel behavior documented per function in `lib.blood`. No string/array/column types are invented.

Example: `r_dplyr.filter_keep_per_mille(73, 100) == 730`, `r_dplyr.pivot_longer_cells(100, 4) == 400`.

Licenses verified at official sources: dplyr MIT (https://dplyr.tidyverse.org/LICENSE.html) and tidyr MIT (https://tidyr.tidyverse.org/LICENSE.html). This original code is MIT (see LICENSE); no third-party code copied.

Compilation brake: the `blood` binary is not installed on the producer machine, so nothing was compiled and Blood tests were not executed; a mirror re-evaluates every assert with checked u64 arithmetic. Compilation is [por verificar] where a Blood 0.0.26 toolchain exists.

Note: safe domains differ per function (first half up to 10^15 or all u64; tidyr half capped at 10^6/10^9/10^12) and are declared per function; sentinel 0 can coincide with a legitimate 0; slice_head_len and slice_tail_len coincide for scalar n (no prop/negative n).
