# salud_signos_vitales — Signos vitales

## Propósito
Conversiones y conteos: frecuencia respiratoria y pulso desde conteo por segundos, temperatura °C↔°F, código educativo de saturación (0 ≥95 %; 1: 90–94 %; 2 <90 %) y código de fiebre ≥38 °C. Referencia general; un signo aislado no diagnostica. Código original de la casa. Referencia: Conversiones exactas y umbrales educativos genéricos declarados como referencia general. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn respiratory_rate(breaths: f64, seconds: f64) -> f64 fails { Error } {`
- `pub fn pulse_rate(beats: f64, seconds: f64) -> f64 fails { Error } {`
- `pub fn celsius_to_fahrenheit(celsius: f64) -> f64 {`
- `pub fn fahrenheit_to_celsius(fahrenheit: f64) -> f64 {`
- `pub fn spo2_code(percent: f64) -> i64 {`
- `pub fn fever_code(celsius: f64) -> i64 {`

## Ejemplo
```blood
assert salud_signos_vitales.pulse_rate(18.0, 15.0)? == 72.0
```
El ejemplo se verifica en `lib_tests.blood` con valores numéricos conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`).

## Estado
Producido por Muse 8, carril salud y cuerpo (ola 4) de `iglm/blood-paquetes`, pendiente de verificación en frío de cuenta distinta e integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados arriba; no se copió código del origen.
