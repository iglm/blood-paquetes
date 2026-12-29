# datos_conjuntos — Conjuntos y diccionarios ordenados

## Propósito
Operaciones de conjunto sobre textos sin duplicados (unión, intersección, diferencia, diferencia simétrica, subconjunto) y diccionario ordenado por inserción con claves de texto y valores numéricos. Código original; referencia de comportamiento: `set` y `dict` ordenado de Python (PSF License v2), sin copiar código. Blood trae `std.Set`, `std.Map` y `std.OrderedMap`; este paquete es la versión tabular legible del carril.

## Funciones
- `union(a, b) -> Vec<str>`
- `intersection(a, b) -> Vec<str>`
- `difference(a, b) -> Vec<str>`
- `symmetric_difference(a, b) -> Vec<str>`
- `is_subset(a, b) -> bool`
- `OrderedDict.new() -> OrderedDict`
- `set(mut dict, key, value)`
- `get(dict, key) -> Option<f64>`
- `keys(dict) -> Vec<str>`
- `dedupe(items) -> Vec<str>`
- `remove(mut dict, key) -> bool`
- `len(dict) -> u64`

## Ejemplo
```blood
assert datos_conjuntos.union(["a", "b"], ["b", "c"]) == ["a", "b", "c"]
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
