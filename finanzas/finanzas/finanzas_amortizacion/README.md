# finanzas_amortizacion — Amortización y depreciación

## Propósito
Amortización alemana (capital constante), interés de una cuota francesa y depreciación lineal de activos. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `german_principal(principal: f64, payments: u64) -> f64 fails { Error }`
- `german_payment(principal: f64, rate: f64, payments: u64, index: u64) -> f64 fails { Error }`
- `german_total_interest(principal: f64, rate: f64, payments: u64) -> f64 fails { Error }`
- `straight_line_depreciation(cost: f64, salvage: f64, life_years: f64) -> f64 fails { Error }`
- `book_value(cost: f64, salvage: f64, life_years: f64, years: f64) -> f64 fails { Error }`

## Ejemplo
```blood
assert close(german_principal(1200000.0, 12)?, 100000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_amortizacion.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
