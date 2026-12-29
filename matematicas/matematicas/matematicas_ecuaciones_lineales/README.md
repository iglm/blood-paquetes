# matematicas_ecuaciones_lineales — Ecuaciones lineales

## Propósito
Solución de ecuaciones lineales de una incógnita en sus formas usuales y lectura de pendiente e intercepto desde la forma estándar. Código original de la casa. Referencia de método: módulos `fractions`, `decimal`, `math` y `statistics` de Python (PSF License v2), sin copiar código.

## Funciones
- `solve(a: f64, b: f64, c: f64) -> f64 fails { Error } {`
- `solve_both(a: f64, b: f64, c: f64, d: f64) -> f64 fails { Error } {`
- `evaluate(a: f64, b: f64, x: f64) -> f64 {`
- `x_intercept(a: f64, b: f64) -> f64 fails { Error } {`
- `slope_standard(a: f64, b: f64) -> f64 fails { Error } {`
- `intercept_standard(b: f64, c: f64) -> f64 fails { Error } {`

## Ejemplo
```blood
assert matematicas_ecuaciones_lineales.solve(2.0, 3.0, 11.0)? == 4.0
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
