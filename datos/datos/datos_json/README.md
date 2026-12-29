# datos_json — JSON mínimo: analizar y emitir

## Propósito
Analiza y emite JSON (nulo, booleano, número, texto, lista y objeto con orden de claves conservado) con un analizador recursivo puro y pequeño. Código original; referencia de comportamiento: módulo `json` de Python (PSF License v2) y RFC 8259. Blood ya trae `std.json` completo; este paquete es el mínimo legible del carril, sin dependencias.

## Funciones
- `parse(text) -> Value fails { Error }`
- `encode(value) -> str`
- `as_number(value) -> Option<f64>`
- `as_text(value) -> Option<str>`
- `len(value) -> u64`

## Ejemplo
```blood
let value = datos_json.parse("{\"kg\": 12.5}")?
assert datos_json.len(value) == 1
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
