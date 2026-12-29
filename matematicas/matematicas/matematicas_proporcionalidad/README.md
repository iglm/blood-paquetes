# matematicas_proporcionalidad — Proporcionalidad

## Propósito
Detección de proporcionalidad directa e inversa entre dos series con tolerancia declarada, constante de proporcionalidad y razón entre dos cantidades. Código original de la casa. Referencia de método: módulos `fractions`, `decimal`, `math` y `statistics` de Python (PSF License v2), sin copiar código.

## Funciones
- `ratio(a: f64, b: f64) -> f64 fails { Error } {`
- `constant(xs: [f64], ys: [f64]) -> f64 fails { Error } {`
- `is_direct(xs: [f64], ys: [f64], tolerance: f64) -> bool fails { Error } {`
- `is_inverse(xs: [f64], ys: [f64], tolerance: f64) -> bool fails { Error } {`
- `scale(value: f64, factor: f64) -> f64 {`

## Ejemplo
```blood
assert matematicas_proporcionalidad.is_direct([1.0, 2.0], [2.5, 5.0], 0.000001)?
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
