# r-data-table — subconjunto educativo del idioma data.table de R en Blood

## Propósito

Reimplementación propia y pequeña, en Blood puro sin dependencias
(`caps: []`), del idioma de `data.table` de R sobre vectores y
grupos: agregados por grupo, filtro, orden, suma corrida por grupo,
desplazamiento, diferencias, media móvil, participación, rangos,
unión izquierda agregada y pivote de sumas. Una tabla aquí son dos
vectores paralelos, claves de texto y valores numéricos, una fila
por entrada. No es R ni data.table ni los reemplaza: es un
subconjunto educativo verificable.

## Funciones

20 funciones públicas en el namespace `r_data_table`:
`dt_unique_keys`, `dt_group_count`, `dt_group_sum`,
`dt_group_mean`, `dt_group_min`, `dt_group_max`, `dt_group_sd`,
`dt_group_median`, `dt_filter_gt`, `dt_filter_key`,
`dt_order_by_value`, `dt_top_n`, `dt_cumsum_by_group`, `dt_shift`,
`dt_diff`, `dt_rolling_mean`, `dt_share_of_total`,
`dt_rank_desc`, `dt_left_join_sum`, `dt_pivot_sum`.

Convenciones: los grupos conservan el orden de primera aparición,
como `by=` en data.table (`keyby=` ordenaría); la desviación por
grupo es muestral (n − 1); los rangos descendentes promedian
empates, como el defecto de R; el orden por valor es estable.

## Ejemplo verificado

Producción de café en pergamino, kilos por lote y mes: La
Esperanza ene 120, feb 150, mar 130; El Mirador ene 90, feb 110.

```blood
let lotes: Vec<str> = ["La Esperanza", "La Esperanza", "El Mirador", "El Mirador", "La Esperanza"]
let kilos: Vec<f64> = [120.0, 150.0, 90.0, 110.0, 130.0]
let sums: Table = dt_group_sum(lotes, kilos)?
assert sums.values[0] == 400.0
assert sums.values[1] == 200.0
```

El pivote lote por mes de las mismas filas da La Esperanza
120/150/130 y El Mirador 90/110/0 en ene/feb/mar, verificado en
las pruebas.

## Uso

```sh
blood check
blood test
blood lint
```

## Estado y límites honestos

Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de
1.0): 5 pruebas y 69 aserciones contra valores calculados a mano
en verde, lint en 0. Límites: una sola columna numérica y una de
claves por tabla, sin tipos fecha ni factor, sin NA — donde R
pondría NA este subconjunto declara su sustituto: desviación de
grupo de una fila 0.0, relleno explícito en `dt_shift` y en
`dt_left_join_sum`, y 0.0 en celdas ausentes del pivote —, sin
actualización por referencia `:=`, sin claves ni índices binarios
y con búsqueda lineal de grupos, apta para tablas pequeñas. Código
original MIT de la casa; R (GPL) y data.table (MPL-2.0) citados
solo como referencia de método y nombres, sin copiar código.

Verificado en frío por Muse 1 el 2026-12-30: `blood test` con Blood 0.0.26, 5 pruebas ejecutadas y pasadas, 0 fallidas, sin correcciones.
