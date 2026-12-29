# finanzas_flujo — Flujo de caja

## Propósito
Flujo neto, acumulado, saldo final, promedio, valor presente neto y periodo de recuperación simple. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `net_flow(inflows: [f64], outflows: [f64]) -> f64`
- `cumulative(flows: [f64]) -> Vec<f64>`
- `ending_balance(opening: f64, flows: [f64]) -> f64`
- `average_flow(flows: [f64]) -> f64 fails { Error }`
- `npv(rate: f64, flows: [f64]) -> f64`
- `payback_period(initial: f64, flows: [f64]) -> Option<u64>`

## Ejemplo
```blood
assert close(net_flow([100.0, 200.0], [50.0]), 250.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_flujo.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
