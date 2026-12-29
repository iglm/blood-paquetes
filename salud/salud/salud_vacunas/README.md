# salud_vacunas — Vacunas, estructura de calendario

## Propósito
Estructura genérica de calendario: dosis restantes, cobertura poblacional, intervalo mínimo como parámetro, próximo día debido y porcentaje de esquema completado. No contiene el calendario de ningún país ni recomienda vacunarse o no; eso se verifica en la autoridad sanitaria. Código original de la casa. Referencia: Estructura aritmética genérica; intervalos y dosis son parámetros, sin calendario oficial congelado. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn doses_remaining(required: f64, received: f64) -> f64 {`
- `pub fn coverage_percent(vaccinated: f64, population: f64) -> f64 fails { Error } {`
- `pub fn interval_ok(days_since_last: f64, minimum_interval_days: f64) -> bool {`
- `pub fn next_due_day(start_day: f64, interval_days: f64) -> f64 {`
- `pub fn completion_percent(received: f64, required: f64) -> f64 fails { Error } {`
- `pub fn overdue_days(today: f64, due_day: f64) -> f64 {`

## Ejemplo
```blood
assert salud_vacunas.coverage_percent(900.0, 1000.0)? == 90.0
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
