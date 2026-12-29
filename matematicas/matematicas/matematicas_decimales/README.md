# matematicas_decimales — Decimales periódicos y redondeo

## Propósito
Conversión exacta de decimales periódicos a fracción, detección de decimales terminantes según el denominador y redondeo o truncamiento a un número de cifras. Código original de la casa. Referencia de método: módulos `fractions`, `decimal`, `math` y `statistics` de Python (PSF License v2), sin copiar código.

## Funciones
- `fraction_from_repeating(nonrep: u64, nonrep_len: u64, rep: u64, rep_len: u64) -> DecimalFraction fails { Error } {`
- `value_from_repeating(nonrep: u64, nonrep_len: u64, rep: u64, rep_len: u64) -> f64 fails { Error } {`
- `is_terminating(denominator: u64) -> bool fails { Error } {`
- `round_to(value: f64, places: u64) -> f64 {`
- `trunc_to(value: f64, places: u64) -> f64 {`

## Ejemplo
```blood
let sixth = matematicas_decimales.fraction_from_repeating(1, 1, 6, 1)?
assert sixth.denominator == 6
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
