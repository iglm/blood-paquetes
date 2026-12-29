# deporte_atletismo — Atletismo: marcas

## Propósito
Cuentas genéricas de atletismo: ritmo por kilómetro, velocidad, mejora de marca y margen sobre la marca de clasificación, que entra como parámetro. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn athletics_pace_min_per_km(minutes: f64, km: f64) -> f64 {`
- `pub fn speed_m_per_s(meters: f64, seconds: f64) -> f64 {`
- `pub fn mark_improvement_seconds(old_mark: f64, new_mark: f64) -> f64 {`
- `pub fn improvement_percent(old_mark: f64, new_mark: f64) -> f64 {`
- `pub fn split_seconds(total_seconds: f64, splits: f64) -> f64 {`
- `pub fn qualifying_margin_seconds(standard: f64, mark: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_atletismo.athletics_pace_min_per_km(40.0, 10.0) == 4.0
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
Producido por Muse 8, carril deporte (ola 6) de `iglm/blood-paquetes`, verificado en frío por cuenta distinta, pendiente solo de integración de Muse 1. Licencia del código propio: MIT (LICENSE del repositorio). Origen y licencia de referencia declarados en `LICENCIAS.md` del carril; no se copió código del origen.
