# salud_estiramientos — Estiramientos

## Propósito
Tiempo total de mantenimiento, rango de movimiento, ganancia porcentual de flexibilidad, minutos semanales y diferencia de simetría. No trata lesiones. Código original de la casa. Referencia: Aritmética genérica de tiempos y ángulos, sin prescripción individual. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn total_hold_seconds(holds: f64, seconds_each: f64) -> f64 {`
- `pub fn range_of_motion(start_deg: f64, end_deg: f64) -> f64 {`
- `pub fn flexibility_gain_percent(before: f64, after: f64) -> f64 fails { Error } {`
- `pub fn weekly_stretch_minutes(sessions: f64, minutes_each: f64) -> f64 {`
- `pub fn side_difference(left_deg: f64, right_deg: f64) -> f64 {`
- `pub fn average_hold(values: [f64]) -> f64 fails { Error } {`

## Ejemplo
```blood
assert salud_estiramientos.total_hold_seconds(4.0, 30.0) == 120.0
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
