# matematicas_regla_tres — Regla de tres

## Propósito
Regla de tres directa, inversa y compuesta, y reparto proporcional de un total entre partes. Código original de la casa. Referencia de método: módulos `fractions`, `decimal`, `math` y `statistics` de Python (PSF License v2), sin copiar código.

## Funciones
- `direct(a: f64, b: f64, c: f64) -> f64 fails { Error } {`
- `inverse(a: f64, b: f64, c: f64) -> f64 fails { Error } {`
- `compound_direct(a1: f64, b1: f64, a2: f64, b2: f64, c: f64) -> f64 fails { Error } {`
- `share(total: f64, part: f64, total_parts: f64) -> f64 fails { Error } {`

## Ejemplo
```blood
assert matematicas_regla_tres.direct(4.0, 10.0, 6.0)? == 15.0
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
