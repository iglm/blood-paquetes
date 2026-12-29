# finanzas_divisas — Divisas

## Propósito
Conversión con tasa como parámetro, tasa inversa, tasa cruzada, diferencial compra-venta y conversión con comisión. No trae tasas de mercado. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `convert(amount: f64, rate: f64) -> f64`
- `inverse_rate(rate: f64) -> f64 fails { Error }`
- `cross_rate(rate_a: f64, rate_b: f64) -> f64 fails { Error }`
- `spread_percent(buy: f64, sell: f64) -> f64 fails { Error }`
- `convert_with_fee(amount: f64, rate: f64, fee_rate: f64) -> f64`

## Ejemplo
```blood
assert close(convert(100.0, 4000.0), 400000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_divisas.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
