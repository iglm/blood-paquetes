# red_dns_basico — DNS básico

## Propósito
DNS (RFC 1035): nombre en formato cable, consulta, amplificación y TTL. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `wire_name_len(label_bytes, label_count)` — bytes de etiquetas + un byte de longitud por etiqueta + raíz
- `dns_query_bytes(wire_name)` — cabecera 12 + nombre + tipo y clase 4
- `amplification_factor(response_bytes, query_bytes)` — respuesta/consulta (factor de amplificación)
- `ttl_hours(ttl_seconds)` — TTL/3600 horas
- `compression_saving_bytes(name_len, occurrences)` — (n−1)·(nombre − puntero de 2 bytes)

## Ejemplo
`red_dns_basico.wire_name_len(10.0, 3.0)` = 14, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
