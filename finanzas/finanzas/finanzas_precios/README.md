# finanzas_precios — Precios con margen

## Propósito
Precio desde costo con margen sobre precio o con recargo sobre costo, y tasas de margen y recargo. Margen y recargo no son lo mismo y aquí no se confunden. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `price_with_margin(cost: f64, margin_rate: f64) -> f64 fails { Error }`
- `price_with_markup(cost: f64, markup_rate: f64) -> f64`
- `margin_rate(price: f64, cost: f64) -> f64 fails { Error }`
- `markup_rate(price: f64, cost: f64) -> f64 fails { Error }`
- `minimum_price(cost: f64, minimum_margin: f64) -> f64 fails { Error }`

## Ejemplo
```blood
assert close(price_with_margin(6000.0, 0.40)?, 10000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_precios.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
