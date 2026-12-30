# electronica_fuentes — Fuentes de alimentación

## Propósito
Regulación, eficiencia, potencia de salida y VA de transformador. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `supply_regulation_percent(no_load_v, full_load_v)` — 100·(Vsin−Vplena)/Vplena %
- `supply_efficiency_percent(out_watts, in_watts)` — 100·salida/entrada %
- `supply_output_w(volts, amps)` — V·I W
- `transformer_va_needed(volts, amps, power_factor)` — V·I/fp VA
- `supply_headroom_percent(input_v, output_v)` — 100·(Ventrada−Vsalida)/Vsalida % margen

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_fuentes.supply_regulation_percent(13.2, 12.0)` = 9.999999999999995, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
