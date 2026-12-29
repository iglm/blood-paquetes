# matematicas_funciones — Funciones

## Propósito
Evaluación de funciones lineales, cuadráticas y polinómicas por Horner, composición e inversa de lineales, exponencial y logaritmo en base declarada. Código original de la casa. Referencia de método: módulos `fractions`, `decimal`, `math` y `statistics` de Python (PSF License v2), sin copiar código.

## Funciones
- `linear(a: f64, b: f64, x: f64) -> f64 {`
- `quadratic(a: f64, b: f64, c: f64, x: f64) -> f64 {`
- `polynomial(coeffs: [f64], x: f64) -> f64 fails { Error } {`
- `compose_linear(a1: f64, b1: f64, a2: f64, b2: f64, x: f64) -> f64 {`
- `inverse_linear(a: f64, b: f64, y: f64) -> f64 fails { Error } {`
- `exponential(base: f64, x: f64) -> f64 {`
- `logarithm(base: f64, x: f64) -> f64 fails { Error } {`

## Ejemplo
```blood
assert matematicas_funciones.polynomial([2.0, 0.0 - 3.0, 1.0], 2.0)? == 3.0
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
