# finanzas_presupuestos — Presupuestos

## Propósito
Variación contra presupuesto, utilización, saldo, reparto por pesos y tasa de ahorro. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `variance(actual: f64, budget: f64) -> f64`
- `variance_percent(actual: f64, budget: f64) -> f64 fails { Error }`
- `utilization(spent: f64, budget: f64) -> f64 fails { Error }`
- `remaining(spent: f64, budget: f64) -> f64`
- `allocate(total: f64, weights: [f64]) -> Vec<f64> fails { Error }`
- `savings_rate(income: f64, expenses: f64) -> f64 fails { Error }`

## Ejemplo
```blood
assert close(variance(1100000.0, 1000000.0), 100000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_presupuestos.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
