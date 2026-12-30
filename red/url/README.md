# red_url — URL

## Propósito
URL (RFC 3986): longitud por componentes, codificación y ahorro relativo. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `url_total_len(scheme_len, host_len, path_len, query_len)` — esquema + :// + host + ruta + consulta
- `host_label_count(dots)` — puntos + 1 etiquetas
- `path_depth(slashes)` — barras − 1 segmentos tras la raíz
- `relative_url_saving_percent(absolute_len, relative_len)` — 100·(absoluta − relativa)/absoluta %
- `url_encoded_worst_len(bytes)` — peor caso %XX: 3 por byte

## Ejemplo
`red_url.url_total_len(5.0, 11.0, 6.0, 0.0)` = 25, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
