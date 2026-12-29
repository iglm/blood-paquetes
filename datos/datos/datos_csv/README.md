# datos_csv — CSV: leer y escribir

## Propósito
Analiza y escribe CSV con comillas, comas dentro de campos, comillas dobladas y saltos de línea CRLF o LF. Código original; el comportamiento de referencia es el módulo `csv` de Python (PSF License v2), sin copiar código. Blood ya trae un paquete oficial `csv` más grande; este es el mínimo puro del carril de datos.

## Funciones
- `parse(text) -> Vec<Vec<str>> fails { Error, std.Malformed }`
- `write(rows) -> str`

## Ejemplo
```blood
let rows = datos_csv.parse("nombre,kg\ncafe,12.5\n")?
assert rows[1][0] == "cafe"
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
