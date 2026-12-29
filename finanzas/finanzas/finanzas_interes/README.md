# finanzas_interes — Interés simple y compuesto

## Propósito
Interés simple, interés compuesto por periodos enteros, tasa efectiva anual y regla del 72. Tasas como fracción (0,12 = 12 %). Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `simple_interest(principal: f64, rate: f64, periods: f64) -> f64`
- `simple_amount(principal: f64, rate: f64, periods: f64) -> f64`
- `compound_amount(principal: f64, rate: f64, periods: u64) -> f64`
- `compound_interest(principal: f64, rate: f64, periods: u64) -> f64`
- `effective_annual_rate(nominal: f64, periods_per_year: u64) -> f64 fails { Error }`
- `rule_of_72(rate: f64) -> f64 fails { Error }`

## Ejemplo
```blood
assert close(simple_interest(1000000.0, 0.12, 2.0), 240000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_interes.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
