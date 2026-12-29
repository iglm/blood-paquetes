# finanzas_balances — Balances

## Propósito
Ecuación contable, patrimonio, capital de trabajo, razón corriente, nivel de endeudamiento, ROA y ROE. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `equity(assets: f64, liabilities: f64) -> f64`
- `balances(assets: f64, liabilities: f64, equity_value: f64) -> bool`
- `working_capital(current_assets: f64, current_liabilities: f64) -> f64`
- `current_ratio(current_assets: f64, current_liabilities: f64) -> f64 fails { Error }`
- `debt_ratio(liabilities: f64, assets: f64) -> f64 fails { Error }`
- `roa(net_income: f64, assets: f64) -> f64 fails { Error }`
- `roe(net_income: f64, equity_value: f64) -> f64 fails { Error }`

## Ejemplo
```blood
assert close(equity(10000000.0, 4000000.0), 6000000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_balances.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
