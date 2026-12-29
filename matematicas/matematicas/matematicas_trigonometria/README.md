# matematicas_trigonometria — Trigonometría básica

## Propósito
Conversión grados-radianes, razones trigonométricas en grados, leyes de senos y cosenos y área de triángulo por dos lados y el ángulo comprendido. Código original de la casa. Fórmulas geométricas estándar de dominio público matemático; referencia de método: módulo `math` de Python (PSF License v2), sin copiar código.

## Funciones
- `to_radians(degrees: f64) -> f64 {`
- `to_degrees(radians: f64) -> f64 {`
- `sin_deg(degrees: f64) -> f64 {`
- `cos_deg(degrees: f64) -> f64 {`
- `tan_deg(degrees: f64) -> f64 {`
- `law_of_cosines_side(a: f64, b: f64, included_angle_degrees: f64) -> f64 {`
- `law_of_cosines_angle_deg(a: f64, b: f64, c: f64) -> f64 fails { Error } {`
- `law_of_sines_side(a: f64, angle_a_degrees: f64, angle_b_degrees: f64) -> f64 fails { Error } {`
- `triangle_area_sas(a: f64, b: f64, included_angle_degrees: f64) -> f64 {`

## Ejemplo
```blood
assert matematicas_trigonometria.sin_deg(30.0) > 0.49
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
