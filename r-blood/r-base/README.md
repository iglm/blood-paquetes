# r-base — R en Blood (base de vectores)

Paquete base de vectores estilo R, reimplementado desde cero en
Blood 0.0.26 para el R completo por olas de Lucas Mateo Tabares
Franco. **Licencia:** R es GPL; aquí solo se toman ideas y la API
pública, cero código copiado. Implementación propia, bilingüe y
compilando de verdad con `blood test` (6 de 6 pruebas en verde).

## Funciones (30)

Sobre vectores `[f64]`, con índices base 1 como en R donde aplica:

- Secuencias: `seq_len(n)` es `seq_len` de R (1..n);
  `seq_paso(desde, hasta, paso)` es `seq(from, to, by)`, también
  descendente; `rep(xs, veces)` repite el vector completo.
- Orden: `rev` invierte, `sort_asc` y `sort_desc` ordenan,
  `unique` quita duplicados conservando el primer orden.
- Posiciones y condición: `which_mayor(xs, umbral)` devuelve los
  índices base 1 donde `x > umbral` (como `which(x > umbral)`);
  `ifelse_mayor(xs, umbral, si, no)` es `ifelse(x > umbral, si, no)`;
  `any_mayor` y `all_mayor` son `any`/`all` sobre esa condición.
- Acumulados: `cumsum`, `cumprod` y `diff` como en R.
- Rango y pares: `range_min` y `range_max` (los dos extremos de
  `range`), `pmin` y `pmax` elemento a elemento.
- Matemáticas por elemento: `round_vec(xs, digitos)` con redondeo
  mitad-al-par como R, `floor_vec`, `ceil_vec`, `abs_vec`,
  `sqrt_vec`, `log_vec` (logaritmo natural) y `exp_vec`.
- Recorte y totales: `head_vec(xs, n)`, `tail_vec(xs, n)`,
  `len` (el `length` de R), `sum_vec` y `prod_vec`.

Errores honestos en vez de NaN silencioso: paso cero o en dirección
contraria, vectores de distinta longitud en `pmin`/`pmax`, rango de
vector vacío y raíz o logaritmo fuera de dominio devuelven error.

## Ejemplo de finca

Rendimiento de café en kilos por lote:
`rendimiento = [820.0, 1250.0, 960.0, 1480.0, 1105.0]`.

- `which_mayor(rendimiento, 1000.0)` da `[2, 4, 5]`: los lotes
  segundo, cuarto y quinto superan los mil kilos.
- `sort_desc(rendimiento)` da `[1480, 1250, 1105, 960, 820]`.
- `cumsum(rendimiento)` acumula la cosecha lote a lote y cierra en
  el total `5615.0`, igual que `sum_vec(rendimiento)`.
- `ifelse_mayor(rendimiento, 1000.0, 1.0, 0.0)` marca con 1 los
  lotes buenos para renovar primero.

## Verificación

`blood test` en esta carpeta con Blood 0.0.26:
`ok listed=0 picked=6 executed=6 passed=6 failed=0 skipped=0 refused=0`.
Las pruebas usan valores conocidos de R: `sort` de `[3,1,2]` es
`[1,2,3]`, `cumsum` de `[1,2,3]` es `[1,3,6]`, `unique` de
`[1,1,2]` es `[1,2]` y `round` mitad-al-par manda 2.5 a 2 y 3.5 a 4.
