# finanzas_inventario — Inventario

## Propósito
Valor de inventario, costo promedio ponderado, punto de reorden, lote económico (EOQ), rotación y días de inventario. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `inventory_value(quantity: f64, unit_cost: f64) -> f64`
- `weighted_average_cost(quantities: [f64], unit_costs: [f64]) -> f64 fails { Error }`
- `reorder_point(daily_demand: f64, lead_days: f64, safety_stock: f64) -> f64`
- `eoq(annual_demand: f64, order_cost: f64, holding_cost: f64) -> f64 fails { Error }`
- `turnover(cost_of_goods: f64, average_inventory: f64) -> f64 fails { Error }`
- `days_of_inventory(turnover_value: f64) -> f64 fails { Error }`

## Ejemplo
```blood
assert close(inventory_value(100.0, 2500.0), 250000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_inventario.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
