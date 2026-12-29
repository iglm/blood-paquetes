# datos_agrupaciones — Agrupaciones por clave

## Propósito
Agrupa valores por clave de texto conservando el orden de primera aparición, con conteo, suma y promedio por grupo. Código original; referencia de comportamiento: `itertools.groupby` y acumuladores con diccionario de Python (PSF License v2), sin copiar código.

## Funciones
- `group_values(keys, values) -> Vec<Group> fails { Error }`
- `group_count(keys) -> Vec<Group>`

## Ejemplo
```blood
let groups = datos_agrupaciones.group_values(["a", "b", "a"], [1.0, 2.0, 3.0])?
assert groups[0].total == 4.0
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
