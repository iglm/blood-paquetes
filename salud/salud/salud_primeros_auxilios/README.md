# salud_primeros_auxilios — Primeros auxilios, pasos y tiempos

## Propósito
Tiempos y conteos educativos: ritmo de compresiones de referencia 100–120 por minuto, ciclos 30:2, área corporal por regla de los nueves como suma de partes y porcentaje de pasos completados. No sustituye formación en primeros auxilios ni atención de emergencia; ante una emergencia llamar al número local. Código original de la casa. Referencia: Ritmo 100–120/min y relación 30:2 como referencia educativa general de reanimación; regla de los nueves estándar. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn compression_rate_ok(per_minute: f64) -> bool {`
- `pub fn compressions_in(minutes: f64, per_minute: f64) -> f64 {`
- `pub fn cycles_30_2(compressions: f64) -> f64 {`
- `pub fn breaths_for_cycles(cycles: f64) -> f64 {`
- `pub fn rule_of_nines_percent(parts: [f64]) -> f64 fails { Error } {`
- `pub fn steps_completed_percent(done: f64, total_steps: f64) -> f64 fails { Error } {`

## Ejemplo
```blood
assert salud_primeros_auxilios.compression_rate_ok(110.0)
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
