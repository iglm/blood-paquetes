# matematicas_perimetros — Perímetros

## Propósito
Perímetros de rectángulo, triángulo y polígono regular, circunferencia, longitud de arco y perímetro de elipse por la aproximación de Ramanujan declarada como aproximación. Código original de la casa. Fórmulas geométricas estándar de dominio público matemático; referencia de método: módulo `math` de Python (PSF License v2), sin copiar código.

## Funciones
- `rectangle(base: f64, height: f64) -> f64 {`
- `triangle(a: f64, b: f64, c: f64) -> f64 {`
- `circumference(radius: f64) -> f64 {`
- `arc(radius: f64, angle_radians: f64) -> f64 {`
- `regular_polygon(sides: u64, side: f64) -> f64 fails { Error } {`
- `ellipse_ramanujan(a: f64, b: f64) -> f64 {`

## Ejemplo
```blood
assert matematicas_perimetros.rectangle(3.0, 4.0) == 14.0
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
