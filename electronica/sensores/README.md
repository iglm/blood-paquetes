# electronica_sensores — Sensores

## Propósito
Termistor beta, RTD, divisor, resolución ADC y error de cuantización. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `thermistor_ohm(r0, beta, temp_k, t0_k)` — R0·exp(B·(1/T−1/T0)) Ω termistor
- `rtd_ohm(r0, alpha, delta_c)` — R0·(1+α·ΔT) Ω RTD
- `sensor_divider_v(supply_v, r_fixed, r_sensor)` — V·Rsensor/(Rfija+Rsensor) divisor
- `adc_lsb_v(vref, bits)` — Vref/2^bits V por LSB
- `adc_quant_error_v(vref, bits)` — ½·Vref/2^bits V error máx. cuantización

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_sensores.thermistor_ohm(10000.0, 3950.0, 298.15, 298.15)` = 10000.0, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
