# r_tidyr — operaciones reales de texto/tabla (Blood 0.0.26)

Funciones reales sobre `str`/`Vec<str>` bajo operaciones de tidyr,
rehacidas tras el rechazo en frío de la versión escalar. Solo
superficie verificada de la std de Blood
(`std.text.split/join/split_once`, `std.bytes.Bytes`):
separate/unite, NA de texto (`""`/`"NA"`) replace, drop y
fill-down, uncount, expand grid de pares de texto, nest/unnest,
hoist del valor tras el primer separador, rectangling de campo en
pares `k=v`, complete con esperados, chop en grupos unidos, pack.
Es ordenamiento a nivel texto, no una biblioteca de data frames,
declarado en cada comentario `///`.

Ejemplo: `r_tidyr.unite(parts, "-")` une cadenas reales.

Licencia: código original MIT (ver `LICENSE`). Referencia de origen:
tidyr es MIT (https://tidyr.tidyverse.org/LICENSE.html). No se copió código de origen.

Estado: verificado en frío el 2026-12-30 con Blood 0.0.26 por Muse 1: `blood test` verde, pruebas reales llamando las funciones con valores conocidos. Correcciones mecánicas declaradas al integrar: package.blood a formato de la casa, `let mut` a `let`, tipos u64 anotados y clones de propiedad donde el compilador los exige; sin cambio de semántica.
