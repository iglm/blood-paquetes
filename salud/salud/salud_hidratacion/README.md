# salud_hidratacion — Hidratación

## Propósito
Agua diaria estimada con ml por kilo como parámetro, vasos, pérdida por sudor por diferencia de masa y porcentaje de reposición. Estimación educativa; necesidades reales varían. Código original de la casa. Referencia: Método genérico ml/kg declarado como parámetro, sin congelar una recomendación única. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn water_ml(weight_kg: f64, ml_per_kg: f64) -> f64 {`
- `pub fn glasses(total_ml: f64, glass_ml: f64) -> f64 fails { Error } {`
- `pub fn sweat_loss_l(before_kg: f64, after_kg: f64, intake_l: f64, urine_l: f64) -> f64 {`
- `pub fn replacement_percent(drunk_ml: f64, lost_ml: f64) -> f64 fails { Error } {`
- `pub fn hourly_rate_ml(total_ml: f64, hours: f64) -> f64 fails { Error } {`
- `pub fn dehydration_percent(before_kg: f64, after_kg: f64) -> f64 fails { Error } {`

## Ejemplo
```blood
assert salud_hidratacion.water_ml(70.0, 35.0) == 2450.0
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
