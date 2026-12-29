# matematicas_sistemas — Sistemas 2x2

## Propósito
Sistemas lineales de dos ecuaciones y dos incógnitas por la regla de Cramer, con clasificación de solución única, ninguna o infinitas. Código original de la casa. Referencia de método: módulos `fractions`, `decimal`, `math` y `statistics` de Python (PSF License v2), sin copiar código.

## Funciones
- `determinant(a: f64, b: f64, c: f64, d: f64) -> f64 {`
- `solve(a: f64, b: f64, e: f64, c: f64, d: f64, f: f64) -> Solution fails { Error } {`
- `has_unique(a: f64, b: f64, c: f64, d: f64) -> bool {`
- `classify(a: f64, b: f64, e: f64, c: f64, d: f64, f: f64) -> u64 {`

## Ejemplo
```blood
assert matematicas_sistemas.classify(1.0, 1.0, 2.0, 2.0, 2.0, 4.0) == 2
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
