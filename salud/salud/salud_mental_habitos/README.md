# salud_mental_habitos — Salud mental y hábitos

## Propósito
Registro genérico de hábitos: porcentaje de cumplimiento, consistencia, promedios de autorregistro y minutos semanales de prácticas declaradas por el usuario. No mide ni diagnostica salud mental; ante malestar, buscar ayuda profesional o línea local de apoyo. Código original de la casa. Referencia: Aritmética de autorregistro genérica, sin escalas clínicas ni interpretación diagnóstica. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn habit_completion_percent(done: f64, planned: f64) -> f64 fails { Error } {`
- `pub fn consistency_percent(days_done: f64, days_total: f64) -> f64 fails { Error } {`
- `pub fn self_record_average(values: [f64]) -> f64 fails { Error } {`
- `pub fn weekly_practice_minutes(sessions: f64, minutes_each: f64) -> f64 {`
- `pub fn screen_to_sleep_ratio(screen_minutes: f64, sleep_minutes: f64) -> f64 fails { Error } {`
- `pub fn streak_share_percent(streak_days: f64, window_days: f64) -> f64 fails { Error } {`

## Ejemplo
```blood
assert salud_mental_habitos.weekly_practice_minutes(4.0, 15.0) == 60.0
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
