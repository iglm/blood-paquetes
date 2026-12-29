# finanzas_facturacion — Facturación

## Propósito
Total de línea con descuento, subtotal, total de factura con IVA y retención, y saldo por pagar. No emite factura electrónica ni valida ante la DIAN. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `line_total(quantity: f64, unit_price: f64, discount_rate: f64) -> f64`
- `subtotal(lines: [f64]) -> f64`
- `invoice_total(subtotal_value: f64, vat_rate: f64, withholding_rate: f64) -> f64`
- `balance_due(total: f64, paid: f64) -> f64`
- `is_paid(total: f64, paid: f64) -> bool`

## Ejemplo
```blood
assert close(line_total(10.0, 5000.0, 0.10), 45000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_facturacion.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
