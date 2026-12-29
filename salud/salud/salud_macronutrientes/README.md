# salud_macronutrientes — Macronutrientes

## Propósito
Gramos desde porcentaje de energía, porcentaje que aporta un macro, proteína por kilo como parámetro y fibra de referencia educativa de 14 g por 1000 kcal. Código original de la casa. Referencia: Factores Atwater 4/4/9; fibra 14 g/1000 kcal como referencia educativa general declarada. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn grams_from_percent(total_kcal: f64, percent: f64, kcal_per_g: f64) -> f64 fails { Error } {`
- `pub fn macro_percent(part_kcal: f64, total_kcal: f64) -> f64 fails { Error } {`
- `pub fn protein_grams(weight_kg: f64, grams_per_kg: f64) -> f64 {`
- `pub fn fiber_reference_g(total_kcal: f64) -> f64 {`
- `pub fn remaining_grams(target_g: f64, consumed_g: f64) -> f64 {`
- `pub fn distribution_sum(protein_pct: f64, carbs_pct: f64, fat_pct: f64) -> f64 {`

## Ejemplo
```blood
assert salud_macronutrientes.grams_from_percent(2000.0, 30.0, 4.0)? == 150.0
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
