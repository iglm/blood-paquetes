# matematicas_distribuciones — Distribuciones de probabilidad

## Propósito
Binomial, Poisson, normal, uniforme y geométrica con funciones de masa o densidad y acumulada donde aplica, declarando la aproximación de la acumulada normal. Código original de la casa. Referencia de método: módulos `statistics` de Python (PSF License v2) y distribuciones de SciPy (BSD-3-Clause), sin copiar código; la acumulada normal usa la aproximación clásica de Abramowitz y Stegun declarada en el código.

## Funciones
- `binomial_pmf(n: u64, k: u64, p: f64) -> f64 fails { Error } {`
- `binomial_cdf(n: u64, k: u64, p: f64) -> f64 fails { Error } {`
- `poisson_pmf(lambda: f64, k: u64) -> f64 fails { Error } {`
- `normal_pdf(x: f64, mean: f64, sigma: f64) -> f64 fails { Error } {`
- `normal_cdf(x: f64, mean: f64, sigma: f64) -> f64 fails { Error } {`
- `uniform_mean(a: f64, b: f64) -> f64 {`
- `uniform_variance(a: f64, b: f64) -> f64 {`
- `geometric_pmf(p: f64, k: u64) -> f64 fails { Error } {`

## Ejemplo
```blood
assert matematicas_distribuciones.binomial_pmf(10, 5, 0.5)? > 0.24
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
