# datos_aleatorios — Aleatorios con semilla y muestreo

## Propósito
Generador determinista xorshift64 con semilla (misma semilla, misma secuencia), flotantes en [0,1), enteros en rango, barajado y muestreo sin reemplazo. No es criptográfico. Código original; referencia de comportamiento: módulo `random` de Python (PSF License v2), sin copiar código ni su algoritmo. Blood trae `std.rand`; este paquete fija la secuencia para pruebas reproducibles del carril.

## Funciones
- `Rng.new(seed) -> Rng`
- `next_u64(mut rng) -> u64`
- `next_f64(mut rng) -> f64`
- `next_range(mut rng, lo, hi) -> i64 fails { Error }`
- `shuffle_numbers(xs, seed) -> Vec<f64>`
- `sample_numbers(xs, k, seed) -> Vec<f64> fails { Error }`
- `systematic_sample(xs, step, start) -> Vec<f64> fails { Error }`

## Ejemplo
```blood
let rng = datos_aleatorios.Rng.new(42)
let first = datos_aleatorios.next_f64(mut rng)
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
Producido por Muse 8, carril datos y estadística de `iglm/blood-paquetes`, pendiente de verificación en frío de cuenta distinta e integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados arriba; no se copió código del origen.
