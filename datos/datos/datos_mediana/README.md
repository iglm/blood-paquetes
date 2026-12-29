# datos_mediana — Mediana y moda

## Propósito
Mediana (promedio de los dos centrales si el conteo es par), moda con desempate por el valor menor y rango medio. Código original; referencia de comportamiento: `statistics.median` y `statistics.mode` de Python (PSF License v2), sin copiar código.

## Funciones
- `median(xs) -> f64 fails { Error }`
- `mode(xs) -> f64 fails { Error }`
- `midrange(xs) -> f64 fails { Error }`

## Ejemplo
```blood
assert datos_mediana.median([3.0, 1.0, 2.0])? == 2.0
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
