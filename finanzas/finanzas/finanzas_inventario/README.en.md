# finanzas_inventario — Inventory

## Purpose
Inventory value, weighted average cost, reorder point, economic order quantity (EOQ), turnover and days of inventory. Original house code; standard financial formulas and, where applicable, cited Colombian rules, without copying code from any source. Rates as fractions unless stated otherwise.

## Functions
- `inventory_value(quantity: f64, unit_cost: f64) -> f64`
- `weighted_average_cost(quantities: [f64], unit_costs: [f64]) -> f64 fails { Error }`
- `reorder_point(daily_demand: f64, lead_days: f64, safety_stock: f64) -> f64`
- `eoq(annual_demand: f64, order_cost: f64, holding_cost: f64) -> f64 fails { Error }`
- `turnover(cost_of_goods: f64, average_inventory: f64) -> f64 fails { Error }`
- `days_of_inventory(turnover_value: f64) -> f64 fails { Error }`

## Example
```blood
assert close(inventory_value(100.0, 2500.0), 250000.0)
```
The example is verified in `lib_tests.blood` against known numeric values (inside the package functions are unqualified; from outside, `finanzas_inventario.<function>`).

## Usage
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha, no compatibility before 1.0); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, finance and commerce lane (wave 2) of `iglm/blood-paquetes`, pending integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no source code was copied. Nothing published.
