# datos_promedios — Promedios

## Propósito
Media aritmética, ponderada, armónica y geométrica, con suma. Código original; referencia de comportamiento: módulo `statistics` de Python (PSF License v2), sin copiar código. La media armónica y la geométrica exigen valores positivos.

## Funciones
- `sum(xs) -> f64`
- `mean(xs) -> f64 fails { Error }`
- `weighted_mean(xs, weights) -> f64 fails { Error }`
- `harmonic_mean(xs) -> f64 fails { Error }`
- `geometric_mean(xs) -> f64 fails { Error }`

## Ejemplo
```blood
assert datos_promedios.mean([2.0, 4.0, 9.0])? == 5.0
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
