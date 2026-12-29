# matematicas_permutaciones — Permutaciones

## Propósito
Permutaciones sin y con repetición, permutaciones circulares y multinomiales por producto de combinaciones, con guardas de desbordamiento declaradas. Código original de la casa. Referencia de método: módulos `fractions`, `decimal`, `math` y `statistics` de Python (PSF License v2), sin copiar código.

## Funciones
- `factorial(n: u64) -> u64 fails { Error } {`
- `permutations(n: u64, k: u64) -> u64 fails { Error } {`
- `with_repetition(n: u64, k: u64) -> u64 fails { Error } {`
- `circular(n: u64) -> u64 fails { Error } {`
- `multinomial(total: u64, groups: [u64]) -> u64 fails { Error } {`

## Ejemplo
```blood
assert matematicas_permutaciones.permutations(10, 3)? == 720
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
