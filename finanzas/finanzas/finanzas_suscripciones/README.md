# finanzas_suscripciones — Suscripciones

## Propósito
Equivalente mensual, costo anual con descuento, prorrateo, cancelación (churn), MRR, ARR y valor de vida simple. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `monthly_equivalent(annual_price: f64) -> f64`
- `annual_cost(monthly_price: f64, discount_rate: f64) -> f64`
- `prorated(monthly_price: f64, days_used: f64, days_in_period: f64) -> f64 fails { Error }`
- `churn_rate(lost: f64, starting: f64) -> f64 fails { Error }`
- `mrr(subscribers: f64, monthly_price: f64) -> f64`
- `arr(monthly_recurring: f64) -> f64`
- `lifetime_value(monthly_margin: f64, churn: f64) -> f64 fails { Error }`

## Ejemplo
```blood
assert close(monthly_equivalent(120000.0), 10000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_suscripciones.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
