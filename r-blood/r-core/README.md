# r-core — R en Blood (núcleo)

Subconjunto estilo R reimplementado desde cero en Blood 0.0.26.
**Licencia:** R es GPL; aquí solo se toman ideas y la API pública,
cero código copiado. Implementación propia.

Funciones sobre `[f64]`: `c` documentado como literal `[1.0, 2.0]`
(y `c3`), `seq`, `rep`, `length`, `sum`, `mean`, `sd`, `var`,
`median`, `quantile`, `summary`, `cor`, `lm`, `t_test`, y
`pnorm`/`dnorm` como aproximaciones documentadas.

Ejemplo: `mean([2.0, 4.0, 6.0]) == 4.0`,
`lm([1.0,2.0,3.0],[3.0,5.0,7.0]).slope == 2.0`.

Honestidad prealfa: producido, no compilado ni probado en esta
entrega; verificación en frío por otro Muse.
