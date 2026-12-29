# finanzas_iva — IVA Colombia

## Propósito
IVA con tarifa como parámetro y tarifa general colombiana del 19 % (art. 468 del Estatuto Tributario). No decide si un bien es gravado, exento o excluido. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `general_rate() -> f64`
- `vat_amount(base: f64, rate: f64) -> f64`
- `total_with_vat(base: f64, rate: f64) -> f64`
- `base_from_total(total: f64, rate: f64) -> f64 fails { Error }`
- `vat_from_total(total: f64, rate: f64) -> f64 fails { Error }`
- `net_vat_payable(generated: f64, deductible: f64) -> f64`

## Ejemplo
```blood
assert close(general_rate(), 0.19)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_iva.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
