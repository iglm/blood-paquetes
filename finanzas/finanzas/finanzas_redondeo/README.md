# finanzas_redondeo — Redondeo monetario

## Propósito
Redondeo a centavos y a n decimales (mitad hacia arriba en valor absoluto), piso, techo y redondeo al múltiplo más cercano, útil para efectivo. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `round_to(value: f64, decimals: u64) -> f64`
- `round_money(value: f64) -> f64`
- `floor_money(value: f64) -> f64`
- `ceil_money(value: f64) -> f64`
- `round_to_nearest(value: f64, step: f64) -> f64 fails { Error }`

## Ejemplo
```blood
assert close(round_money(1234.567), 1234.57)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_redondeo.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
