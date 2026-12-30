# red_paginacion — Paginación

## Propósito
Paginación: páginas totales, desplazamiento, última página y fracción visible. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `total_pages(total, per_page)` — ⌈total/por página⌉
- `page_offset(page, per_page)` — (página − 1)·por página
- `last_page_items(total, per_page)` — total − (páginas − 1)·por página
- `items_on_page(total, page, per_page)` — min(por página, max(0, total − desplazamiento))
- `page_share_percent(per_page, total)` — 100·min(por página,total)/total %

## Ejemplo
`red_paginacion.total_pages(95.0, 10.0)` = 10, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
