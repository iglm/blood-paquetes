# pandas-core (`pandas_core`) — núcleos escalares de pandas + dplyr en Blood

[English](README.md)

## Alcance honesto

Esto **no** es una biblioteca de DataFrame ni reimplementa las API de pandas
o dplyr. Blood 0.0.26, tal como lo usa la casa, da funciones puras
`u64`/`bool`; aquí no se asume ni se inventa ningún tipo string, array,
columna o DataFrame. Lo que trae el paquete es la aritmética escalar que va
debajo de operaciones comunes de pandas/dplyr, sobre conteos y sumas que el
llamador ya agregó: celdas de la forma, proporción de faltantes, presentes,
longitudes de head/tail/corte, duplicados y distintos, media, tamaño medio
de grupo, ventanas rolling, posición de cuantil, cota del inner join,
retención de filtro, participación acumulada y percentil de rango. Los
resultados en tanto por mil y en milésimas son enteros truncados
(1000 = 100% o 1.000). Fuera del
dominio seguro se devuelve el centinela de la casa `0` (salvo `shape_cells`
y los tanto por mil de faltantes/distintos, que acotan sus operandos y
pueden ser inexactos fuera del dominio, como se documenta por función), y
ese `0` puede coincidir
con un cero legítimo; el dominio de cada función está en los comentarios de
`lib.blood` y abajo.

## Mapeo a conceptos de pandas / dplyr

| Núcleo | Concepto pandas | Concepto dplyr |
|---|---|---|
| `shape_cells` | celdas de `DataFrame.shape` | celdas de `dim()` |
| `missing_per_mille`, `present_count` | `isna().mean()`, `count()` | `sum(is.na())`, solo filas presentes |
| `head_len`, `tail_len`, `slice_len` | `head()`, `tail()`, corte `iloc` | `slice_head()`, `slice_tail()`, `slice()` |
| `duplicate_count`, `distinct_per_mille` | `duplicated().sum()`, `nunique()` | `distinct()`, `n_distinct()` |
| `mean_milli` | `mean()` por 1000 | `summarise(mean())` por 1000 |
| `group_average_size_milli` | `groupby().size().mean()` por 1000 | `group_by()` + `count()` por 1000 |
| `rolling_window_count` | ventanas completas de `rolling(window)` | — |
| `quantile_position_index` | posición de `quantile()` en la serie ordenada | posición de `quantile()` |
| `join_inner_upper_bound` | cota cartesiana de `merge(how="inner")` | cota cartesiana de `inner_join()` |
| `filter_keep_per_mille` | retención de máscara booleana | retención de `filter()` |
| `cumulative_share_per_mille` | participación de `cumsum()` sobre el total | participación de `cumsum()` |
| `rank_percentile_per_mille` | `rank(pct=True)` por 1000 | — (no es `percent_rank()`, que es (rank-1)/(n-1)) |

## Ejemplo

```blood
pandas_core.missing_per_mille(25, 200)  // 125
pandas_core.mean_milli(100, 4)          // 25000
```

## Dominios seguros

Conteos hasta 1.000.000.000; sumas hasta 1.000.000.000.000; lados de join
hasta 1.000.000 cada uno; totales en tanto por mil de faltantes/distintos
hasta 1.000.000.000.000.000, mientras filtro/acumulado/rango se acotan a
1.000.000.000. Todo es sin signo: índices negativos de `head`/`tail`/`iloc`
y medias sobre datos negativos quedan fuera de alcance. Sin división por cero ni desbordamiento `u64` dentro
de esos dominios; fuera aplica el centinela o acotamiento documentado por
función.

## Licencias

Origen conceptual: pandas (BSD 3-Clause, verificada en la fuente oficial
https://pandas.pydata.org/docs/getting_started/overview.html) y dplyr (MIT,
verificada en la fuente oficial https://dplyr.tidyverse.org/LICENSE.html).
No se copió código de pandas ni de dplyr; es código original. La licencia
propia de este paquete es MIT.

## Estado de compilación

El binario `blood` no está instalado en este entorno (`command -v blood`
vacío, comprobado 2026-12-29), así que la compilación y la ejecución de las
pruebas Blood quedan [por verificar] donde haya toolchain Blood 0.0.26. Lo
ejecutado es el espejo en Python `../../pruebas-espejo.py`, que parsea
`lib.blood` y reevalúa cada assert con aritmética `u64` chequeada.
