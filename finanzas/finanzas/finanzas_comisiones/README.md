# finanzas_comisiones — Comisiones

## Propósito
Comisión simple, por tramos, venta neta tras comisión, tasa efectiva y bono por meta. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `commission(sales: f64, rate: f64) -> f64`
- `tiered_commission(sales: f64, threshold: f64, low_rate: f64, high_rate: f64) -> f64`
- `net_after_commission(sales: f64, rate: f64) -> f64`
- `effective_rate(sales: f64, commission_value: f64) -> f64 fails { Error }`
- `target_bonus(sales: f64, target: f64, bonus: f64) -> f64`

## Ejemplo
```blood
assert close(commission(10000000.0, 0.05), 500000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_comisiones.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
