# matematicas_regresion_avanzada — Regresión y correlación avanzadas

## Propósito
Versión avanzada y distinta de la regresión simple y la correlación de la ola 1: mínimos cuadrados ponderados, regresión por el origen, errores estándar de pendiente e intercepto, R cuadrado ajustado, estadístico t de la correlación y diagnósticos de residuos. Fusión declarada de los temas regresión lineal y correlación de esta ola en un solo paquete para no duplicar `datos_regresion` ni `datos_correlacion`. Código original de la casa. Referencia de método: `statistics` de Python (PSF License v2) y mínimos cuadrados ponderados de NumPy (BSD-3-Clause), sin copiar código. Distinto de `datos_regresion` y `datos_correlacion` de la ola 1, que llevan el ajuste simple y Pearson/Spearman.

## Funciones
- `fit_advanced(xs: [f64], ys: [f64]) -> AdvancedFit fails { Error } {`
- `weighted_fit(xs: [f64], ys: [f64], weights: [f64]) -> WeightedFit fails { Error } {`
- `through_origin(xs: [f64], ys: [f64]) -> f64 fails { Error } {`
- `correlation_t_stat(r: f64, n: u64) -> f64 fails { Error } {`
- `durbin_watson(residuals: [f64]) -> f64 fails { Error } {`
- `max_abs_residual(xs: [f64], ys: [f64], slope: f64, intercept: f64) -> f64 fails { Error } {`

## Ejemplo
```blood
let fit = matematicas_regresion_avanzada.fit_advanced([1.0, 2.0, 3.0, 4.0], [2.0, 4.0, 5.0, 8.0])?
assert fit.slope > 1.8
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
Producido por Muse 8, carril matemáticas y estadística avanzada (ola 3) de `iglm/blood-paquetes`, pendiente de verificación en frío de cuenta distinta e integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados arriba; no se copió código del origen.
