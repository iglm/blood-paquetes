# salud_ergonomia — Ergonomía

## Propósito
Regla educativa 20-20-20 (pausas cada 20 minutos), desplazamiento de pantalla frente a altura de ojos, índice de levantamiento carga/recomendada como parámetro y ciclos repetitivos. No certifica puestos de trabajo. Código original de la casa. Referencia: Regla 20-20-20 como referencia educativa general; demás aritmética con parámetros. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn eye_breaks(work_minutes: f64) -> f64 {`
- `pub fn screen_offset_cm(eye_height_cm: f64, screen_center_cm: f64) -> f64 {`
- `pub fn lifting_index(load_kg: f64, recommended_kg: f64) -> f64 fails { Error } {`
- `pub fn repetitive_cycles(per_minute: f64, minutes: f64) -> f64 {`
- `pub fn desk_elbow_difference_cm(desk_cm: f64, elbow_cm: f64) -> f64 {`
- `pub fn break_share_percent(break_minutes: f64, total_minutes: f64) -> f64 fails { Error } {`

## Ejemplo
```blood
assert salud_ergonomia.eye_breaks(240.0) == 12.0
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
