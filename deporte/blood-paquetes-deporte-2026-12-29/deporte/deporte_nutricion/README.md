# deporte_nutricion — Nutrición deportiva: estructura

## Propósito
Estructura genérica de macronutrientes con factores Atwater 4/4/9 declarados y proporciones como parámetros. No es consejo nutricional individual. Código original de la casa. Estructuras y parámetros genéricos: sin datos personales, sin consejo médico ni nutricional individual y sin reglamentos de competición congelados; verificar siempre la fuente vigente.

## Funciones
- `pub fn carb_grams_from_share(kcal: f64, share: f64) -> f64 {`
- `pub fn protein_grams_from_share(kcal: f64, share: f64) -> f64 {`
- `pub fn fat_grams_from_share(kcal: f64, share: f64) -> f64 {`
- `pub fn meal_kcal_from_macros(carb_g: f64, protein_g: f64, fat_g: f64) -> f64 {`
- `pub fn macro_share_sum(carb_share: f64, protein_share: f64, fat_share: f64) -> f64 {`
- `pub fn shares_sum_to_one(carb_share: f64, protein_share: f64, fat_share: f64) -> bool {`

## Ejemplo
```blood
assert deporte_nutricion.carb_grams_from_share(2000.0, 0.5) == 250.0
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
