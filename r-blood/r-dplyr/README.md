# r-dplyr (Blood)

Núcleos escalares bilingües de operaciones comunes de dplyr/tidyr. Alcance honesto: no es una biblioteca de tablas ni reimplementa las API de dplyr/tidyr; son 16 funciones `u64` puras (filter_keep_per_mille, mutate_ratio_per_mille, summarise_mean, group_size_mean, count_share_per_mille, slice_head_len, slice_tail_len, distinct_share_per_mille, pivot_longer_cells, pivot_wider_cells, drop_na_per_mille, replace_na_count, separate_parts, unite_parts, nest_group_mean_per_mille, unnest_rows) sobre conteos ya agregados, con dominio seguro declarado, guardas de cero y saturación/centinela documentados por función en `lib.blood`. No se inventan tipos string/array/columna.

Ejemplo: `r_dplyr.filter_keep_per_mille(73, 100) == 730`, `r_dplyr.pivot_longer_cells(100, 4) == 400`.

Licencias verificadas en fuente oficial: dplyr MIT (https://dplyr.tidyverse.org/LICENSE.html) y tidyr MIT (https://tidyr.tidyverse.org/LICENSE.html). Este código original es MIT (ver LICENSE); no se copió código de terceros.

Freno de compilación: el binario `blood` no está instalado en la máquina productora, así que nada se compiló ni los tests Blood se ejecutaron; un espejo reevalúa cada assert con aritmética u64 chequeada. La compilación queda [por verificar] donde haya toolchain Blood 0.0.26.

Nota: los dominios seguros difieren por función (primera mitad hasta 10^15 o todo u64; mitad tidyr acotada a 10^6/10^9/10^12) y se declaran por función; el centinela 0 puede coincidir con un 0 legítimo; slice_head_len y slice_tail_len coinciden para n escalar (sin prop ni n negativo).
