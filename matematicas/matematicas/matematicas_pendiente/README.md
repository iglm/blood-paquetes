# matematicas_pendiente — Pendiente de una recta

## Propósito
Pendiente e intercepto desde dos puntos, ángulo de inclinación, paralelismo y perpendicularidad con tolerancia, distancia de un punto a una recta y punto medio. Código original de la casa. Fórmulas geométricas estándar de dominio público matemático; referencia de método: módulo `math` de Python (PSF License v2), sin copiar código.

## Funciones
- `slope(x1: f64, y1: f64, x2: f64, y2: f64) -> f64 fails { Error } {`
- `intercept(x1: f64, y1: f64, x2: f64, y2: f64) -> f64 fails { Error } {`
- `angle_degrees(m: f64) -> f64 {`
- `are_parallel(m1: f64, m2: f64, tolerance: f64) -> bool {`
- `are_perpendicular(m1: f64, m2: f64, tolerance: f64) -> bool {`
- `distance_point_line(px: f64, py: f64, a: f64, b: f64, c: f64) -> f64 fails { Error } {`
- `midpoint(x1: f64, y1: f64, x2: f64, y2: f64) -> Point {`

## Ejemplo
```blood
assert matematicas_pendiente.slope(1.0, 2.0, 3.0, 8.0)? == 3.0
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
