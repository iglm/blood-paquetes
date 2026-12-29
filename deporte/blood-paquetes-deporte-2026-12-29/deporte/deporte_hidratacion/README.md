# deporte_hidratacion — Hidratación deportiva

## Propósito
Cuentas genéricas y educativas de hidratación deportiva: pérdida por sudor, reposición y porcentaje de masa. No es consejo médico individual. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn sweat_loss_kg(mass_before: f64, mass_after: f64, intake_kg: f64) -> f64 {`
- `pub fn fluid_plan_ml(rate_ml_per_hour: f64, hours: f64) -> f64 {`
- `pub fn replacement_ratio(intake: f64, loss: f64) -> f64 {`
- `pub fn bottle_count(total_ml: f64, bottle_ml: f64) -> f64 {`
- `pub fn sodium_total_mg(liters: f64, mg_per_liter: f64) -> f64 {`
- `pub fn mass_loss_percent(loss_kg: f64, mass_kg: f64) -> f64 {`

## Ejemplo
```blood
assert deporte_hidratacion.sweat_loss_kg(70.0, 68.5, 1.0) == 2.5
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
