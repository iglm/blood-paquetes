# datos_tipos — Tipos de celda

## Propósito
Infiere el tipo de una celda de texto (vacía, booleana, entera, decimal o texto) y analiza números y booleanos con formas declaradas en español e inglés. Código original; referencia de comportamiento: inferencia de tipos de pandas `to_numeric` (licencia BSD-3-Clause), sin copiar código.

## Funciones
- `infer(cell) -> CellKind`
- `parse_number(cell) -> Option<f64>`
- `parse_bool(cell) -> Option<bool>`
- `kind_name(kind) -> str`

## Ejemplo
```blood
assert datos_tipos.infer("12.5") == .Decimal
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
