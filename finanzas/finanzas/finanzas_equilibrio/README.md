# finanzas_equilibrio — Punto de equilibrio

## Propósito
Margen de contribución, unidades e ingreso de equilibrio, utilidad y unidades para una meta. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `contribution_margin(price: f64, variable_cost: f64) -> f64`
- `margin_ratio(price: f64, variable_cost: f64) -> f64 fails { Error }`
- `break_even_units(fixed_costs: f64, price: f64, variable_cost: f64) -> f64 fails { Error }`
- `break_even_revenue(fixed_costs: f64, price: f64, variable_cost: f64) -> f64 fails { Error }`
- `profit(units: f64, fixed_costs: f64, price: f64, variable_cost: f64) -> f64`
- `target_units(fixed_costs: f64, target_profit: f64, price: f64, variable_cost: f64) -> f64 fails { Error }`

## Ejemplo
```blood
assert close(contribution_margin(10000.0, 6000.0), 4000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_equilibrio.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
