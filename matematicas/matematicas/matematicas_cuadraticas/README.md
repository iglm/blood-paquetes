# matematicas_cuadraticas — Ecuaciones cuadráticas

## Propósito
Discriminante, raíces reales con conteo, vértice y suma y producto de raíces de una cuadrática, declarando el caso sin raíces reales en vez de inventarlas. Código original de la casa. Referencia de método: módulos `fractions`, `decimal`, `math` y `statistics` de Python (PSF License v2), sin copiar código.

## Funciones
- `discriminant(a: f64, b: f64, c: f64) -> f64 {`
- `roots(a: f64, b: f64, c: f64) -> Roots fails { Error } {`
- `vertex_x(a: f64, b: f64) -> f64 fails { Error } {`
- `evaluate(a: f64, b: f64, c: f64, x: f64) -> f64 {`
- `vertex_y(a: f64, b: f64, c: f64) -> f64 fails { Error } {`
- `sum_of_roots(a: f64, b: f64) -> f64 fails { Error } {`
- `product_of_roots(a: f64, c: f64) -> f64 fails { Error } {`

## Ejemplo
```blood
assert matematicas_cuadraticas.roots(1.0, 0.0 - 5.0, 6.0)?.first == 2.0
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
