# salud_sueno — Sueño y ciclos

## Propósito
Ciclos educativos de unos 90 minutos, hora de acostarse desde la de despertar, eficiencia del sueño y deuda acumulada. El ciclo de 90 minutos es promedio educativo, no regla individual. Código original de la casa. Referencia: Ciclo promedio de 90 minutos declarado aproximación educativa general. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn cycles_in(minutes: f64) -> f64 {`
- `pub fn sleep_minutes(cycles: f64) -> f64 {`
- `pub fn bedtime_minute(wake_minute: f64, cycles: f64, latency_minutes: f64) -> f64 {`
- `pub fn efficiency_percent(asleep_minutes: f64, in_bed_minutes: f64) -> f64 fails { Error } {`
- `pub fn debt_minutes(target_minutes: f64, actual_minutes: f64, nights: f64) -> f64 {`
- `pub fn weekly_average_minutes(values: [f64]) -> f64 fails { Error } {`

## Ejemplo
```blood
assert salud_sueno.sleep_minutes(5.0) == 450.0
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
