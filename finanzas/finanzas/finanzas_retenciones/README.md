# finanzas_retenciones — Retenciones

## Propósito
Retención en la fuente y demás retenciones con base y tarifa como parámetros: la tarifa vigente la aporta quien llama según la tabla DIAN del concepto. Neto, bruto desde neto y total de varias retenciones. Código original de la casa; fórmulas financieras estándar y, donde aplica, norma colombiana citada, sin copiar código de ningún origen. Tasas como fracción salvo que se diga otra cosa.

## Funciones
- `withholding(base: f64, rate: f64) -> f64`
- `net_after_withholding(base: f64, rate: f64) -> f64`
- `gross_from_net(net: f64, rate: f64) -> f64 fails { Error }`
- `total_withholdings(bases: [f64], rates: [f64]) -> f64 fails { Error }`
- `effective_rate(base: f64, withheld: f64) -> f64 fails { Error }`

## Ejemplo
```blood
assert close(withholding(1000000.0, 0.025), 25000.0)
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos (dentro del paquete las funciones van sin calificar; desde fuera, `finanzas_retenciones.<función>`).

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa, sin compatibilidad antes de 1.0); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril finanzas y comercio (ola 2) de `iglm/blood-paquetes`, pendiente de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen. Nada publicado.
