# matematicas_porcentajes — Porcentajes compuestos

## Propósito
Cambios porcentuales sucesivos que se componen multiplicando factores, no sumando tasas, con recuperación del valor original y tasa total equivalente. Código original de la casa. Referencia de método: módulos `fractions`, `decimal`, `math` y `statistics` de Python (PSF License v2), sin copiar código.

## Funciones
- `apply_change(value: f64, rate: f64) -> f64 {`
- `apply_changes(value: f64, rates: [f64]) -> f64 {`
- `total_rate(rates: [f64]) -> f64 {`
- `recover_original(final_value: f64, rate: f64) -> f64 fails { Error } {`
- `percent_of(part: f64, whole: f64) -> f64 fails { Error } {`
- `change_rate(old_value: f64, new_value: f64) -> f64 fails { Error } {`

## Ejemplo
```blood
assert matematicas_porcentajes.apply_changes(100.0, [0.10, 0.10]) > 120.0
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
