# electronica_led — LED

## Propósito
Resistencia serie, potencia, eficacia, serie máxima y corriente media PWM. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `led_series_resistor_ohm(supply_v, forward_v, amps)` — (Vs−Vf)/I Ω
- `led_resistor_power_w(supply_v, forward_v, amps)` — (Vs−Vf)·I W
- `led_efficacy_lm_w(lumens, watts)` — lm/W eficacia
- `led_max_series(supply_v, forward_v, margin_v)` — ⌊(Vs−margen)/Vf⌋ LED en serie
- `led_pwm_avg_amps(peak_amps, duty)` — Ipico·ciclo útil A media

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_led.led_series_resistor_ohm(5.0, 2.0, 0.02)` = 150.0, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
