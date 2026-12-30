# red_paginacion — Pagination

## Purpose
Pagination: total pages, offset, last page and visible share. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `total_pages(total, per_page)` — ceil(total/per page)
- `page_offset(page, per_page)` — (page-1)*per page
- `last_page_items(total, per_page)` — total - (pages-1)*per page
- `items_on_page(total, page, per_page)` — min(per page, max(0,total-offset))
- `page_share_percent(per_page, total)` — 100*min(per page,total)/total %

## Example
`red_paginacion.total_pages(95.0, 10.0)` = 10, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
