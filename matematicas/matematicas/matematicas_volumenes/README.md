# matematicas_volumenes — Volúmenes

## Propósito
Volúmenes de cubo, caja, cilindro, esfera, cono, pirámide, prisma triangular y toro con las fórmulas estándar. Código original de la casa. Fórmulas geométricas estándar de dominio público matemático; referencia de método: módulo `math` de Python (PSF License v2), sin copiar código.

## Funciones
- `cube(side: f64) -> f64 {`
- `box_volume(length: f64, width: f64, height: f64) -> f64 {`
- `cylinder(radius: f64, height: f64) -> f64 {`
- `sphere(radius: f64) -> f64 {`
- `cone(radius: f64, height: f64) -> f64 {`
- `pyramid(base_area: f64, height: f64) -> f64 {`
- `triangular_prism(base: f64, triangle_height: f64, length: f64) -> f64 {`
- `torus(major_radius: f64, minor_radius: f64) -> f64 {`

## Ejemplo
```blood
assert matematicas_volumenes.cube(3.0) == 27.0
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
