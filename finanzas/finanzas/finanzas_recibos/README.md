# finanzas_recibos — Recibos y pagos

## Propósito
Total de recibo, propina, cambio, división entre personas, saldo tras abono y pago completo. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `receipt_total(amounts: [f64]) -> f64`
- `tip_amount(total: f64, rate: f64) -> f64`
- `total_with_tip(total: f64, rate: f64) -> f64`
- `change_due(paid: f64, total: f64) -> f64`
- `split_bill(total: f64, people: u64) -> f64 fails { Error }`
- `balance_after_payment(total: f64, payments: [f64]) -> f64`
- `is_fully_paid(total: f64, payments: [f64]) -> bool`

## Ejemplo
```blood
assert close(receipt_total([10000.0, 20000.0, 5000.0]), 35000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_recibos.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
