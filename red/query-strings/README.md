# red_query_strings — Query strings

## Propósito
Query strings (RFC 3986): codificación porcentual, parámetros y sobrecarga. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `percent_encoded_worst_len(bytes)` — peor caso %XX: 3 por byte
- `query_param_count(separators)` — separadores & + 1 parámetros
- `avg_param_bytes(query_len, params)` — (longitud − separadores)/parámetros
- `encoding_overhead_percent(encoded_len, raw_len)` — 100·(codificado − crudo)/crudo %
- `url_with_query_len(base_len, query_len)` — base + ? + consulta

## Ejemplo
`red_query_strings.percent_encoded_worst_len(10.0)` = 30, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
