# datos_tabla — Filas y columnas

## Propósito
Tabla de texto con encabezados: contar filas y columnas, buscar una columna por nombre, extraerla, seleccionar columnas y transponer. Código original; referencia de comportamiento: filas de diccionarios del módulo `csv` de Python (PSF License v2), sin copiar código.

## Funciones
- `column_index(headers, name) -> Option<u64>`
- `column(headers, rows, name) -> Vec<str> fails { Error }`
- `select_columns(headers, rows, names) -> Vec<Vec<str>> fails { Error }`
- `transpose(rows) -> Vec<Vec<str>>`
- `head(rows, n) -> Vec<Vec<str>>`

## Ejemplo
```blood
let col = datos_tabla.column(["nombre", "kg"], [["cafe", "12.5"]], "kg")?
assert col[0] == "12.5"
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
