# finanzas_descuentos — Descuentos

## Propósito
Descuento simple y sucesivo, precio neto y tasa de descuento implícita. Tasas como fracción. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `discount_amount(price: f64, rate: f64) -> f64`
- `net_price(price: f64, rate: f64) -> f64`
- `successive_discount(price: f64, rates: [f64]) -> f64`
- `implied_discount_rate(list_price: f64, net: f64) -> f64 fails { Error }`
- `combined_discount_rate(rates: [f64]) -> f64`

## Ejemplo
```blood
assert close(discount_amount(100000.0, 0.20), 20000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_descuentos.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
