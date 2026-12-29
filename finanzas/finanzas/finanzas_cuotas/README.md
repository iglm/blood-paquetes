# finanzas_cuotas — Cuotas de crédito

## Propósito
Cuota fija (sistema francés), total pagado, interés total y saldo tras k cuotas. Tasa por periodo como fracción. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `monthly_payment(principal: f64, rate: f64, payments: u64) -> f64 fails { Error }`
- `total_paid(principal: f64, rate: f64, payments: u64) -> f64 fails { Error }`
- `total_interest(principal: f64, rate: f64, payments: u64) -> f64 fails { Error }`
- `remaining_balance(principal: f64, rate: f64, payments: u64, paid: u64) -> f64 fails { Error }`

## Ejemplo
```blood
assert close(monthly_payment(1200000.0, 0.0, 12)?, 100000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_cuotas.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
