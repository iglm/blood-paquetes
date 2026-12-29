# matematicas_areas — Áreas

## Propósito
Áreas de rectángulo, triángulo, círculo, trapecio, polígono regular, sector y corona circular, con Herón validando que los lados formen triángulo. Código original de la casa. Fórmulas geométricas estándar de dominio público matemático; referencia de método: módulo `math` de Python (PSF License v2), sin copiar código.

## Funciones
- `rectangle(base: f64, height: f64) -> f64 {`
- `triangle(base: f64, height: f64) -> f64 {`
- `heron(a: f64, b: f64, c: f64) -> f64 fails { Error } {`
- `circle(radius: f64) -> f64 {`
- `trapezoid(base1: f64, base2: f64, height: f64) -> f64 {`
- `regular_polygon(sides: u64, side: f64) -> f64 fails { Error } {`
- `sector(radius: f64, angle_radians: f64) -> f64 {`
- `annulus(outer_radius: f64, inner_radius: f64) -> f64 {`

## Ejemplo
```blood
assert matematicas_areas.heron(3.0, 4.0, 5.0)? == 6.0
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
