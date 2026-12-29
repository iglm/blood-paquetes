# matematicas_fracciones — Fracciones exactas

## Propósito
Fracciones racionales exactas con numerador y denominador enteros, reducidas por máximo común divisor y con signo normalizado en el numerador, para cuentas que no deben pasar por decimales. Código original de la casa. Referencia de método: módulos `fractions`, `decimal`, `math` y `statistics` de Python (PSF License v2), sin copiar código.

## Funciones
- `make(numerator: i64, denominator: i64) -> Fraction fails { Error } {`
- `add(a: Fraction, b: Fraction) -> Fraction fails { Error } {`
- `subtract(a: Fraction, b: Fraction) -> Fraction fails { Error } {`
- `multiply(a: Fraction, b: Fraction) -> Fraction fails { Error } {`
- `divide(a: Fraction, b: Fraction) -> Fraction fails { Error } {`
- `to_f64(a: Fraction) -> f64 {`
- `equals(a: Fraction, b: Fraction) -> bool {`
- `compare(a: Fraction, b: Fraction) -> i64 {`

## Ejemplo
```blood
let sum = matematicas_fracciones.add(matematicas_fracciones.make(1, 2)?, matematicas_fracciones.make(1, 3)?)?
assert sum.numerator == 5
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
