# salud_ejercicio — Ejercicio y series

## Propósito
Volumen de entrenamiento (series×repeticiones×carga), 1RM estimado por Epley declarado estimación, densidad, progresión porcentual y series semanales. No prescribe entrenamiento individual. Código original de la casa. Referencia: Fórmula de Epley publicada como estimación; aritmética de volumen estándar. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn volume_load(sets: f64, reps: f64, load_kg: f64) -> f64 {`
- `pub fn one_rep_max_epley(load_kg: f64, reps: f64) -> f64 {`
- `pub fn load_at_percent(one_rep_max: f64, percent: f64) -> f64 {`
- `pub fn training_density(volume: f64, minutes: f64) -> f64 fails { Error } {`
- `pub fn progression_load(load_kg: f64, percent_increase: f64) -> f64 {`
- `pub fn weekly_sets(sessions: [f64]) -> f64 fails { Error } {`

## Ejemplo
```blood
assert salud_ejercicio.volume_load(4.0, 8.0, 60.0) == 1920.0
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
