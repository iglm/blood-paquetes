# datos_regresion — Regresión lineal simple

## Propósito
Ajuste por mínimos cuadrados de una recta y = intercepto + pendiente por x, con predicción, R cuadrado y error cuadrático medio. Código original; referencia de método: `statistics.linear_regression` de Python (PSF License v2), sin copiar código.

## Funciones
- `fit(xs, ys) -> Regression fails { Error }`
- `predict(regression, x) -> f64`
- `mean_squared_error(regression, xs, ys) -> f64 fails { Error }`

## Ejemplo
```blood
let reg = datos_regresion.fit([1.0, 2.0, 3.0], [2.0, 4.0, 6.0])?
assert reg.slope == 2.0
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril datos y estadística de `iglm/blood-paquetes`, pendiente de verificación en frío de cuenta distinta e integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados arriba; no se copió código del origen.
