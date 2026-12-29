# salud_calorias — Calorías

## Propósito
Energía de alimentos por macronutrientes (4/4/9 kcal/g), conversión kcal↔kJ, gasto por MET y cambio semanal aproximado con la constante educativa de 7700 kcal/kg, declarada aproximación. Código original de la casa. Referencia: Factores Atwater generales 4/4/9 y definición MET estándar; constante 7700 kcal/kg declarada aproximación educativa, no predicción individual. Sin copiar código del origen.

Datos genéricos educativos de referencia general: no es consejo médico, no diagnostica ni recomienda tratamiento individual; ante cualquier duda o síntoma, consultar a un profesional de salud.

## Funciones
- `pub fn kcal_from_macros(protein_g: f64, carbs_g: f64, fat_g: f64) -> f64 {`
- `pub fn kcal_to_kj(kcal: f64) -> f64 {`
- `pub fn kj_to_kcal(kj: f64) -> f64 {`
- `pub fn met_kcal(met: f64, weight_kg: f64, hours: f64) -> f64 {`
- `pub fn energy_balance(intake_kcal: f64, expenditure_kcal: f64) -> f64 {`
- `pub fn approx_weekly_change_kg(daily_delta_kcal: f64) -> f64 {`

## Ejemplo
```blood
assert salud_calorias.kcal_from_macros(50.0, 200.0, 60.0) == 1540.0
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
